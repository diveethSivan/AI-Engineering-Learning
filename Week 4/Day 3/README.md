# AI Travel Planner Agent using CrewAI

## Overview

A command-line AI travel planner built using Python, CrewAI and OpenAI. The application accepts a city name and generates three tourist attraction recommendations, each with a description and a practical visiting tip.

Developed as part of Social Eagle AI Engineering — Week 4, Day 3.

## Features

- Dynamic city input through the terminal
- Specialized travel planning agent with role, goal and backstory
- Task-driven execution using CrewAI
- OpenAI GPT-4.1-mini integration
- Numbered recommendations with descriptions and visiting tips
- Environment-based API configuration
- Verbose execution logging

## Architecture

```mermaid
flowchart TD
    A[User enters city] --> B[Crew kickoff with city input]
    B --> C[Travel Planning Task]
    C --> D[Travel Planner Agent]
    D --> E[OpenAI GPT-4.1-mini]
    E --> F[CrewOutput]
    F --> G[Print travel recommendations]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12.10 | Application development |
| CrewAI 1.15.56 | Agent and task orchestration |
| OpenAI GPT-4.1-mini | Recommendation generation |
| python-dotenv | Environment configuration |

## Project Structure

```text
Week 4/Day 3/
├── travel_planner.py
├── requirements.txt
└── README.md
```

The application reuses the repository-level `.env` file and uses a dedicated Python 3.12 virtual environment. Neither the environment file nor the virtual environment should be committed.

## Setup and Installation

From the assignment directory, run the following commands in Windows PowerShell.

### 1. Create and activate a virtual environment

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project directory or an ancestor directory if one does not already exist:

```dotenv
OPENAI_API_KEY=your_openai_api_key
MODEL=openai/gpt-4.1-mini
```

The application uses `find_dotenv()` and `load_dotenv()` to locate and load configuration. Never commit real API credentials. Ensure the repository `.gitignore` includes:

```gitignore
.env
venv/
__pycache__/
```

### 4. Run the application

```powershell
python travel_planner.py
```

Enter a city when prompted, for example `Singapore`. OpenAI API access and available API credits are required.

## Execution Flow

1. Load environment variables.
2. Collect the city name using `input()`.
3. Initialize the travel planning Agent with its role, goal, backstory and LLM configuration.
4. Define a Task with a dynamic `{city}` placeholder and expected output instructions.
5. Assemble the Crew with the Agent and Task.
6. Execute `kickoff(inputs={"city": city})` to interpolate the city and run the task.
7. Print the resulting CrewOutput.

## Functional Testing

The application was manually tested with three different city inputs. All three runs completed successfully and returned three numbered attractions with descriptions and visiting tips.

| City | Generated attractions | Functional result |
|---|---|---|
| Coimbatore | Marudamalai Temple, VOC Park and Zoo, Siruvani Waterfalls and Dam | Passed |
| Singapore | Gardens by the Bay, Marina Bay Sands SkyPark, Chinatown Heritage Centre | Passed |
| Paris, France | Eiffel Tower, Louvre Museum, Notre-Dame Cathedral | Passed |

These are observed model outputs, not independently verified travel recommendations. Current access, opening hours and factual accuracy were not tested.

## Key Learnings

- Separating agent responsibilities from task-specific instructions
- Dynamic input interpolation using CrewAI kickoff inputs
- Understanding Agent, Task, Crew and CrewOutput
- Using environment variables for credential management
- Distinguishing successful execution from factual accuracy
- Understanding when a single agent with tools is preferable to a multi-agent architecture
- Distinguishing probabilistic LLM generation from deterministic validation

## Current Limitations

- Recommendations rely on the LLM's existing knowledge, without live search or RAG grounding.
- Output structure and attraction count are prompt-guided rather than programmatically enforced.
- Current attraction availability, ticket prices and visiting conditions are not independently verified.
- Empty input, API failures and network failure handling have not been tested.

## Future Enhancements

- Input validation and graceful error handling
- Pydantic structured output and deterministic attraction-count validation
- Live web search for current information and source citations
- RAG integration for trusted destination knowledge
- Calculator tool for deterministic budget calculations
- Bounded retries for failed or invalid responses
- Multi-agent research and verification when justified by complexity
- Streamlit interface

## Author

Diveeth S — Social Eagle AI Engineering Learning Journey
