# TN Scheme AI

### Adaptive Hybrid Knowledge Graph RAG

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Neo4j](https://img.shields.io/badge/Neo4j-Knowledge_Graph-008CC1)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B)
![OpenAI](https://img.shields.io/badge/OpenAI-LLM-412991)
![Architecture](https://img.shields.io/badge/Architecture-Adaptive_Hybrid_RAG-FFD21F)
![Status](https://img.shields.io/badge/Status-Evaluated_Prototype-2C3540)

An evidence-oriented conversational AI application for exploring
Tamil Nadu government schemes, financial benefits, subsidies,
eligibility conditions and application procedures.

Developed as part of the Social Eagle AI Engineering learning journey.

## Problem statement

Government scheme information is distributed across individual
web pages. Finding relevant benefits and understanding application
requirements can require considerable manual effort.

TN Scheme AI provides a conversational interface backed by
indexed scheme documents, semantic retrieval and a knowledge graph.

## Project highlights

| Component | Result |
|---|---:|
| Indexed government schemes | 53 |
| Knowledge graph nodes | 138 |
| Knowledge graph relationships | 439 |
| Scheme vector embeddings | 53 |
| Completed retrieval evaluation cases | 63 |
| V2 extraction token reduction (single sample) | 50.88% |

## Features

- Automated government scheme website ingestion.
- Structured data cleaning and normalization.
- Evidence-based knowledge graph construction.
- Reference-based structured LLM extraction.
- Neo4j graph and vector retrieval.
- Adaptive weighted Reciprocal Rank Fusion.
- Source citations and supporting evidence.
- Conversational follow-up handling.
- English and Tamil language handling.
- Greeting and unsupported-scope routing.
- Retrieval analytics.
- Animated Streamlit interface.

## Architecture

### Offline knowledge ingestion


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


### Online conversational retrieval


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


### Knowledge graph schema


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


See [System Architecture](docs/ARCHITECTURE.md) for details.

## Technology stack

| Layer | Technology |
|---|---|
| Programming | Python |
| Web ingestion | Requests, BeautifulSoup |
| Structured extraction | OpenAI, Pydantic |
| Knowledge graph | Neo4j AuraDB |
| Semantic search | Embeddings, Neo4j vector index |
| Ranking | Adaptive weighted RRF |
| Frontend | Streamlit, HTML, CSS, SVG |
| Configuration | python-dotenv |
| Version control | Git and GitHub |

## Evaluation results

### Development dataset - 10 questions

| Architecture | Precision@5 | Recall@5 | MRR | Hit Rate |
|---|---:|---:|---:|---:|
| Vector Only | 28.00% | 100.00% | 0.9000 | 100.00% |
| Graph Only | 22.00% | 70.00% | 0.5833 | 70.00% |
| Static Hybrid | 28.00% | 100.00% | 0.8250 | 100.00% |
| Adaptive Hybrid | 28.00% | 100.00% | 0.9500 | 100.00% |

Adaptive Hybrid improved development MRR by
15.15% relative to Static Hybrid.

### Synthetic dataset - 53 questions

| Architecture | Precision@5 | Recall@5 | MRR | Hit Rate |
|---|---:|---:|---:|---:|
| Vector Only | 20.00% | 100.00% | 1.0000 | 100.00% |
| Graph Only | 12.45% | 62.26% | 0.5981 | 62.26% |
| Static Hybrid | 20.00% | 100.00% | 0.9906 | 100.00% |
| Adaptive Hybrid | 20.00% | 100.00% | 0.9906 | 100.00% |

Vector-only retrieval achieved the highest MRR on exact-title
synthetic questions. Adaptive Hybrid matched Static Hybrid
on this dataset.

### Combined evaluation - 63 questions

| Architecture | Precision@5 | Recall@5 | MRR | Hit Rate |
|---|---:|---:|---:|---:|
| Vector Only | 21.27% | 100.00% | 0.9841 | 100.00% |
| Graph Only | 13.97% | 63.49% | 0.5958 | 63.49% |
| Static Hybrid | 21.27% | 100.00% | 0.9643 | 100.00% |
| Adaptive Hybrid | 21.27% | 100.00% | 0.9841 | 100.00% |

These results demonstrate retrieval trade-offs rather than
universal superiority of one retrieval architecture.

See [Detailed Evaluation](docs/EVALUATION.md).

## Knowledge extraction optimization

The V2 extraction pipeline replaces repeated source quotations
with evidence segment identifiers.

| Metric | V1 | V2 |
|---|---:|---:|
| Input tokens | 712 | 693 |
| Output tokens | 3018 | 1139 |
| Total tokens | 3730 | 1832 |

The single-scheme benchmark demonstrated a 50.88% reduction
in total tokens and 100% relationship-set agreement.

Relationship-set agreement is not equivalent to factual accuracy.

## Installation

Open a terminal in this project directory.

Create and activate a Python virtual environment if one is
not already available.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Configure OpenAI and Neo4j credentials using the environment
template. The existing project modules load environment variables
from the assignment repository root.

Copy the template to the repository root as `.env` and populate
the required values. Never commit actual credentials.

A populated Neo4j knowledge graph and vector index are required
before launching the chatbot.

## Run the application

```powershell
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Example questions

- What is the government subsidy for buying a generator?
- What schemes are available for maize farmers in Coimbatore?
- How can I apply for the Training to Farmers scheme?
- What schemes reduce electricity expenses for manufacturers?
- What is the application deadline?

## Run evaluation

```powershell
python evaluate_retrieval.py --split development
python evaluate_retrieval.py --split synthetic
```

Evaluation may consume OpenAI API credits.

## Data source

Tamil Nadu Government scheme portal:

https://www.tn.gov.in/scheme_list.php?dep_id=Mg==

Scheme documents retain their original source URLs for traceability.

The application is an independent educational prototype and
is not an official government service.

## Limitations

- Coverage is limited to the 53 indexed scheme documents.
- Scheme availability and current eligibility are not verified.
- Evidence reference validation does not prove factual correctness.
- Graph extraction can contain semantic errors.
- Evaluation labels are provisional.
- Synthetic questions favor exact scheme-name retrieval.
- Multilingual robustness requires additional testing.
- Production readiness has not been established.

## Future enhancements

- Deterministic scheme-name matching.
- Metadata-aware and multi-entity retrieval.
- Independent human-labelled benchmark.
- Semantic evidence verification.
- Incremental knowledge graph updates.
- Source freshness monitoring.
- Production security and observability.

## Author

**Diveeth S**

SAP Business Process Consultant | AI Engineering Learner

Built as part of the Social Eagle AI Engineering program.
