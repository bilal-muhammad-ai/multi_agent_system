from crewai import Agent, Task


def create_create_task_1(agent: Agent) -> Task:
    return Task(
        description="Summarize the {topic} into a detailed summary",
        expected_output="A detailed summary of the topic",
        agent=agent,
    )
