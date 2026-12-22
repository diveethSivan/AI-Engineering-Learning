# System Architecture

## Overview

TN Scheme AI combines semantic vector retrieval with structured
knowledge graph retrieval to answer questions about indexed
Tamil Nadu government schemes.

## Offline ingestion


```mermaid
flowchart TD
    A[Tamil Nadu Government Portal] --> B[Web Crawler]
    B --> C[Raw Scheme Documents]
    C --> D[Data Normalization]
    D --> E[Deterministic Extraction]
    D --> F[Evidence Segmentation]
    F --> G[LLM Structured Extraction]
    E --> H[Hybrid Knowledge Records]
    G --> H
    H --> I[Entity Resolution]
    I --> J[Evidence and Structural Validation]
    J --> K[Neo4j Knowledge Graph]
    D --> L[Embedding Generation]
    L --> M[Neo4j Vector Index]
```


## Online retrieval


```mermaid
flowchart TD
    A[User Question] --> B[Intelligent Query Router]
    B -->|Greeting or Unsupported Scope| C[Direct Response]
    B -->|Scheme Question| D[Conversational Context]
    D --> E[Query Understanding]
    E --> F[Vector Retrieval]
    E --> G[Graph Retrieval]
    F --> H[Adaptive Weighted RRF]
    G --> H
    H --> I[Evidence Context Assembly]
    I --> J[LLM Answer Generation]
    J --> K[Citation Reference Validation]
    K --> L[Grounded Answer]
    L --> M[Streamlit Interface]
```


## Knowledge graph ontology


```mermaid
flowchart LR
    S[Scheme] -->|LISTED_UNDER| D[Department]
    S -->|TARGETS| B[Beneficiary]
    S -->|HAS_BENEFIT| T[BenefitType]
    S -->|APPLIES_TO| C[Crop]
    S -->|AVAILABLE_IN| L[District]
    S -->|AVAILABLE_IN| ST[State]
    S -->|APPLY_TO| A[Authority]
    S -->|SUPPORTS| SE[Sector]
```


The graph preserves scheme source URLs, original source fields,
evidence text and extraction provenance.

Graph relationships support candidate discovery. They do not
independently establish legal or official eligibility.

## Adaptive retrieval

The retrieval engine combines ranked vector and graph candidates
using weighted Reciprocal Rank Fusion.

RRF score = sum of weight / (RRF constant + candidate rank)

Configured retrieval strategy:

| Query characteristics | Vector | Graph |
|---|---:|---:|
| Recognized scheme entity | 30% | 70% |
| Multiple specific entity types | 50% | 50% |
| One specific entity type | 80% | 20% |
| Generic entity matches | 90% | 10% |
| No graph candidates | 100% | 0% |

These weights are heuristic configuration values, not learned
probabilities or confidence scores.

## Evidence handling

- Structured source-field extraction.
- Pydantic-based semantic extraction.
- Evidence segment identifiers.
- Deterministic source-text resolution.
- Canonical entity normalization.
- Structural and evidence reference validation.
- Source-backed answer generation.

Evidence reference validity does not guarantee semantic correctness.

## Production considerations

- Independent human-labelled evaluation.
- Semantic entailment verification.
- Current scheme status and eligibility verification.
- Authentication, rate limiting and monitoring.
- Incremental ingestion and source versioning.
- Data retention and privacy controls.
- Graph entity matching improvements.
- Resilience, load testing and deployment hardening.
