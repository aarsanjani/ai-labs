"""Collaborative agent team: Research coordinator with specialist sub-agents.

Demonstrates ADK 2.0 collaborative agents with a coordinator parent agent
that delegates tasks to specialized sub-agents operating in different modes:
  - single_turn: for fast, non-interactive lookups
  - task: for multi-step work that may ask clarifying questions
"""

from .agent import root_agent

__all__ = ["root_agent"]
