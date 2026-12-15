
# Week 2 – Day 3 | LangChain and LangSmith

## Project Overview

This project demonstrates how to integrate a Large Language Model (LLM)
into a Python application using LangChain and monitor its execution
using LangSmith.

The application invokes OpenAI's GPT-4o-mini model with three different
prompts and captures the generated responses, token consumption,
execution latency and estimated API costs.

LangSmith tracing is enabled entirely through environment variables,
without adding tracing-specific code to the Python application.

## Learning Objectives

- Understand LLM APIs and API authentication.
- Integrate OpenAI models using LangChain.
- Understand model invocation and AIMessage objects.
- Configure automatic tracing using LangSmith.
- Analyze token consumption, latency and estimated costs.
- Manage API credentials securely using environment variables.
- Diagnose Python runtime and dependency-related issues.
- Understand observability in enterprise AI applications.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | LLM integration and orchestration |
| OpenAI GPT-4o-mini | Language model inference |
| LangSmith | Tracing, monitoring and observability |
| python-dotenv | Environment configuration management |
| VS Code | Development environment |
| Git and GitHub | Version control |

## Application Architecture

```mermaid
flowchart TD
    A[Python Application] --> B[LangChain - ChatOpenAI]
    B --> C[OpenAI API]
    C --> D[GPT-4o-mini Model]
    D --> E[AIMessage Response]
    E --> F[Terminal Output]
    B -. Automatic Tracing .-> G[LangSmith]
    G --> H[Prompts and Responses]
    G --> I[Token Usage]
    G --> J[Latency and Estimated Cost]
```

## Project Structure

```text
Day 3 LangChain and Langsmith/
├── traced_app.py
├── requirements.txt
├── README.md
├── Week2_Day3_Revision_Notes.md
└── screenshots/
    ├── 01_langsmith_project.webp
    ├── 02_trace_input_output.webp
    ├── 03_trace_metadata.webp
    └── 04_token_usage.webp
```

A shared virtual environment and environment configuration file
are maintained at the root of the learning repository.

## Prerequisites

- Python
- OpenAI API key with API access
- LangSmith API key
- Internet connectivity
- VS Code or another Python development environment

## Installation and Configuration

### 1. Create and Activate the Virtual Environment

From the repository root:

```powershell
python -m venv venv
.\venv\Scripts\Activate
```

If a shared virtual environment already exists, reuse it.

### 2. Install Dependencies

Navigate to the assignment folder and execute:

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file at the repository root using `.env.example`
as a reference.

```env
OPENAI_API_KEY=your_openai_api_key
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_TRACING=true
LANGSMITH_PROJECT=caie-week2
```

Replace the placeholders with valid credentials.

The `.env` file must never be committed to GitHub.

### 4. Execute the Application

From the assignment folder, execute:

```powershell
dotenv -f "../../.env" run -- "../../venv/Scripts/python.exe" traced_app.py
```

The explicit Python interpreter path ensures that the application
uses the correct virtual environment.

## Prompts Used

### Prompt 1 – Basic Explanation

> What is Artificial Intelligence? Explain in two sentences.

Objective: Evaluate a short and concise response.

### Prompt 2 – Practical Applications

> Explain five applications of Artificial Intelligence in everyday
> life with examples.

Objective: Evaluate a moderately detailed response with examples.

### Prompt 3 – Comprehensive Industry Analysis

> Explain how Artificial Intelligence is transforming healthcare,
> education, banking and transportation. Include practical examples,
> benefits, challenges and future opportunities for each industry.

Objective: Evaluate a comprehensive response and compare its
token consumption, latency and estimated cost.

## Application Execution Flow

1. Load environment variables using the dotenv CLI.
2. Initialize the ChatOpenAI model integration.
3. Iterate through the list of three prompts.
4. Invoke the model using `llm.invoke(prompt)`.
5. Receive the generated response as an AIMessage object.
6. Extract response content and execution metadata.
7. Print the results in the terminal.
8. Automatically record each model invocation in LangSmith.
9. Analyze the recorded traces and performance metrics.

Each prompt is executed independently without conversation history.

## LangSmith Observability

Project Name: `caie-week2`

LangSmith automatically captures the following information:

- Input prompts
- Generated responses
- Model configuration
- Execution status
- Input and output tokens
- Total token consumption
- Execution latency
- Estimated API cost
- Response metadata

The project contains seven successful model traces, including
four initial test invocations and three final assignment invocations.

## Performance Analysis

The following results were recorded during the final assignment execution.

| Metric | Prompt 1 | Prompt 2 | Prompt 3 |
|---|---:|---:|---:|
| Input Tokens | 17 | 19 | 35 |
| Output Tokens | 55 | 382 | 984 |
| Total Tokens | 72 | 401 | 1019 |
| Latency | 2.36s | 6.18s | 13.50s |
| Estimated Cost | $0.00003555 | $0.0002321 | $0.0005957 |
| Finish Reason | stop | stop | stop |
| Execution Status | Success | Success | Success |

### Overall Execution Summary

| Metric | Value |
|---|---:|
| Total Final Model Invocations | 3 |
| Total Input Tokens | 71 |
| Total Output Tokens | 1421 |
| Total Tokens | 1492 |
| Combined Traced Latency | 22.04 seconds |
| Average Latency | 7.35 seconds |
| Total Estimated Model Cost | $0.00086335 |
| Output Token Contribution | 95.24% |

### Key Observations

- Prompt 3 consumed the highest number of tokens because it
  requested a comprehensive analysis across four industries.
- Prompt 3 consumed approximately 14.15 times more total tokens
  than Prompt 1.
- Prompt 3 took approximately 5.72 times longer than Prompt 1.
- Output tokens accounted for approximately 95.24% of total
  token consumption.
- Detailed response requirements can increase token consumption,
  execution latency and operational costs.
- Token usage recorded in LangSmith matched the metadata
  returned by the Python application.

These observations are based on the recorded experiment.
Actual performance may vary depending on model configuration,
network conditions, provider load and generated response length.

Costs are estimates displayed by LangSmith, not verified
billing charges. The combined latency represents the sum of
the three traced model durations, not the complete application
wall-clock execution time.

## Screenshots

### 1. LangSmith Project Dashboard

Displays all recorded model invocations, execution statuses,
token consumption, latency and estimated costs.

![LangSmith Project Dashboard](screenshots/01_langsmith_project.webp)

### 2. Trace Input and Output

Displays the exact input prompt and the generated model response.

![Trace Input and Output](screenshots/02_trace_input_output.webp)

### 3. Trace Metadata

Displays model configuration, execution attributes and
additional tracing information.

![Trace Metadata](screenshots/03_trace_metadata.webp)

### 4. Token Usage Metadata

Displays the detailed input, output and total token consumption.

![Token Usage Metadata](screenshots/04_token_usage.webp)

## Challenges Faced and Solutions

### Python Interpreter Mismatch

**Issue:** The application returned a ModuleNotFoundError even
though the LangChain OpenAI package was already installed.

**Root Cause:** The dotenv CLI launched the global Python
interpreter instead of the shared virtual environment interpreter.

**Investigation:**

```powershell
python -c "import sys; print(sys.executable)"
```

The interpreter paths were compared between normal Python
execution and execution through the dotenv CLI.

**Solution:** Explicitly specify the virtual environment
Python executable when launching the application.

### AIMessage Attribute Access

**Issue:** An AttributeError occurred while attempting to
access `response.response_text`.

**Solution:** Access the generated response using
`response.content`.

### Response Metadata Access

**Issue:** Model information was initially accessed from
the incorrect metadata dictionary.

**Solution:** Use `usage_metadata` for token consumption
and `response_metadata` for model information and finish reason.

### Loop Indentation

**Issue:** Metadata print statements were initially placed
outside the for loop.

**Solution:** Move the statements inside the loop to display
metadata for every model invocation.

## Security Practices

- API credentials are stored outside the Python source code.
- Environment variables are loaded using the dotenv CLI.
- The actual `.env` file is excluded through `.gitignore`.
- The `.env.example` file contains no actual credentials.
- Git tracking status and relevant commit history were reviewed
  before submission.
- Virtual environment files are excluded from version control.

For production applications, a dedicated secrets management
solution should be used instead of plain-text environment files.

## Key Technical Learnings

- LangChain is an AI application development framework,
  not a language model.
- LangSmith provides observability and evaluation capabilities
  rather than performing model inference.
- AIMessage contains generated content and execution metadata.
- Environment variables enable tracing without modifying
  application logic.
- Virtual environments isolate Python dependencies.
- A successful model invocation does not necessarily guarantee
  successful application execution.
- Successful execution does not guarantee factual accuracy.
- Token consumption and response length are important
  considerations for AI application performance and cost.

## Enterprise AI Relevance

The concepts demonstrated in this project can be extended
to enterprise AI applications such as:

- Intelligent customer service automation
- Customer email classification
- Business document summarization
- AI-assisted sales and service processes
- Retrieval-Augmented Generation (RAG)
- Agentic AI workflows
- SAP BTP and SAP Sales and Service Cloud integrations

LangChain can support AI orchestration, while LangSmith
provides visibility into model execution and performance.

Deterministic application logic remains responsible for
business validations, authorization and transactional integrity.

These enterprise scenarios represent potential extensions
rather than features implemented in this assignment.

## Technical Revision Notes

Comprehensive technical notes covering architecture, implementation,
debugging, interview questions and enterprise use cases are
available here:

[Week 2 Day 3 – Technical Revision Notes](Week2_Day3_Revision_Notes.md)

## Conclusion

This assignment demonstrates the transition from interacting
with language models manually to integrating them programmatically
into an AI application.

By combining LangChain with LangSmith, the project establishes
a foundation for developing observable, maintainable and
cost-aware AI applications.

## Author

**Diveeth S**

SAP Business Process Consultant | AI Engineering Learner

Part of my AI Engineering Learning Journey.
