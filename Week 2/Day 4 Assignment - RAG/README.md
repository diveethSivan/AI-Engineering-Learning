# Multi-PDF RAG Assistant

## Week 2 – Day 4 | AI Engineering Learning Journey

A Retrieval-Augmented Generation (RAG) application built using Python, LangChain, Streamlit, FAISS and OpenAI. The application enables users to upload multiple PDF documents, build a unified searchable knowledge base and ask natural-language questions with source citations.

## Features

- Multiple PDF uploads
- Page-level PDF text extraction
- Recursive text chunking with metadata preservation
- OpenAI embedding generation
- Unified FAISS vector store
- Semantic similarity search with Top-K retrieval
- Context-grounded answer generation
- Source filename and page-number citations
- Retrieved document inspection
- LLM token usage reporting
- Streamlit session state management
- SHA-256-based document change detection
- Automatic stale vector store invalidation
- Temporary file cleanup

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Streamlit | User interface |
| LangChain | RAG workflow orchestration |
| PyPDFLoader | PDF text extraction |
| RecursiveCharacterTextSplitter | Document chunking |
| OpenAI text-embedding-3-small | Semantic embeddings |
| FAISS | Vector similarity search |
| GPT-4o-mini | Answer generation |
| python-dotenv | Environment configuration |
| hashlib | Document change detection |

## Application Architecture

### Document Indexing

PDF Upload → SHA-256 Signature Validation → PDF Extraction → Text Chunking → Embedding Generation → FAISS Vector Store → Session State

### Question Answering

User Question → Question Embedding → FAISS Similarity Search → Top-K Retrieval → Dynamic Context Construction → LLM Answer Generation → Source Citations

## RAG Configuration

| Parameter | Value |
|---|---|
| Chunk size | 500 characters |
| Chunk overlap | 100 characters |
| Embedding model | text-embedding-3-small |
| Embedding dimensions | 1536 |
| Retrieval Top-K | 4 |
| LLM | gpt-4o-mini |
| Temperature | 0 |

## Installation

Create a Python 3.12 virtual environment and install the dependencies.

```bash
python -m venv venv
pip install -r requirements.txt
```

Activate the virtual environment before installing dependencies.

Configure the OpenAI API key using the `OPENAI_API_KEY` environment variable or the centralized `.env` file located at the repository root.

Never commit API keys or the `.env` file to GitHub.

## Run the Application

```bash
python -m streamlit run rag_app.py
```

## Sample Documents

Three fictional policy documents are provided for testing:

- Employee Handbook
- Product Warranty Policy
- Travel Policy

These documents contain fictional company information and are intended exclusively for learning and demonstration.

## Verified Execution Results

| Metric | Result |
|---|---|
| Indexed PDF documents | 3 |
| Indexed chunks | 12 |
| Vector dimensions | 1536 |
| FAISS vector stores | 1 |
| Retrieved chunks per tested question | 4 |

### Sample Question

What is the standard warranty period?

### Actual Generated Answer

The standard warranty period for all NovaTech industrial equipment is 24 months from the installation date [S3].

### Verified Supporting Source

Product_Warranty_Policy.pdf — Page 1

### LLM Token Usage

| Metric | Tokens |
|---|---:|
| Input tokens | 547 |
| Output tokens | 22 |
| Total tokens | 569 |

## Key Technical Learnings

- Difference between document indexing and question answering
- Semantic embeddings and vector similarity search
- Document chunking and metadata preservation
- Dynamic prompt construction
- Streamlit session state persistence
- Document change detection using SHA-256
- Context-grounded LLM generation
- Source attribution and retrieval quality

An important observation during testing was that the chunk containing the exact warranty answer ranked third in the retrieval results. This demonstrated the importance of selecting an appropriate Top-K value.

## Testing Status

Successfully verified:

- Multi-PDF indexing
- FAISS persistence across Streamlit reruns
- Document change detection
- Stale vector store invalidation
- Warranty question answering
- Supporting source citation accuracy

Pending extended testing:

- Additional policy questions
- Cross-document question answering
- Insufficient-context handling
- Conflicting document information

## Limitations and Future Enhancements

- OCR and multimodal PDF processing
- Hybrid search and reranking
- Automated citation validation
- Persistent vector storage
- Automated RAG evaluation
- Enhanced conflict detection

The current application uses prompt-based grounding instructions, which reduce but do not eliminate hallucinations.

## Author

Diveeth S

Part of my AI Engineering Learning Journey, exploring the integration of AI technologies with enterprise business applications.