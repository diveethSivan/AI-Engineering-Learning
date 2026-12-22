from embedding_manager import (
    generate_embeddings,
    DATASET_ID
)


VECTOR_TOP_K = 10
GRAPH_TOP_K = 10
FINAL_TOP_K = 5

RRF_K = 60


ENTITY_WEIGHTS = {
    "Scheme": 6.0,
    "Crop": 3.0,
    "District": 3.0,
    "Sector": 3.0,
    "Beneficiary": 1.5,
    "BenefitType": 1.5,
    "Authority": 2.0,
    "Department": 1.0,
    "State": 0.5
}


def vector_retrieval(connection, embedding):

    return connection.execute_query(
        """
        CALL db.index.vector.queryNodes(
            'scheme_embedding_index',
            $top_k,
            $embedding
        )
        YIELD node, score

        WHERE node.dataset_id = $dataset_id

        RETURN node.scheme_id AS scheme_id,
               node.scheme_name AS scheme_name,
               score AS score

        ORDER BY score DESC, scheme_id
        """,
        {
            "top_k": VECTOR_TOP_K,
            "embedding": embedding,
            "dataset_id": DATASET_ID
        }
    )


def graph_retrieval(connection, entities):

    if not entities:
        return []

    weighted_entities = [
        {
            **entity,
            "weight": ENTITY_WEIGHTS.get(
                entity["label"],
                1.0
            )
        }
        for entity in entities
    ]

    return connection.execute_query(
        """
        UNWIND $entities AS entity

        MATCH (s:Scheme {dataset_id: $dataset_id})

        OPTIONAL MATCH (s)-[r]->(n)
        WHERE r.dataset_id = $dataset_id
          AND entity.label IN labels(n)
          AND toLower(n.name) = toLower(entity.name)

        WITH s, entity, count(n) AS matches

        WHERE matches > 0
           OR (
               entity.label = 'Scheme'
               AND toLower(s.scheme_name)
                   = toLower(entity.name)
           )

        WITH s,
             sum(entity.weight) AS score,
             collect(entity.name) AS matched_entities

        RETURN s.scheme_id AS scheme_id,
               s.scheme_name AS scheme_name,
               score,
               matched_entities

        ORDER BY score DESC, scheme_id
        LIMIT $top_k
        """,
        {
            "entities": weighted_entities,
            "dataset_id": DATASET_ID,
            "top_k": GRAPH_TOP_K
        }
    )


def calculate_retrieval_weights(entities, graph_results):
    if not graph_results:
        return 1.0, 0.0

    matched_names = {
        name.casefold()
        for result in graph_results
        for name in result.get("matched_entities", [])
    }

    matched_entities = [
        entity for entity in entities
        if entity["name"].casefold() in matched_names
    ]

    if any(e["label"] == "Scheme" for e in matched_entities):
        return 0.3, 0.7

    specific = {
        e["label"] for e in matched_entities
        if e["label"] in {
            "Crop", "District", "Sector", "Authority"
        }
    }

    if len(specific) >= 2:
        return 0.5, 0.5

    if len(specific) == 1:
        return 0.8, 0.2

    return 0.9, 0.1


def reciprocal_rank_fusion(
    vector_results, graph_results, entities=None
):
    vector_weight, graph_weight = calculate_retrieval_weights(
        entities or [], graph_results
    )

    if not vector_results and graph_results:
        vector_weight, graph_weight = 0.0, 1.0

    combined = {}

    for method, results, weight in [
        ("vector", vector_results, vector_weight),
        ("graph", graph_results, graph_weight)
    ]:
        if weight == 0:
            continue

        for rank, result in enumerate(results, start=1):
            scheme_id = result["scheme_id"]

            item = combined.setdefault(scheme_id, {
                "scheme_id": scheme_id,
                "scheme_name": result["scheme_name"],
                "rrf_score": 0.0,
                "retrieval_methods": [],
                "vector_weight": vector_weight,
                "graph_weight": graph_weight
            })

            item["rrf_score"] += weight / (RRF_K + rank)
            item["retrieval_methods"].append(method)
            item[f"{method}_rank"] = rank
            item[f"{method}_score"] = result["score"]

            if method == "graph":
                item["matched_entities"] = result.get(
                    "matched_entities", []
                )

    return sorted(
        combined.values(),
        key=lambda x: (-x["rrf_score"], x["scheme_id"])
    )[:FINAL_TOP_K]



def fetch_scheme_context(connection, ranked_results):

    scheme_ids = [
        item["scheme_id"]
        for item in ranked_results
    ]

    if not scheme_ids:
        return []

    records = connection.execute_query(
        """
        MATCH (s:Scheme {dataset_id: $dataset_id})

        WHERE s.scheme_id IN $scheme_ids

        RETURN s.scheme_id AS scheme_id,
               s.scheme_name AS scheme_name,
               s.source_url AS source_url,
               s.department AS department,
               s.beneficiaries AS beneficiaries,
               s.benefit_type AS benefit_type,
               s.description AS description,
               s.funding_pattern AS funding_pattern,
               s.application_process AS application_process,
               s.introduced_on AS introduced_on,
               s.quality_flags AS quality_flags
        """,
        {
            "scheme_ids": scheme_ids,
            "dataset_id": DATASET_ID
        }
    )

    record_index = {
        record["scheme_id"]: record
        for record in records
    }

    contexts = []

    for index, result in enumerate(
        ranked_results,
        start=1
    ):

        scheme_id = result["scheme_id"]

        if scheme_id not in record_index:
            continue

        contexts.append({
            "citation_id": f"S{index}",
            **record_index[scheme_id],
            "retrieval_metadata": result
        })

    return contexts





def retrieve(connection, client, question, query_info):

    question_embedding = generate_embeddings(
        client,
        [question]
    )[0]

    vector_results = vector_retrieval(
        connection,
        question_embedding
    )

    graph_results = graph_retrieval(
        connection,
        query_info["entities"]
    )

    fused_results = reciprocal_rank_fusion(vector_results, graph_results, query_info["entities"])

    contexts = fetch_scheme_context(
        connection,
        fused_results
    )

    return {
        "vector_results": vector_results,
        "graph_results": graph_results,
        "fused_results": fused_results,
        "contexts": contexts
    }
    
    