"""Dynamic workflow: Iterative content generation with review loops.

Demonstrates ADK 2.0 dynamic workflows using @node decorators and
ctx.run_node() for programmatic control flow including:
  - Sequential execution (draft -> review)
  - Loop routes (iterative refinement until quality threshold)
  - Parallel execution (multi-format publishing via asyncio.gather)
"""

from .agent import root_agent

__all__ = ["root_agent"]
