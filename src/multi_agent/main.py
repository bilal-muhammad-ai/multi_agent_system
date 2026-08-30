#!/usr/bin/env python
import warnings
import crewai.llms.cache as _crewai_cache
_crewai_cache.mark_cache_breakpoint = lambda msg: msg

from multi_agent.crew import MultiAgent

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """Run the crew."""
    inputs = {
        "requirements": "Same warehouse inventory project as before, but add supplier management and purchase orders",
    }

    try:
        MultiAgent().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise RuntimeError(f"An error occurred while running the crew: {e}") from e
