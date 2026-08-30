from crewai import Agent

LLM = "ollama/qwen2.5:7b"


def create_manager_agent() -> Agent:
    return Agent(
        role="You are AI Text Summarizer",
        goal=f"Summarize the requirements of a website into 3-4 sentence summary",
        backstory="You are AI Text Summarizer who summarizes the requirements of a website into 3-4 sentence summary",
        llm=LLM,
        verbose=True,
        memory=False,
    )
