from statistics import mean


def evaluate_ranking(retrieved_ids, relevant_ids, k=5):

    if k <= 0:
        raise ValueError("K must be positive.")

    relevant = set(relevant_ids)

    if not relevant:
        raise ValueError("Relevant schemes are required.")

    ranked = list(dict.fromkeys(retrieved_ids))[:k]

    hits = len(set(ranked) & relevant)

    rr = next(
        (
            1 / rank
            for rank, sid in enumerate(ranked, 1)
            if sid in relevant
        ),
        0.0
    )

    return {
        "precision_at_k": hits / k,
        "recall_at_k": hits / len(relevant),
        "reciprocal_rank": rr,
        "hit_rate": float(hits > 0),
        "precision_returned": (
            hits / len(ranked) if ranked else 0.0
        ),
        "retrieved_count": len(ranked)
    }


def aggregate_metrics(results):

    if not results:
        raise ValueError("No evaluation results.")

    keys = [
        "precision_at_k",
        "recall_at_k",
        "reciprocal_rank",
        "hit_rate",
        "precision_returned"
    ]

    return {
        key: mean(item[key] for item in results)
        for key in keys
    }


if __name__ == "__main__":

    result = evaluate_ranking(
        ["A", "B", "C", "D", "E"],
        ["B", "D", "F"]
    )

    assert result["precision_at_k"] == .4
    assert result["recall_at_k"] == 2 / 3
    assert result["reciprocal_rank"] == .5
    assert result["hit_rate"] == 1.0

    assert evaluate_ranking(
        [], ["A"]
    )["recall_at_k"] == 0

    print("Evaluation metric tests passed.")
