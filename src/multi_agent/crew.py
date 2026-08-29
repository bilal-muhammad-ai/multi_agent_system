from crewai import Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task

from multi_agent.manager_agent.agent import create_manager_agent
from multi_agent.manager_agent.tasks import create_create_task_1


@CrewBase
class MultiAgent:
    """Multi-agent crew with a manager agent."""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def manager_agent(self) -> Agent:
        return create_manager_agent()

    @task
    def create_task_1_task(self) -> Task:
        return create_create_task_1(create_manager_agent())

    @crew
    def crew(self) -> Crew:
        """Creates the multi_agent crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            memory=False,
        )
