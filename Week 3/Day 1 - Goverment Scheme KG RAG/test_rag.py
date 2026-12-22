import json

from pathlib import Path

from embedding_manager import run_embedding_pipeline

from rag_engine import GovernmentSchemeRAG


DATA_DIR = Path(__file__).resolve().parent / "data"

OUTPUT_FILE = DATA_DIR / "rag_test_results.json"


TEST_QUESTIONS = [

    "What government schemes are available "
    "for maize farmers in Coimbatore?",

    "How can a farmer apply for the "
    "Training to Farmers scheme?",

    "Are there any schemes to reduce "
    "electricity expenses for small manufacturers?",

    "What is the government subsidy "
    "for buying a generator?",

    "What government schemes are available "
    "for buying a residential apartment in Canada?"
]


def print_result(result):

    print("\n" + "=" * 60)

    print("QUESTION:")

    print(result["question"])

    print("\nQUERY UNDERSTANDING:")

    print(json.dumps(
        result["query_understanding"],
        indent=4,
        ensure_ascii=False
    ))

    if result["query_warning"]:

        print(
            f"Warning: {result['query_warning']}"
        )

    print("\nRETRIEVAL SUMMARY:")

    print(
        f"Vector results: "
        f"{len(result['vector_results'])}"
    )

    print(
        f"Graph results: "
        f"{len(result['graph_results'])}"
    )

    print("\nFUSED RETRIEVAL:")

    for index, item in enumerate(
        result["fused_results"],
        start=1
    ):

        methods = ", ".join(
            item["retrieval_methods"]
        )

        print(
            f"{index}. {item['scheme_name']} "
            f"| RRF: {item['rrf_score']:.6f} "
            f"| Methods: {methods}"
        )

    print("\nANSWER:")

    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:

        print(
            f"[{source['number']}] "
            f"{source['scheme_name']}"
        )

        print(source["source_url"])

    print("\nCITATION VALIDATION:")

    print(
        f"Accepted claims: "
        f"{len(result['claims'])}"
    )

    print(
        f"Rejected claims: "
        f"{len(result['rejected_claims'])}"
    )

    print("\nPERFORMANCE:")

    for stage, seconds in result["timings"].items():

        print(f"{stage}: {seconds:.3f} seconds")


def save_results(results):

    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )


def main():

    print("==========================================")
    print(" GOVERNMENT SCHEME HYBRID KG-RAG")
    print("==========================================")

    print("\nSTAGE 1: Embeddings and vector index")

    run_embedding_pipeline()

    print("\nSTAGE 2: End-to-end RAG testing")

    results = []

    with GovernmentSchemeRAG() as rag:

        for question in TEST_QUESTIONS:

            try:

                result = rag.ask(question)

                print_result(result)

                results.append(result)

                save_results(results)

            except Exception as error:

                print(f"Test failed: {error}")

                results.append({
                    "question": question,
                    "error": str(error)
                })

                save_results(results)

        successful = [
            item
            for item in results
            if "error" not in item
        ]

        print("\n========== TEST SUMMARY ==========")

        print(f"Total questions: {len(TEST_QUESTIONS)}")

        print(f"Successful: {len(successful)}")

        print(
            f"Failed: "
            f"{len(results) - len(successful)}"
        )

        if successful:

            average_latency = sum(
                item["timings"]["total"]
                for item in successful
            ) / len(successful)

            print(
                f"Average latency: "
                f"{average_latency:.3f} seconds"
            )

        print(f"Test results: {OUTPUT_FILE}")

        print("\n========== INTERACTIVE CHAT ==========")

        print("Type 'exit' to stop.")

        while True:

            question = input("\nYou: ").strip()

            if question.lower() in ["exit", "quit"]:

                break

            if not question:

                continue

            try:

                result = rag.ask(question)

                print_result(result)

            except Exception as error:

                print(f"Error: {error}")


if __name__ == "__main__":
    main()