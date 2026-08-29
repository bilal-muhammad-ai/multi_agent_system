from crewai import Agent

from multi_agent.manager_agent.tools import MANAGER_TOOLS

MANAGER_LLM = "groq/openai/gpt-oss-20b"


def create_manager_agent() -> Agent:
    return Agent(
        role="You are AI Text Summarizer",
        goal=f"Summarize the text into a detailed summary",
        backstory="You are AI Text Summarizer who summarizes text into a detailed summary",
        llm=MANAGER_LLM,
        verbose=True,
    )
