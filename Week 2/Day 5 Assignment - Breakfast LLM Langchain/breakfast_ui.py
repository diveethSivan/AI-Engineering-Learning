
import os
import re
import time
import html
import streamlit as st

from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


# ==========================================
# 1. ENVIRONMENT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

env_path = BASE_DIR.parents[1] / ".env"
load_dotenv(dotenv_path=env_path)

st.set_page_config(
    page_title="Nourish AI | Healthy Breakfast",
    page_icon="🌿",
    layout="wide"
)

if not os.getenv("OPENAI_API_KEY"):
    st.error("OpenAI API key is not available.")
    st.stop()


# ==========================================
# 2. LOAD CUSTOM CSS
# ==========================================

css_path = BASE_DIR / "style.css"

if css_path.exists():
    css = css_path.read_text(encoding="utf-8")
    st.html(f"<style>{css}</style>")


# ==========================================
# 3. SESSION STATE
# ==========================================

if "last_response" not in st.session_state:
    st.session_state.last_response = None


# ==========================================
# 4. BREAKFAST CARD RENDERER
# ==========================================

def render_breakfast_cards(response):

    lines = [
        line.strip()
        for line in response.splitlines()
        if line.strip()
    ]

    # Extract numbered breakfast ideas
    matches = [
        re.match(r"^(\d+)\.\s+(.+)$", line)
        for line in lines
    ]

    # Validate exactly five numbered ideas
    valid_format = (
        len(matches) == 5
        and all(matches)
        and [
            int(match.group(1))
            for match in matches
        ] == [1, 2, 3, 4, 5]
    )

    # Display original response if validation fails
    if not valid_format:
        st.warning(
            "The response did not match the expected "
            "five-item format."
        )
        st.markdown(response)
        return

    # Extract and validate dish names and descriptions
    dishes = []

    for match in matches:

        number = int(match.group(1))
        content = match.group(2)

        name, separator, description = content.partition(":")

        if not separator or not name.strip() or not description.strip():
            st.warning(
                "The response did not contain the expected "
                "dish name and description format."
            )
            st.markdown(response)
            return

        dishes.append({
            "number": number,
            "name": html.escape(name.strip().strip("*")),
            "description": html.escape(description.strip())
        })

    # Render individual breakfast cards
    for dish in dishes:

        st.html(
            f"""
            <div class="breakfast-card">

                <div class="breakfast-number">
                    {dish['number']:02d}
                </div>

                <div>
                    <div class="breakfast-name">
                        {dish['name']}
                    </div>

                    <div class="breakfast-description">
                        {dish['description']}
                    </div>
                </div>

            </div>
            """
        )


# ==========================================
# 5. BRAND AND HERO SECTION
# ==========================================

st.html("""
<div class="brand-title">
    🌿 Nourish AI
</div>

<div class="brand-subtitle">
    INTELLIGENT MEAL PLANNING
</div>

<div class="hero">

    <div class="hero-label">
        A HEALTHIER START
    </div>

    <div class="hero-title">
        Good mornings begin<br>
        with good food.
    </div>

    <div class="hero-description">
        Discover five personalized breakfast ideas,
        thoughtfully generated for your lifestyle.

        <br><br>

        🌱 Personalized preferences &nbsp; | &nbsp;
        ⚡ Real-time AI generation
    </div>

</div>
""")


# ==========================================
# 6. MODEL CONFIGURATION
# ==========================================

with st.sidebar:

    st.header("⚙️ AI Configuration")

    st.caption("GENERATION ENGINE")

    st.success("GPT-4o-mini")

    st.divider()

    temperature = st.slider(
        "Model Temperature",
        min_value=0.0,
        max_value=1.5,
        value=0.7,
        step=0.1
    )

    enable_streaming = st.toggle(
        "Enable Live Streaming",
        value=True
    )

    st.info(
        "Lower temperature generally improves "
        "consistency. Higher temperature allows "
        "more variation."
    )

    st.divider()

    st.subheader("Technology Stack")

    st.markdown("""
- Python
- LangChain
- OpenAI
- Streamlit
""")

    st.caption("AI Engineering Learning Journey")
    st.caption("Developed by Diveeth S")


# ==========================================
# 7. USER PREFERENCES
# ==========================================

st.subheader("Your Breakfast Preferences")

with st.form("breakfast_form"):

    col1, col2 = st.columns(2)

    with col1:

        cuisine = st.selectbox(
            "Cuisine Preference",
            [
                "South Indian",
                "North Indian",
                "Continental",
                "Mixed"
            ]
        )

        goal = st.selectbox(
            "Nutrition Goal",
            [
                "Balanced nutrition",
                "High protein",
                "Weight management"
            ]
        )

    with col2:

        diet = st.selectbox(
            "Dietary Preference",
            [
                "Vegetarian",
                "Vegan",
                "Non-vegetarian"
            ]
        )

        allergies = st.text_input(
            "Ingredients to Avoid",
            placeholder="Example: Peanuts, mushrooms"
        )

    submitted = st.form_submit_button(
        "✨ Generate My Breakfast Ideas",
        use_container_width=True
    )


# ==========================================
# 8. RESPONSE GENERATION
# ==========================================

if submitted:

    st.session_state.last_response = None

    prompt = f"""
Act as a healthy meal-planning assistant.

Suggest exactly 5 healthy breakfast ideas.

User Preferences:
- Cuisine: {cuisine}
- Dietary preference: {diet}
- Nutrition goal: {goal}
- Ingredients to avoid: {allergies or "None specified"}

Requirements:
- Use affordable, locally available ingredients.
- Include protein, fiber and complex carbohydrates.
- Avoid deep-fried foods and excessive added sugar.
- Respect dietary preferences and ingredient exclusions.
- Suggest practical breakfast dishes.

Response format:
- Return exactly 5 numbered lines.
- Number the ideas from 1 to 5.
- Use the format: Number. Dish Name: Brief description
- Maximum 15 words per breakfast idea.
- Do not use Markdown bold formatting.
- Do not include blank lines between ideas.
- No introduction, heading or conclusion.
"""

    live_container = None

    try:

        # Initialize the language model
        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=temperature
        )

        # Start execution timer
        start_time = time.perf_counter()

        # Streaming mode
        if enable_streaming:

            live_container = st.empty()

            with live_container.container():

                st.caption(
                    "✨ Preparing your morning menu..."
                )

                response = st.write_stream(
                    llm.stream(prompt)
                )

            # Remove temporary streaming output
            live_container.empty()

        # Non-streaming mode
        else:

            with st.spinner(
                "Preparing your morning menu..."
            ):

                reply = llm.invoke(prompt)
                response = reply.content

        # Calculate elapsed execution time
        execution_time = (
            time.perf_counter() - start_time
        )

        # Validate response type
        if not isinstance(response, str):
            raise TypeError(
                "Expected a text response from the model."
            )

        # Validate non-empty response
        if not response.strip():
            raise ValueError(
                "The model returned an empty response."
            )

        # Persist the generated response
        st.session_state.last_response = {
            "content": response,
            "execution_time": execution_time,
            "streaming": enable_streaming,
            "temperature": temperature,
            "cuisine": cuisine,
            "diet": diet,
            "goal": goal
        }

    except Exception as error:

        if live_container is not None:
            live_container.empty()

        st.error(
            "Unable to generate breakfast ideas. "
            "Please try again."
        )

        st.caption(
            f"Error type: {type(error).__name__}"
        )


# ==========================================
# 9. DISPLAY BREAKFAST CARDS
# ==========================================

result = st.session_state.last_response

if result:

    st.divider()

    st.subheader("🍽️ Your Morning Menu")

    st.caption(
        f"{result['cuisine']} • "
        f"{result['diet']} • "
        f"{result['goal']}"
    )

    # Render generated breakfast ideas
    render_breakfast_cards(result["content"])

    st.divider()

    # Display generation metrics
    st.subheader("Generation Insights")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Execution Time",
        f"{result['execution_time']:.2f} s"
    )

    col2.metric(
        "Temperature",
        result["temperature"]
    )

    col3.metric(
        "Streaming",
        "Enabled" if result["streaming"] else "Disabled"
    )

    # Download generated response
    st.download_button(
        label="⬇ Download Breakfast Ideas",
        data=result["content"],
        file_name="nourish_ai_breakfast.txt",
        mime="text/plain",
        use_container_width=True
    )


# ==========================================
# 10. FOOTER
# ==========================================

st.caption(
    "AI-generated meal suggestions. Verify ingredients "
    "and allergens before preparing or consuming meals."
)

st.html("""
<div class="app-footer">

    NOURISH AI · POWERED BY LANGCHAIN & OPENAI

    <br>

    Designed and developed by Diveeth S

</div>
""")
    