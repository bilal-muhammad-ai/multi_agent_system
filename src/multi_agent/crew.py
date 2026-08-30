from crewai import Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task

from multi_agent.lead_agent.agent import create_lead_agent
from multi_agent.lead_agent.tasks import create_propose_solution_task
from multi_agent.manager_agent.agent import create_manager_agent
from multi_agent.manager_agent.tasks import summerize_requirements


@CrewBase
class MultiAgent:
    """Multi-agent crew with manager and lead agents."""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def manager_agent(self) -> Agent:
        return create_manager_agent()

    @task
    def summerize_requirements(self) -> Task:
        return summerize_requirements(create_manager_agent())

    @agent
    def lead_agent(self) -> Agent:
        return create_lead_agent()

    @task
    def propose_solution_task(self) -> Task:
        return create_propose_solution_task(
            create_lead_agent(),
            context=[self.summerize_requirements()],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the multi_agent crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            output_log_file="multi_agent_crew.log.txt",
            memory=True,
            chat_llm="ollama/qwen2.5:7b",
            embedder={
                "provider": "ollama",
                "config": {
                    "model_name": "nomic-embed-text:latest",
                    "url": "http://localhost:11434",
                },
            },
        )
