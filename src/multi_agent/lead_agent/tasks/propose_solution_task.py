from crewai import Agent, Task


def create_propose_solution_task(agent: Agent, context: list[Task]) -> Task:
    return Task(
        description=(
            "Using the summarized requirements from the previous step, "
            "propose a high-level technical solution. Cover: "
            "(1) architecture overview, (2) recommended tech stack, "
            "(3) key components and how they interact in 6-7 points."
        ),
        expected_output=(
            "A high-level solution proposal with architecture overview, "
            "tech stack recommendations, and key components in 6-7 points."
        ),
        agent=agent,
        context=context,
    )
