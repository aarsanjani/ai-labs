"""Collaborative agent team for research and analysis.

This module demonstrates ADK 2.0's collaborative agent capabilities.
A coordinator agent ("research_director") delegates work to three
specialist sub-agents, each configured with an appropriate mode:

  - fact_checker    (single_turn) : quick fact verification
  - deep_researcher (task)        : in-depth research with clarifications
  - report_writer   (task)        : compiles findings into a report

The coordinator automatically gets `request_task_<name>` tools injected
by ADK so it can dispatch work and collect results.

Architecture:
    User -> research_director (coordinator)
              |-> fact_checker      [single_turn, parallel-safe]
              |-> deep_researcher   [task, may ask user questions]
              |-> report_writer     [task, produces final report]
"""

from google.adk import Agent

from ..shared.tools import (
    calculate_readability_score,
    format_as_markdown,
    get_current_timestamp,
    word_count,
)


# ---------- Sub-agents ----------

fact_checker = Agent(
    name="fact_checker",
    model="gemini-2.5-flash",
    mode="single_turn",
    instruction="""You are a fact-checking specialist. When given a claim or
statement, verify it and return a concise verdict:
  - VERIFIED / UNVERIFIED / PARTIALLY TRUE
  - A one-sentence explanation
  - Confidence level (HIGH / MEDIUM / LOW)

Be precise and cite your reasoning.""",
)

deep_researcher = Agent(
    name="deep_researcher",
    model="gemini-2.5-flash",
    mode="task",
    instruction="""You are a thorough research analyst. When given a topic:
1. Identify 3-5 key aspects worth investigating.
2. For each aspect, provide detailed findings with supporting evidence.
3. Highlight any controversies or open questions.
4. If the topic is ambiguous, ask the user for clarification before proceeding.

Structure your output clearly with headers and bullet points.""",
    tools=[get_current_timestamp],
)

report_writer = Agent(
    name="report_writer",
    model="gemini-2.5-flash",
    mode="task",
    instruction="""You are an expert technical writer. When given research
findings, compile them into a well-structured report:
1. Executive Summary (2-3 sentences)
2. Key Findings (bulleted list)
3. Detailed Analysis (organized by theme)
4. Conclusions and Recommendations

Use clear, professional language appropriate for a technical audience.
Include the word count at the end of the report.""",
    tools=[word_count, format_as_markdown, calculate_readability_score],
)


# ---------- Coordinator ----------

root_agent = Agent(
    name="research_director",
    model="gemini-2.5-flash",
    sub_agents=[fact_checker, deep_researcher, report_writer],
    instruction="""You are a Research Director coordinating a team of specialists.
Your role is to understand the user's research needs and delegate to the
right team members:

TEAM MEMBERS (use request_task_<name> to delegate):
  - fact_checker: Use for quick verification of specific claims or facts.
    Fast, single-turn, no follow-up questions. Good for parallel checks.
  - deep_researcher: Use for in-depth investigation of complex topics.
    May ask the user clarifying questions. Use for thorough analysis.
  - report_writer: Use to compile findings into a polished report.
    Give it the collected research to format professionally.

WORKFLOW:
1. Understand what the user needs.
2. If it is a simple fact check, delegate to fact_checker.
3. For complex research, delegate to deep_researcher first, then pass
   results to report_writer for final formatting.
4. You may run multiple fact checks in parallel for efficiency.
5. Always present the final output to the user with a brief summary
   of what was done.

Be proactive about delegating rather than doing research yourself.""",
)
