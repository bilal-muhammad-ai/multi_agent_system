from crewai import Agent, Task


def summerize_requirements(agent: Agent) -> Task:
    return Task(
        description="Summarize the {requirements} into a 3-4 sentence summary"
                    "Make sure to check with a human if the summary is good before finalizing your answer.",
        expected_output="A 3-4 sentence summary of the requirements",
        agent=agent,
        human_input=True

    )
