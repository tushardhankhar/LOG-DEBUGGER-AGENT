from crewai import Agent
from dotenv import load_dotenv
from crewai import LLM

load_dotenv()

llm = LLM(
    model="ollama/mistral",   # local model
    base_url="http://localhost:11434"
)


def create_debug_agent():
    return Agent(
        role="Senior Debugging Engineer",
        goal="Identify and analyse the bug and give the soltion to fix it.",
        backstory="You are an expert in debugging and fixing bugs",
        llm=llm,
        verbose=True
    )