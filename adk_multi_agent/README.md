# Multi-Agent System with Google ADK 2.0

A comprehensive multi-agent system built with [Google Agent Development Kit (ADK) 2.0](https://google.github.io/adk-docs/2.0/), showcasing all three major ADK 2.0 features: **Graph-based Workflows**, **Collaborative Agent Teams**, and **Dynamic Workflows**.

## Architecture Overview

```
adk_multi_agent/
|
|-- graph_workflow/          # Example 1: Graph-based deterministic routing
|   |-- __init__.py
|   +-- agent.py             # Workflow with edges, routing, branching
|
|-- collaborative_team/      # Example 2: Coordinator + specialist sub-agents
|   |-- __init__.py
|   +-- agent.py             # Agent modes: single_turn, task
|
|-- dynamic_pipeline/        # Example 3: @node workflows with loops & parallelism
|   |-- __init__.py
|   +-- agent.py             # ctx.run_node, while loops, asyncio.gather
|
|-- shared/                  # Shared schemas and tool functions
|   |-- __init__.py
|   |-- schemas.py           # Pydantic models
|   +-- tools.py             # Reusable tool functions
|
|-- pyproject.toml
|-- .env.example
+-- README.md
```

---

## Prerequisites

- Python 3.10+
- A Google API key ([get one here](https://aistudio.google.com/apikey))

## Quick Start

### 1. Install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install google-adk --pre
```

### 2. Configure environment

```bash
cp adk_multi_agent/.env.example adk_multi_agent/.env
# Edit .env and add your GOOGLE_API_KEY
```

### 3. Run any example

```bash
# Graph-based workflow (content classifier & router)
adk web adk_multi_agent/graph_workflow

# Collaborative agent team (research coordinator)
adk web adk_multi_agent/collaborative_team

# Dynamic workflow (iterative content pipeline)
adk web adk_multi_agent/dynamic_pipeline
```

Each command launches ADK's built-in web UI at `http://localhost:8000`.

---

## Example 1: Graph-based Workflow

**File:** `graph_workflow/agent.py`

Demonstrates ADK 2.0's `Workflow` class with graph edges for deterministic routing.

### What it does

A support-ticket classifier that routes user messages to specialized handlers:

```
START --> classifier_agent --> route_by_category --> {
    "BUG_REPORT":       handle_bug_report,
    "FEATURE_REQUEST":  handle_feature_request,
    "QUESTION":         handle_question,
    "FEEDBACK":         handle_feedback,
} --> format_response
```

### Key ADK 2.0 concepts

- **`Workflow` class** with `edges` array defining the execution graph
- **`Event(route=...)`** for conditional branching based on classifier output
- **`Event(message=...)`** for emitting final user-facing responses
- Mix of LLM agents and pure Python functions as graph nodes

### Try it

```
> "The login button doesn't work on mobile devices"
  -> Routes to BUG_REPORT handler

> "It would be great to have dark mode"
  -> Routes to FEATURE_REQUEST handler
```

---

## Example 2: Collaborative Agent Team

**File:** `collaborative_team/agent.py`

Demonstrates ADK 2.0's collaborative agent modes with a coordinator pattern.

### What it does

A research director coordinates three specialist agents:

```
User --> research_director (coordinator)
           |
           |-- fact_checker      [mode=single_turn]  (fast, no interaction)
           |-- deep_researcher   [mode=task]          (thorough, may clarify)
           +-- report_writer     [mode=task]          (compiles final report)
```

### Key ADK 2.0 concepts

- **Agent `mode`** parameter: `single_turn`, `task`, `chat`
- **Auto-injected tools**: `request_task_fact_checker`, `request_task_deep_researcher`, etc.
- **Automatic return** to coordinator after sub-agent task completion
- **Context isolation** for parallel sub-agent execution
- Sub-agents with their own **tools** (word_count, format_as_markdown, etc.)

### Try it

```
> "Research the current state of quantum computing and its potential
   impact on cryptography"
  -> Coordinator delegates to deep_researcher, then report_writer

> "Is it true that Python is the most popular programming language in 2026?"
  -> Coordinator delegates to fact_checker for quick verification
```

---

## Example 3: Dynamic Workflow

**File:** `dynamic_pipeline/agent.py`

Demonstrates ADK 2.0's dynamic workflows with `@node` decorators and `ctx.run_node()`.

### What it does

An iterative content creation pipeline with quality gates:

```
START --> content_pipeline(@node)
           |
           |-- 1. writer_agent         (generate draft)
           |-- 2. reviewer_agent       (score & feedback)
           |-- 3. LOOP: revise if score < 7 (max 3 iterations)
           |-- 4. PARALLEL: format_markdown + format_html
           +-- 5. Return combined results
```

### Key ADK 2.0 concepts

- **`@node` decorator** for wrapping functions as workflow nodes
- **`ctx.run_node()`** for invoking nodes and getting results directly
- **`yield Event(state=...)`** for emitting intermediate state during loops
- **`while` loop** for iterative refinement until quality threshold
- **`asyncio.gather()`** for parallel node execution
- **`rerun_on_resume=True`** for durable, resumable workflows

### Try it

```
> "Write a blog post about the benefits of test-driven development"
  -> Writer drafts, reviewer scores, loop refines, parallel formats
  -> Returns Markdown + HTML outputs with revision stats
```

---

## ADK 2.0 Feature Summary

| Feature | Example | Key API |
|---|---|---|
| Graph-based Workflows | `graph_workflow/` | `Workflow(edges=[...])`, `Event(route=...)` |
| Collaborative Agents | `collaborative_team/` | `Agent(mode="task")`, `sub_agents=[...]` |
| Dynamic Workflows | `dynamic_pipeline/` | `@node`, `ctx.run_node()`, `asyncio.gather()` |

## Design Patterns Demonstrated

1. **Sequential Pipeline** - Agents execute in order, passing state downstream
2. **Coordinator/Dispatcher** - Central agent routes to specialists via modes
3. **Conditional Routing** - Graph edges with dictionary-based branching
4. **Generator & Critic Loop** - Writer + reviewer with iterative refinement
5. **Parallel Fan-Out** - Concurrent formatting via `asyncio.gather()`
6. **Shared State** - `yield Event(state=...)` for inter-node communication

## References

- [ADK 2.0 Documentation](https://google.github.io/adk-docs/2.0/)
- [Graph-based Workflows](https://google.github.io/adk-docs/workflows/)
- [Collaborative Agents](https://google.github.io/adk-docs/workflows/collaboration/)
- [Dynamic Workflows](https://google.github.io/adk-docs/workflows/dynamic/)
- [ADK Python GitHub](https://github.com/google/adk-python)
