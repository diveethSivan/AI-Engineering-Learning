import os
import json
import hashlib

from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

from neo4j_connection import Neo4jConnection


PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(
    PROJECT_ROOT / ".env",
    override=True,
    interpolate=False
)

EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIMENSIONS = 1536

INDEX_NAME = "scheme_embedding_index"

DATASET_ID = "tn_government_schemes_v1"

BATCH_SIZE = 20


def create_embedding_client():

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing.")

    return OpenAI(
        api_key=api_key,
        timeout=120.0,
        max_retries=2
    )


def prepare_embedding_text(scheme):

    fields = [
        "scheme_name",
        "department",
        "beneficiaries",
        "benefit_type",
        "description",
        "funding_pattern",
        "application_process"
    ]

    parts = []

    for field in fields:

        value = scheme.get(field)

        if isinstance(value, str) and value.strip():

            label = field.replace("_", " ").title()

            parts.append(f"{label}: {value}")

    return "\n\n".join(parts)


def create_embedding_hash(text):

    payload = json.dumps({
        "model": EMBEDDING_MODEL,
        "dimensions": EMBEDDING_DIMENSIONS,
        "text": text
    }, sort_keys=True)

    return hashlib.sha256(
        payload.encode("utf-8")
    ).hexdigest()


def generate_embeddings(client, texts):

    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=texts,
        dimensions=EMBEDDING_DIMENSIONS
    )

    ordered_data = sorted(
        response.data,
        key=lambda item: item.index
    )

    embeddings = [
        item.embedding
        for item in ordered_data
    ]

    if len(embeddings) != len(texts):
        raise ValueError("Embedding count mismatch.")

    for embedding in embeddings:

        if len(embedding) != EMBEDDING_DIMENSIONS:
            raise ValueError("Invalid embedding dimensions.")

    return embeddings


def create_vector_index(connection):

    connection.execute_query(
        """
        CREATE VECTOR INDEX scheme_embedding_index
        IF NOT EXISTS
        FOR (s:Scheme)
        ON (s.embedding)
        OPTIONS {
            indexConfig: {
                `vector.dimensions`: 1536,
                `vector.similarity_function`: 'cosine'
            }
        }
        """
    )

    print("Vector index created or already exists.")


def run_embedding_pipeline():

    connection = Neo4jConnection()

    try:

        connection.verify_connection()

        records = connection.execute_query(
            """
            MATCH (s:Scheme {dataset_id: $dataset_id})
            RETURN properties(s) AS scheme
            ORDER BY s.scheme_id
            """,
            {"dataset_id": DATASET_ID}
        )

        if not records:
            raise ValueError("No schemes found in Neo4j.")

        pending = []
        reused = 0

        for record in records:

            scheme = record["scheme"]

            text = prepare_embedding_text(scheme)

            fingerprint = create_embedding_hash(text)

            existing_embedding = scheme.get("embedding")

            if (
                scheme.get("embedding_hash") == fingerprint
                and isinstance(existing_embedding, list)
                and len(existing_embedding)
                == EMBEDDING_DIMENSIONS
            ):

                reused += 1
                continue

            pending.append({
                "scheme_id": scheme["scheme_id"],
                "text": text,
                "embedding_hash": fingerprint
            })

        print("\n========== EMBEDDING GENERATION ==========")

        print(f"Total schemes: {len(records)}")
        print(f"Existing embeddings reused: {reused}")
        print(f"Pending embeddings: {len(pending)}")

        with create_embedding_client() as client:

            for start in range(0, len(pending), BATCH_SIZE):

                batch = pending[start:start + BATCH_SIZE]

                embeddings = generate_embeddings(
                    client,
                    [item["text"] for item in batch]
                )

                updates = []

                for item, embedding in zip(
                    batch,
                    embeddings
                ):

                    updates.append({
                        "scheme_id": item["scheme_id"],
                        "embedding": embedding,
                        "embedding_hash": item["embedding_hash"]
                    })

                connection.execute_query(
                    """
                    UNWIND $updates AS row

                    MATCH (s:Scheme {
                        scheme_id: row.scheme_id,
                        dataset_id: $dataset_id
                    })

                    SET s.embedding = row.embedding,
                        s.embedding_hash = row.embedding_hash,
                        s.embedding_model = $model
                    """,
                    {
                        "updates": updates,
                        "dataset_id": DATASET_ID,
                        "model": EMBEDDING_MODEL
                    }
                )

                print(
                    f"Embedded: "
                    f"{min(start + BATCH_SIZE, len(pending))}"
                    f"/{len(pending)}"
                )

        create_vector_index(connection)

        connection.execute_query(
            """
            CALL db.awaitIndex(
                'scheme_embedding_index',
                120
            )
            """
        )

        indexes = connection.execute_query(
            """
            SHOW VECTOR INDEXES
            YIELD name, state, populationPercent
            WHERE name = 'scheme_embedding_index'
            RETURN name, state, populationPercent
            """
        )

        if not indexes or indexes[0]["state"] != "ONLINE":

            raise RuntimeError(
                "Vector index is not online."
            )

        summary = connection.execute_query(
            """
            MATCH (s:Scheme {dataset_id: $dataset_id})
            RETURN count(s) AS total,
                   count(s.embedding) AS embedded
            """,
            {"dataset_id": DATASET_ID}
        )[0]

        print("\n========== EMBEDDING SUMMARY ==========")

        print(f"Total schemes: {summary['total']}")
        print(f"Embedded schemes: {summary['embedded']}")
        print(f"Vector index: {indexes[0]['state']}")

        if summary["total"] != summary["embedded"]:

            raise RuntimeError(
                "Some schemes are missing embeddings."
            )

    finally:

        connection.close()


if __name__ == "__main__":
    run_embedding_pipeline()