# Tech in 5 Lines — Multi-Agent AI Newsletter

**Social Eagle AI Engineering | Week 4, Day 4**

A Python-based, two-agent CrewAI application that discovers recent technology news using Serper and converts three distinct, date-eligible stories into a concise five-line newsletter. The project demonstrates sequential multi-agent collaboration, structured outputs, evidence-based validation and token-efficient tool responses.

## Assignment objective

- Create a Researcher Agent with a live web search tool.
- Create a Writer Agent without search tools.
- Execute both tasks sequentially and explicitly pass the research output to the Writer.
- Generate exactly five non-empty lines covering three technology stories and their significance.
- Keep the application in a single Python file.

## Architecture

```mermaid
flowchart TD
    A[Researcher Agent] --> B[Optimized Serper Search]
    B --> C[Filter date eligibility and retain evidence]
    C --> D[Pydantic research output]
    D --> E{Research guardrail}
    E -->|Pass| F[Writer Agent]
    E -->|Fail, retry available| A
    E -->|Retries exhausted| X[Stop without newsletter]
    F --> G{Newsletter guardrail}
    G -->|Pass| H[Five-line newsletter and metrics]
    G -->|Fail, retry available| F
    G -->|Retries exhausted| X
```

### Agent responsibilities

| Agent | Role | Tools | Output |
| --- | --- | --- | --- |
| Researcher | Senior Technology News Research Analyst | Optimized SerperDevTool | Three distinct, evidence-matched stories as structured research |
| Writer | Senior Technology Newsletter Editor | None | Exactly five lines based on validated research |

The crew uses `Process.sequential` and the Writer's task explicitly references the Researcher's task through `context=[research_task]`. Additional semantic reviews are bounded OpenAI API calls, not additional CrewAI agents.

## Key features

- **Live technology news search:** relevant AI, cybersecurity, hardware, software and technology-industry stories.
- **Optimized tool payload:** strips image and base64 data, retains essential article metadata and filters out date-ineligible results before sending results to the model.
- **Structured output:** Pydantic validates search inputs, story fields, URLs, categories, event types and story counts.
- **Evidence grounding:** Python restores headlines, publishers and dates directly from retrieved URLs rather than relying on model-generated metadata.
- **Date eligibility:** checks explicit reported dates and conservatively estimates relative dates against the newsletter date in Indian Standard Time (IST). Ambiguous and older results are rejected.
- **Duplicate and relevance checks:** rejects duplicate URLs and headlines; a separate semantic review checks for duplicate events, irrelevant stories and unsupported claims.
- **Bounded execution:** at most five underlying search-tool calls and up to two guardrail retries per task. Previously retrieved eligible articles can be reused without additional Serper calls.
- **Fail-closed validation:** the Writer receives accepted research only. A newsletter is not published if validation fails.
- **Observability:** reports elapsed time, search credits, retrieved URLs, payload size, estimated payload tokens and reported LLM token usage.

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python 3.12 | Application development |
| CrewAI / crewai-tools | Agent orchestration, tasks and search tool |
| OpenAI GPT-4.1 mini | Research, writing and semantic reviews |
| Serper | Live news retrieval |
| Pydantic | Data contracts and schema validation |
| python-dotenv | Environment variable configuration |
| tiktoken | Local token estimation for search payloads |

## Project structure

```text
Week 4/
└── Day 4/
    ├── news_crew.py      # Complete application and offline regression tests
    ├── README.md
    └── requirements.txt # Direct Python dependencies
```

Development-stage test scripts can remain in the folder, but they are not required to run the final application.

## Setup and installation

### 1. Activate the Python environment

From the repository root in Windows PowerShell:

```powershell
cd "Week 4\Day 4"
```

Use the existing Python 3.12 environment from Day 3 (if already created):

```powershell
& "..\Day 3\venv\Scripts\Activate.ps1"
python --version
```

Alternatively, create a separate environment in the Day 4 folder:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure API keys

Use the existing repository-root `.env` file, or create one in the Day 4 folder. The application locates it using `find_dotenv()`.

```dotenv
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
MODEL=openai/gpt-4.1-mini
```

Never commit actual API keys or the `.env` file to version control. Ensure your repository's `.gitignore` covers at least:

```gitignore
.env
venv/
__pycache__/
*.pyc
```

### 4. Run the application

```powershell
python news_crew.py
```

The normal execution uses live APIs and may consume OpenAI tokens and Serper credits.

## Example output

The following is the generated newsletter from the successful run on **2 January 2027 (IST)**. It is included as historical execution evidence, not as independently verified reporting.

```text
Tech in 5 lines
1. The US chip ban on advanced AI chips may accelerate China's domestic technology development as it adapts to restricted imports.
2. New exploit kits targeting iOS 27 users via Safari on compromised websites have been found, posing potential but unconfirmed data theft risks.
3. PlayStation 6 and its handheld version have achieved a chip revision milestone, supporting an anticipated but not guaranteed release later in 2027.
Why it matters: These developments illustrate shifting geopolitical tech dynamics, emerging cybersecurity vulnerabilities, and hardware innovation trends, underscoring the complex and evolving landscape of global technology.
```

### Validation results

```text
Research validation: PASSED
Expected Line Count: 5
Actual Line Count: 5
Newsletter validation: PASSED
```

## Benchmark: successful live execution

**Date:** 2 January 2027 (IST)  
**Model:** openai/gpt-4.1-mini  
**Environment:** Python 3.12, CrewAI 1.15.56

| Metric | Measured result |
| --- | ---: |
| Total execution time | 33.72 seconds |
| Underlying search-tool calls | 5 / 5 |
| Reported Serper credits | 5 |
| Unique retrieved URLs | 49 |
| Unique date-eligible URLs | 42 |
| Stories selected | 3 |
| Newsletter lines | 5 / 5 |
| Research guardrail | Passed on first attempt |
| Writer guardrail | Passed on first attempt |

### Search payload optimization

| Metric | Original | Optimized | Reduction |
| --- | ---: | ---: | ---: |
| Serialized search-data size | 92,400 bytes | 18,882 bytes | 79.56% |
| Estimated search-payload tokens | 53,883 | 4,806 | 91.08% |

Estimated search-payload tokens saved: **49,077**.

These local estimates compare the original retrieved data with the filtered, compact search payload. They exclude retry feedback and do not represent total application cost or end-to-end token savings.

### Reported LLM usage

| Component | Input tokens | Output tokens | Total tokens |
| --- | ---: | ---: | ---: |
| CrewAI execution | 8,626 | 972 | 9,598 |
| Separate semantic reviews (2 calls) | 2,257 | 149 | 2,406 |
| **Combined reported usage** | **10,883** | **1,121** | **12,004** |

Cached CrewAI input tokens are a subset of the reported input tokens and are not added again.

## Testing

Run the offline regression checks without API keys or paid calls:

```powershell
python news_crew.py --self-test
```

The bundled checks cover schema validation, date eligibility, search budget, cached result reuse, payload optimization, source metadata recovery, duplicate source rejection and newsletter format validation. The final implementation also completed a successful live two-agent run with both guardrails passing.

For the assignment's multi-day check, retain the output of another successful run on a different date and compare the selected stories.

## Limitations

- News dates and factual support are assessed from Serper metadata and snippets, not independently verified against full articles. Relative dates are estimates.
- Semantic reviews reduce the risk of unsupported claims and duplicate events but cannot guarantee factual accuracy.
- If three suitable stories cannot be found within the search and retry limits, the program stops instead of inventing stories.
- Execution time, token usage and the amount of optimization vary with news availability and model behavior.
- Use fresh executions. Resuming CrewAI checkpoints is not supported by this application; the runtime may warn that local callback functions cannot be restored.

## Key learnings

- How sequential agents and explicit task context support separation of responsibilities.
- Why structured contracts and deterministic source metadata handling reduce errors at agent boundaries.
- How tool payload optimization reduces unnecessary model context.
- How guardrails, bounded retries and cached evidence make a multi-agent workflow more reliable.
- Why local token estimates must be distinguished from provider-reported usage.

## Author

**Diveeth Sivan**  
Social Eagle AI Engineering — Week 4, Day 4
