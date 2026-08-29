# multi_agent

A crewAI project using the Python SDK with `@CrewBase` decorators.

## Running

```bash
crewai run
```

Or directly:

```bash
uv run run_crew
```

## Project Structure

- `src/multi_agent/crew.py` — Crew assembly (`@CrewBase`, agents, tasks)
- `src/multi_agent/main.py` — Entry point (`run()`)
- `src/multi_agent/manager_agent/` — Manager agent package
  - `agent.py` — Agent factory
  - `tools/` — Manager-specific tools
  - `tasks/` — Manager-specific tasks
- `knowledge/` — Knowledge files for agents
