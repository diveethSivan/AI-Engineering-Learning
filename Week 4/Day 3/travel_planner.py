import os
from dotenv import load_dotenv, find_dotenv
from crewai import Agent, Task, Crew


env_path = find_dotenv()
load_dotenv(env_path)

city = input("Which city? ").strip()

planner_agent = Agent(
    role = "Highly Experienced Executive Travel Planning Consultant",
    goal=(
        "Recommend relevant, memorable and practical "
        "tourist attractions for first-time travellers."
    ),
    backstory=(
        "You are an experienced travel planning consultant "
        "with extensive knowledge of tourist destinations, "
        "local culture and historical landmarks worldwide. "
        "You specialize in helping first-time travellers "
        "discover popular attractions and unique experiences. "
        "You provide concise, practical travel recommendations "
        "without inventing information or assuming user preferences."
    ),
    llm = os.getenv("MODEL"),
    verbose = True
)

travel_task = Task(
     description=(
        "Recommend exactly three genuine tourist attractions in {city}. "
        "Explain why each place is worth visiting and provide "
        "one practical visiting tip for each attraction. "
        "Avoid fabricated information."
    ),

    expected_output=(
        "A numbered list of exactly three tourist attractions. "
        "Each recommendation must contain the place name, "
        "a brief description and one practical visiting tip. "
        "Do not include introductory or concluding paragraphs."
    ),
    agent = planner_agent
)

travel_crew = Crew(
    agents=[planner_agent],
    tasks=[travel_task],
    verbose=True
)

result = travel_crew.kickoff(
    inputs={"city": city}
)

print("\n===== TRAVEL RECOMMENDATIONS =====\n")
print(result)