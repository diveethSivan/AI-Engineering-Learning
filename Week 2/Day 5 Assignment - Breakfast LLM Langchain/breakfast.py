
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load centralized environment variables
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path)

# Validate API key availability
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OpenAI API key is not available.")

# Initialize the LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# Define the prompt
prompt = """
Act as a South Indian vegetarian meal-planning assistant.

Suggest exactly 5 healthy breakfast ideas.

Requirements:
- Use affordable, locally available ingredients.
- Include a balance of protein, fiber and complex carbohydrates.
- Avoid deep-fried foods and excessive added sugar.
- Each breakfast should be practical to prepare.

Response format:
- Return exactly 5 numbered lines.
- Number the ideas from 1 to 5.
- Each line must contain a breakfast name and a brief description.
- Maximum 15 words per breakfast idea.
- Do not include blank lines between ideas.
- Do not include an introduction, heading or conclusion.
"""

# Invoke the LLM
reply = llm.invoke(prompt)

# Print the complete message object for initial inspection
print(reply.content)
