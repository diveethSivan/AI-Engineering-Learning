import time

from concurrent.futures import ThreadPoolExecutor

from neo4j_connection import Neo4jConnection

from embedding_manager import (
    create_embedding_client,
    generate_embeddings
)

from query_understanding import understand_query

from hybrid_retriever import (
    vector_retrieval,
    graph_retrieval,
    reciprocal_rank_fusion,
    fetch_scheme_context
)

from answer_generator import generate_answer


class GovernmentSchemeRAG:

    def __init__(self):

        self.connection = Neo4jConnection()

        try:

            self.connection.verify_connection()

            self.client = create_embedding_client()

        except Exception:

            self.connection.close()

            raise

    def ask(self, question, language="English"):

        question = question.strip()

        if not question:

            raise ValueError(
                "Question cannot be empty."
            )

        if len(question) > 3000:

            raise ValueError(
                "Question exceeds the supported length."
            )

        total_start = time.perf_counter()

        timings = {}

        # Stage 1: Query understanding and
        # question embedding in parallel.

        start = time.perf_counter()

        query_warning = None

        with ThreadPoolExecutor(max_workers=2) as executor:

            query_future = executor.submit(
                understand_query,
                self.client,
                question
            )

            embedding_future = executor.submit(
                generate_embeddings,
                self.client,
                [question]
            )

            try:

                query_info = query_future.result()

            except Exception as error:

                query_info = {
                    "entities": [],
                    "intent": "general"
                }

                query_warning = (
                    f"Query understanding unavailable: "
                    f"{type(error).__name__}"
                )

            question_embedding = (
                embedding_future.result()[0]
            )

        timings["query_preparation"] = round(
            time.perf_counter() - start,
            3
        )

        # Stage 2: Parallel hybrid retrieval.

        start = time.perf_counter()

        with ThreadPoolExecutor(max_workers=2) as executor:

            vector_future = executor.submit(
                vector_retrieval,
                self.connection,
                question_embedding
            )

            graph_future = executor.submit(
                graph_retrieval,
                self.connection,
                query_info["entities"]
            )

            vector_results = vector_future.result()

            graph_results = graph_future.result()

        fused_results = reciprocal_rank_fusion(vector_results, graph_results, query_info["entities"])

        contexts = fetch_scheme_context(
            self.connection,
            fused_results
        )

        timings["hybrid_retrieval"] = round(
            time.perf_counter() - start,
            3
        )

        # Stage 3: Answer generation
        # and citation reference validation.

        start = time.perf_counter()

        result = generate_answer(self.client, question, contexts, language=language)

        timings["answer_generation"] = round(
            time.perf_counter() - start,
            3
        )

        timings["total"] = round(
            time.perf_counter() - total_start,
            3
        )

        return {
            "question": question,
            "query_understanding": query_info,
            "query_warning": query_warning,
            "vector_results": vector_results,
            "graph_results": graph_results,
            "fused_results": fused_results,
            "contexts": contexts,
            "timings": timings,
            **result
        }

    def close(self):

        try:

            self.client.close()

        finally:

            self.connection.close()

    def __enter__(self):

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback
    ):

        self.close()