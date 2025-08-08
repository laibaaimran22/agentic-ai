# main.py
import os
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel
from agents.run import RunConfig
from openai import AsyncOpenAI
from roadmap_tool import get_career_roadmap

# Load environment variables
load_dotenv()

# Connect AsyncOpenAI to Gemini's base URL
client = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Use Gemini model via OpenAIChatCompletionsModel
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client
)

# Create RunConfig for Runner
config = RunConfig(model=model, tracing_disabled=True)

# Define agents
career_agent = Agent(
    name="CareerAgent",
    instructions="You are a career expert. Ask about interests and suggest one career field.",
    model=model
)

skill_agent = Agent(
    name="SkillAgent",
    instructions="You provide skill-building roadmaps using the get_career_roadmap tool.",
    model=model,
    tools=[get_career_roadmap]
)

job_agent = Agent(
    name="JobAgent",
    instructions="You suggest job titles for the given career field.",
    model=model
)

def main():
    print("\U0001F393 Career Mentor Agent\n")

    # Step 1: CareerAgent
    interest = input("💬 What are your interests? → ")
    result1 = Runner.run_sync(career_agent, interest, run_config=config)
    field = result1.final_output.strip()
    print("\n📌 Suggested Career:", field)

    # Step 2: SkillAgent
    result2 = Runner.run_sync(skill_agent, field, run_config=config)
    print("\n📚 Required Skills:", result2.final_output)

    # Step 3: JobAgent
    result3 = Runner.run_sync(job_agent, field, run_config=config)
    print("\n💼 Possible Jobs:", result3.final_output)

if __name__ == "__main__":
    main()
