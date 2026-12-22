# Retrieval Evaluation

## Methodology

Shared-candidate retrieval ablation compares vector-only,
graph-only, static hybrid and adaptive hybrid ranking.

Relevance labels are provisional. These experiments measure
retrieval effectiveness, not independently verified answer accuracy.

## Development evaluation

Completed cases: 10

| Architecture | Precision@5 | Recall@5 | MRR | Hit Rate |
|---|---:|---:|---:|---:|
| Vector Only | 28.00% | 100.00% | 0.9000 | 100.00% |
| Graph Only | 22.00% | 70.00% | 0.5833 | 70.00% |
| Static Hybrid | 28.00% | 100.00% | 0.8250 | 100.00% |
| Adaptive Hybrid | 28.00% | 100.00% | 0.9500 | 100.00% |

Adaptive Hybrid achieved 15.15% relative MRR
improvement over Static Hybrid on the development dataset.

## Synthetic evaluation

Completed cases: 53

| Architecture | Precision@5 | Recall@5 | MRR | Hit Rate |
|---|---:|---:|---:|---:|
| Vector Only | 20.00% | 100.00% | 1.0000 | 100.00% |
| Graph Only | 12.45% | 62.26% | 0.5981 | 62.26% |
| Static Hybrid | 20.00% | 100.00% | 0.9906 | 100.00% |
| Adaptive Hybrid | 20.00% | 100.00% | 0.9906 | 100.00% |

The synthetic benchmark uses exact scheme-title questions.
Vector retrieval performs particularly well on these queries.

The synthetic dataset is not presented as an independently
validated human-authored holdout dataset.

## Weighted aggregate

Total completed cases: 63

| Architecture | Precision@5 | Recall@5 | MRR | Hit Rate |
|---|---:|---:|---:|---:|
| Vector Only | 21.27% | 100.00% | 0.9841 | 100.00% |
| Graph Only | 13.97% | 63.49% | 0.5958 | 63.49% |
| Static Hybrid | 21.27% | 100.00% | 0.9643 | 100.00% |
| Adaptive Hybrid | 21.27% | 100.00% | 0.9841 | 100.00% |

These values are weighted aggregates of the existing reports,
not results from a separate evaluation run.

## Shared pipeline latency

Development:

```json
{
  "mean_total_seconds": 3.0572510999976656,
  "mean_retrieval_seconds": 0.2595,
  "p95_seconds": 4.332144579991291,
  "generated_claims": 22
}
```

Synthetic:

```json
{
  "mean_total_seconds": 3.7155933150948015,
  "mean_retrieval_seconds": 0.22830188679245284,
  "p95_seconds": 4.826607240003068,
  "generated_claims": 163
}
```

These timings describe the shared execution pipeline and must
not be interpreted as architecture-specific latency comparisons.

## Knowledge extraction optimization

Single-scheme V1 versus V2 experiment:

| Metric | V1 | V2 |
|---|---:|---:|
| Input tokens | 712 | 693 |
| Output tokens | 3018 | 1139 |
| Total tokens | 3730 | 1832 |

- Output token reduction: 62.26%.
- Total token reduction: 50.88%.
- Extracted relationship-set agreement: 100% for the sample.

This is a single-scheme experiment, not a corpus-wide accuracy
or cost-reduction guarantee.

## Limitations

- Small development dataset.
- Provisional relevance labels.
- Synthetic exact-title question bias.
- Graph entity matching failures.
- No independent semantic verification of all generated claims.
- Current government scheme availability is not verified.
