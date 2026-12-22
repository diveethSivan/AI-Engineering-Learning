import json

from pathlib import Path
from collections import Counter

from neo4j_connection import Neo4jConnection


DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "knowledge_validated.json"


ALLOWED_MAPPINGS = {
    "LISTED_UNDER": {"Department"},
    "TARGETS": {"Beneficiary"},
    "HAS_BENEFIT": {"BenefitType"},
    "APPLIES_TO": {"Crop"},
    "AVAILABLE_IN": {"District", "State"},
    "APPLY_TO": {"Authority"},
    "SUPPORTS": {"Sector"}
}


DATASET_ID = "tn_government_schemes_v1"


def prepare_scheme_properties(knowledge):

    properties = {}

    for key, value in knowledge["scheme_properties"].items():

        if value is None:

            continue

        if isinstance(value, (str, int, float, bool)):

            properties[key] = value

        elif isinstance(value, list):

            if all(isinstance(item, str) for item in value):

                properties[key] = value

    properties["dataset_id"] = DATASET_ID

    return properties


def write_scheme(tx, knowledge):

    scheme_id = knowledge["scheme_id"]

    properties = prepare_scheme_properties(knowledge)

    tx.run(
        """
        MERGE (s:Scheme {scheme_id: $scheme_id})
        SET s = $properties
        SET s.scheme_id = $scheme_id
        """,
        scheme_id=scheme_id,
        properties=properties
    ).consume()

    # Remove relationships from the previous ingestion
    # of this dataset for the current scheme.
    # This occurs inside the same transaction.

    tx.run(
        """
        MATCH (s:Scheme {scheme_id: $scheme_id})-[r]->()
        WHERE r.dataset_id = $dataset_id
        DELETE r
        """,
        scheme_id=scheme_id,
        dataset_id=DATASET_ID
    ).consume()

    for relationship in knowledge["relationships"]:

        relationship_type = relationship["relationship_type"]

        label = relationship["target_label"]

        if label not in ALLOWED_MAPPINGS.get(
            relationship_type,
            set()
        ):

            raise ValueError(
                "Unsafe or invalid graph mapping."
            )

        if label == "Authority":

            identity_property = "authority_id"

        else:

            identity_property = "name"

        evidence_records = relationship.get(
            "evidence_records",
            [{
                "source_field": relationship["source_field"],
                "evidence": relationship["evidence"]
            }]
        )

        relationship_properties = {

            "dataset_id": DATASET_ID,

            "source_url": knowledge["source_url"],

            "source_field": relationship["source_field"],

            "evidence": relationship["evidence"],

            "evidence_ids": relationship.get(
                "evidence_ids",
                []
            ),

            "evidence_records_json": json.dumps(
                evidence_records,
                ensure_ascii=False
            ),

            "context": relationship.get("context"),

            "extraction_method": relationship[
                "extraction_method"
            ],

            "validation_status": relationship[
                "validation_status"
            ],

            "semantic_validation_status": relationship[
                "semantic_validation_status"
            ],

            "original_target_name": relationship[
                "original_target_name"
            ]
        }

        query = f"""
        MATCH (s:Scheme {{scheme_id: $scheme_id}})

        MERGE (target:{label} {{
            {identity_property}: $target_id
        }})

        SET target.name = $target_name

        MERGE (s)-[r:{relationship_type}]->(target)

        SET r = $relationship_properties
        """

        tx.run(
            query,
            scheme_id=scheme_id,
            target_id=relationship["target_id"],
            target_name=relationship["target_name"],
            relationship_properties=relationship_properties
        ).consume()

    return len(knowledge["relationships"])


def verify_graph(connection):

    print("\n========== GRAPH NODE DISTRIBUTION ==========")

    node_counts = connection.execute_query(
        """
        MATCH (n)
        RETURN labels(n) AS labels, count(n) AS total
        ORDER BY total DESC
        """
    )

    for record in node_counts:

        print(
            f"{', '.join(record['labels'])}: "
            f"{record['total']}"
        )

    print("\n========== RELATIONSHIP DISTRIBUTION ==========")

    relationship_counts = connection.execute_query(
        """
        MATCH (s:Scheme)-[r]->()
        WHERE r.dataset_id = $dataset_id
        RETURN type(r) AS relationship_type,
               count(r) AS total
        ORDER BY total DESC
        """,
        {"dataset_id": DATASET_ID}
    )

    for record in relationship_counts:

        print(
            f"{record['relationship_type']}: "
            f"{record['total']}"
        )

    print("\n========== SEMANTIC REVIEW STATUS ==========")

    review_counts = connection.execute_query(
        """
        MATCH (s:Scheme)-[r]->()
        WHERE r.dataset_id = $dataset_id
        RETURN r.semantic_validation_status AS status,
               count(r) AS total
        """,
        {"dataset_id": DATASET_ID}
    )

    for record in review_counts:

        print(f"{record['status']}: {record['total']}")

    summary = connection.execute_query(
        """
        MATCH (s:Scheme {dataset_id: $dataset_id})
        OPTIONAL MATCH (s)-[r]->()
        WHERE r.dataset_id = $dataset_id
        RETURN count(DISTINCT s) AS schemes,
               count(r) AS relationships
        """,
        {"dataset_id": DATASET_ID}
    )

    return summary[0]


def run_graph_builder():

    with INPUT_FILE.open("r", encoding="utf-8") as file:

        knowledge_records = json.load(file)

    if not knowledge_records:

        raise ValueError("No validated knowledge available.")

    connection = Neo4jConnection()

    statistics = Counter()

    try:

        connection.verify_connection()

        print("\n========== GRAPH CONSTRUCTION ==========")

        with connection.driver.session(
            database=connection.database
        ) as session:

            for index, knowledge in enumerate(
                knowledge_records,
                start=1
            ):

                relationship_count = session.execute_write(
                    write_scheme,
                    knowledge
                )

                statistics["schemes"] += 1

                statistics["relationships"] += (
                    relationship_count
                )

                print(
                    f"[{index}/{len(knowledge_records)}] "
                    f"{knowledge['scheme_name']} "
                    f"-> {relationship_count} relationships"
                )

        summary = verify_graph(connection)

        print("\n========== GRAPH SUMMARY ==========")

        print(f"Schemes written: {statistics['schemes']}")

        print(
            f"Relationships written: "
            f"{statistics['relationships']}"
        )

        print(f"Database schemes: {summary['schemes']}")

        print(
            f"Database relationships: "
            f"{summary['relationships']}"
        )

        if summary["schemes"] != len(knowledge_records):

            raise RuntimeError(
                "Database scheme count mismatch."
            )

        if (
            summary["relationships"]
            != statistics["relationships"]
        ):

            raise RuntimeError(
                "Database relationship count mismatch."
            )

        print("Knowledge Graph construction completed.")

    finally:

        connection.close()


if __name__ == "__main__":
    run_graph_builder()