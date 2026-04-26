"""Graph-based workflow: Content classification and routing pipeline.

Demonstrates ADK 2.0 graph-based workflows using the Workflow class with
edges for deterministic routing. An LLM agent classifies incoming content,
a router function maps the classification to handler branches, and
specialized handler functions produce category-specific responses.
"""

from .agent import root_agent

__all__ = ["root_agent"]
