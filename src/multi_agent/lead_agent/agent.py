from crewai import Agent

LEAD_LLM = "ollama/qwen2.5:7b"


def create_lead_agent() -> Agent:
    return Agent(
        role="Technical Lead / Solution Architect",
        goal="Propose a high-level technical solution based on summarized requirements into 6-7 points",
        backstory=(
            "You are a senior technical lead who translates business requirements "
            "into clear architecture and implementation direction."
        ),
        llm=LEAD_LLM,
        verbose=True,
        memory=False,
    )
