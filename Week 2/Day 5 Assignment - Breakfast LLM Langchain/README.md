# 🌿 Nourish AI – Intelligent Breakfast Generator

### Week 2 – Day 5 | AI Engineering Learning Journey

Nourish AI is an AI-powered breakfast recommendation application built using Python, LangChain, OpenAI and Streamlit.

The project started as a command-line application that generates five healthy breakfast ideas and was extended into an interactive web application with personalized preferences, real-time LLM response streaming and a customized user interface.

## 🎯 Project Objectives

- Understand LangChain's AIMessage response object.
- Extract generated text from LLM responses.
- Explore temperature and probabilistic response generation.
- Implement real-time LLM response streaming.
- Build an interactive AI-powered application using Streamlit.
- Combine AI generation with conventional Python validation.

## ✨ Key Features

- Personalized breakfast recommendations.
- Configurable cuisine and dietary preferences.
- Nutrition goal selection.
- Ingredient exclusion instructions.
- Adjustable LLM temperature.
- Streaming and non-streaming generation modes.
- Dynamic prompt construction.
- Python-based response format validation.
- Individual breakfast recommendation cards.
- Execution time measurement.
- Session state management.
- Downloadable breakfast recommendations.
- Custom forest-green and cream UI theme.
- Environment-based API credential management.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| LangChain | LLM integration |
| ChatOpenAI | OpenAI model interface |
| GPT-4o-mini | Breakfast recommendation generation |
| Streamlit | Interactive web application |
| python-dotenv | Environment variable management |
| HTML | Custom UI components |
| CSS | Application styling |
| TOML | Streamlit theme configuration |
| Regular Expressions | Response format validation |

## 📂 Project Structure

```text
Day 5 Assignment - Breakfast LLM Langchain/
│
├── .streamlit/
│   └── config.toml
│
├── screenshots/
│   ├── 01_cli_execution.png
│   ├── 02_nourish_ai_interface.png
│   └── 03_breakfast_recommendations.png
│
├── breakfast.py
├── breakfast_ui.py
├── style.css
├── requirements.txt
└── README.md
```

## 🏗️ Application Architecture

```text
User Interface / CLI
        │
        ▼
User Preferences
        │
        ▼
Dynamic Prompt Construction
        │
        ▼
LangChain ChatOpenAI
        │
        ▼
OpenAI API – GPT-4o-mini
        │
        ├── invoke()
        │   └── AIMessage
        │
        └── stream()
            └── AIMessageChunk Iterator
                    │
                    ▼
          Response Accumulation
                    │
                    ▼
          Python Format Validation
                    │
                    ▼
          Breakfast Recommendation Cards
                    │
                    ▼
          Session State and Download
```

The original CLI application extracts and prints the generated text directly. The enhanced Streamlit application additionally validates and renders the response as recommendation cards.

## ⚙️ Model Configuration

| Parameter | Value |
|---|---|
| Model | GPT-4o-mini |
| Default temperature | 0.7 |
| Configurable temperature range | 0.0–1.5 |
| Default streaming mode | Enabled |
| Expected recommendations | 5 |

## 📊 CLI Execution Results

The original assignment was executed twice using the same prompt and model configuration.

| Execution 1 | Execution 2 |
|---|---|
| Idli with Sambar | Vegetable Upma |
| Oats Upma | Oats Idli |
| Ragi Porridge | Moong Dal Chilla |
| Poha | Ragi Porridge |
| Vegetable Dosa | Poha |

### Observations

- Both executions generated exactly five numbered breakfast ideas.
- Two dishes were common across both executions.
- Eight distinct dish names were generated across the two executions.
- The outputs demonstrated probabilistic LLM response generation.
- Lower temperature generally improves consistency but does not guarantee identical responses.

### Initial AIMessage Inspection

Before extracting the textual response, the complete AIMessage object was inspected.

| Metric | Value |
|---|---|
| Input tokens | 102 |
| Output tokens | 203 |
| Total tokens | 305 |
| Model version | gpt-4o-mini-2024-07-18 |
| Finish reason | stop |

These metrics were recorded during the initial CLI execution before prompt refinement.

## ⚡ Streaming vs Non-Streaming

| Feature | Non-Streaming | Streaming |
|---|---|---|
| LangChain method | llm.invoke() | llm.stream() |
| Response type | AIMessage | AIMessageChunk iterator |
| Output delivery | Complete response | Incremental chunks |
| UI rendering | After generation | Progressive rendering |

Streaming improves perceived responsiveness by displaying generated content as it becomes available. It does not necessarily reduce total generation time.

The application uses Streamlit's `st.write_stream()` to display live responses. Once generation completes, the accumulated response is validated and transformed into individual breakfast recommendation cards.

## 🧠 Key Technical Learnings

- AIMessage content and response metadata.
- AIMessageChunk objects and streaming iterators.
- Temperature and probabilistic token sampling.
- Dynamic prompt engineering.
- Streamlit forms and session state.
- Measuring elapsed execution time using time.perf_counter().
- Regular expression-based response validation.
- HTML escaping for generated content.
- Custom HTML rendering using st.html().
- Separation of application logic, styling and configuration.
- Combining generative AI with deterministic programming.

## 🚀 Installation and Execution

### 1. Prerequisites

- Python 3.12
- OpenAI API key
- Internet connection
- Git

### 2. Create a Virtual Environment

```powershell
py -3.12 -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure the API Key

Set the OPENAI_API_KEY environment variable or configure the centralized `.env` file in the root of the AI Engineering Learning repository.

Example `.env` configuration:

```env
OPENAI_API_KEY=your_openai_api_key
```

The application loads the centralized environment file using python-dotenv.

Never commit API keys, actual environment files or virtual environments to GitHub.

### 5. Run the CLI Application

```powershell
python breakfast.py
```

### 6. Run the Streamlit Application

```powershell
python -m streamlit run breakfast_ui.py
```

Open the local Streamlit URL displayed in the terminal, typically:

http://localhost:8501

### Existing Repository Environment

When using the shared Python 3.12 virtual environment in the repository root, execute the following commands from the Day 5 assignment folder.

CLI:

```powershell
& "../../venv312/Scripts/python.exe" breakfast.py
```

Streamlit:

```powershell
& "../../venv312/Scripts/python.exe" -m streamlit run breakfast_ui.py
```

## 📸 Application Screenshots

### CLI Execution

![CLI Execution](screenshots/01_cli_execution.png)

### Nourish AI Interface

![Nourish AI Interface](screenshots/02_nourish_ai_interface.png)

### Generated Breakfast Recommendations

![Breakfast Recommendations](screenshots/03_breakfast_recommendations.png)

## 🧪 Functional Testing

- CLI response generation and formatting.
- Comparison of repeated LLM executions.
- Streamlit application startup.
- Streaming response generation.
- Non-streaming response generation.
- Dynamic user preference handling.
- Session state persistence.
- Download functionality.

## ⚠️ Current Limitations

- Generated recommendations are not independently validated by a nutrition expert.
- Ingredient exclusions are prompt-based and cannot guarantee allergen safety.
- Format validation checks response structure rather than factual or nutritional accuracy.
- LLM responses may vary between executions.
- OpenAI API access requires an internet connection and may incur usage charges.
- Session state is not permanent database storage.
- Custom CSS may require adjustments across Streamlit versions.

## 🔮 Future Enhancements

- Calorie and macronutrient estimation using verified nutritional data.
- Weekly personalized meal planning.
- Structured output using Pydantic.
- Nutritional database integration.
- Ingredient availability and budget-based recommendations.
- Persistent user profiles and meal history.
- Time-to-first-token measurement.
- Streaming token usage and API cost monitoring.

## 👨‍💻 Author

**Diveeth S**

SAP Business Process Consultant | SAP CX | SAP BTP | AI Engineering

Developed as part of the Social Eagle AI Engineering Learning Journey.

---

🌿 Nourish AI – Good mornings begin with good food.