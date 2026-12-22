import json
import argparse

from pathlib import Path
from statistics import mean
from time import perf_counter

from evaluation_metrics import (
    evaluate_ranking,
    aggregate_metrics
)

from hybrid_retriever import (
    reciprocal_rank_fusion,
    RRF_K
)

from rag_engine import GovernmentSchemeRAG


DATA_DIR = Path(__file__).resolve().parent / "data"
K = 5


def static_fusion(vector, graph):

    scores = {}

    for results in [vector, graph]:

        seen = set()

        for rank, item in enumerate(results, 1):

            sid = item["scheme_id"]

            if sid in seen:
                continue

            seen.add(sid)

            scores[sid] = (
                scores.get(sid, 0.0)
                + .5 / (RRF_K + rank)
            )

    return sorted(
        scores,
        key=lambda sid: (-scores[sid], sid)
    )[:K]


def extract_rankings(result):

    vector = result.get("vector_results")
    graph = result.get("graph_results")
    query = result.get("query_understanding")

    if not isinstance(vector, list):
        raise RuntimeError(
            "Backend does not expose vector_results."
        )

    if not isinstance(graph, list):
        raise RuntimeError(
            "Backend does not expose graph_results."
        )

    if not isinstance(query, dict):
        raise RuntimeError(
            "Backend does not expose query understanding."
        )

    entities = query.get("entities")

    if not isinstance(entities, list):
        raise RuntimeError(
            "Backend does not expose extracted entities."
        )

    adaptive = reciprocal_rank_fusion(
        vector, graph, entities
    )

    return {
        "vector_only": [
            item["scheme_id"] for item in vector
        ][:K],

        "graph_only": [
            item["scheme_id"] for item in graph
        ][:K],

        "static_hybrid": static_fusion(vector, graph),

        "adaptive_hybrid": [
            item["scheme_id"] for item in adaptive
        ][:K]
    }


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--split",
        choices=["development", "synthetic", "all"],
        default="development"
    )

    args = parser.parse_args()

    dataset = json.loads(
        (DATA_DIR / "evaluation_dataset.json")
        .read_text(encoding="utf-8-sig")
    )

    if args.split != "all":

        dataset = [
            case for case in dataset
            if case["split"] == args.split
        ]

    if not dataset:
        raise RuntimeError("No evaluation cases.")

    details = []
    errors = []

    with GovernmentSchemeRAG() as rag:

        for index, case in enumerate(dataset, 1):

            print(
                f"[{index}/{len(dataset)}] "
                f"{case['case_id']}: {case['question']}"
            )

            started = perf_counter()

            try:

                result = rag.ask(
                    case["question"],
                    language="English"
                )

                elapsed = perf_counter() - started

                rankings = extract_rankings(result)

                metrics = {
                    mode: evaluate_ranking(
                        ids,
                        case["relevant_scheme_ids"],
                        K
                    )
                    for mode, ids in rankings.items()
                }

                details.append({
                    "case_id": case["case_id"],
                    "question": case["question"],
                    "category": case["category"],
                    "split": case["split"],
                    "expected_scheme_ids":
                        case["relevant_scheme_ids"],
                    "rankings": rankings,
                    "metrics": metrics,
                    "shared_pipeline_seconds": elapsed,
                    "pipeline_timings":
                        result.get("timings", {}),
                    "answer": result.get("answer", ""),
                    "sources": result.get("sources", []),
                    "claims": result.get("claims", [])
                })

                print(
                    "  Recall@5:",
                    {
                        mode: round(m["recall_at_k"], 3)
                        for mode, m in metrics.items()
                    }
                )

            except Exception as exc:

                errors.append({
                    "case_id": case["case_id"],
                    "error": str(exc)
                })

                print(f"FAILED: {exc}")

                if "Backend does not expose" in str(exc):
                    break

    report = {
        "benchmark_type": "shared_candidate_ablation",
        "split": args.split,
        "label_status": "provisional",
        "requested_cases": len(dataset),
        "completed_cases": len(details),
        "failed_cases": len(errors),
        "unprocessed_cases": (
            len(dataset) - len(details) - len(errors)
        ),
        "k": K,
        "summary": {},
        "errors": errors,
        "details": details
    }

    if details:

        for mode in details[0]["metrics"]:

            report["summary"][mode] = aggregate_metrics([
                item["metrics"][mode]
                for item in details
            ])

        report["mean_shared_pipeline_seconds"] = mean(
            item["shared_pipeline_seconds"]
            for item in details
        )

    output = DATA_DIR / (
        f"retrieval_evaluation_{args.split}.json"
    )

    output.write_text(
        json.dumps(
            report,
            indent=2,
            ensure_ascii=False,
            default=str
        ),
        encoding="utf-8"
    )

    print("\n" + "=" * 70)
    print("RETRIEVAL EVALUATION")
    print("=" * 70)

    print(
        f"{'Architecture':<22}"
        f"{'P@5':>10}"
        f"{'R@5':>10}"
        f"{'MRR':>10}"
        f"{'Hit Rate':>12}"
    )

    for mode, metrics in report["summary"].items():

        print(
            f"{mode:<22}"
            f"{metrics['precision_at_k']:>10.3f}"
            f"{metrics['recall_at_k']:>10.3f}"
            f"{metrics['reciprocal_rank']:>10.3f}"
            f"{metrics['hit_rate']:>12.3f}"
        )

    print(f"\nCompleted: {len(details)}/{len(dataset)}")
    print(f"Report: {output}")

    if len(details) != len(dataset):
        raise RuntimeError("Evaluation incomplete.")


if __name__ == "__main__":
    main()
