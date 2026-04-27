"""Graph-based workflow agent for content classification and routing.

This module demonstrates ADK 2.0's graph-based workflow capabilities.
A Workflow graph classifies user messages into categories (BUG_REPORT,
FEATURE_REQUEST, QUESTION, FEEDBACK) and routes them to specialized
handler functions that produce category-specific responses.

Architecture:
    START -> classifier_agent -> route_by_category -> {
        "BUG_REPORT":       handle_bug_report,
        "FEATURE_REQUEST":  handle_feature_request,
        "QUESTION":         handle_question,
        "FEEDBACK":         handle_feedback,
    }
"""

from google.adk import Agent, Event, Workflow
from pydantic import BaseModel


# ---------- Schemas ----------

class Classification(BaseModel):
    """Structured output from the classifier agent."""
    category: str
    priority: str
    summary: str


# ---------- Nodes ----------

classifier_agent = Agent(
    name="classifier_agent",
    model="gemini-2.5-flash",
    instruction="""You are a support-ticket classifier. Analyse the user's
message and classify it into exactly ONE of these categories:
  - BUG_REPORT
  - FEATURE_REQUEST
  - QUESTION
  - FEEDBACK

Also assign a priority (LOW, MEDIUM, HIGH) and write a one-sentence summary.

Return ONLY valid JSON matching this schema:
{"category": "...", "priority": "...", "summary": "..."}""",
    output_schema=str,
)


def route_by_category(node_input: str) -> Event:
    """Parse the classifier output and emit a route event."""
    import json
    try:
        data = json.loads(node_input)
        category = data.get("category", "QUESTION").upper()
    except (json.JSONDecodeError, AttributeError):
        category = "QUESTION"

    valid = {"BUG_REPORT", "FEATURE_REQUEST", "QUESTION", "FEEDBACK"}
    if category not in valid:
        category = "QUESTION"

    return Event(route=category)


def handle_bug_report():
    """Process a bug report classification."""
    return Event(
        message=(
            "**Bug Report Acknowledged**\n\n"
            "Your issue has been logged in our bug tracker. "
            "A developer will triage it within 24 hours.\n\n"
            "---\n*Processed by Graph Workflow Pipeline*"
        )
    )


def handle_feature_request():
    """Process a feature request classification."""
    return Event(
        message=(
            "**Feature Request Received**\n\n"
            "Thank you for the suggestion! It has been added to our "
            "product backlog for review in the next sprint planning.\n\n"
            "---\n*Processed by Graph Workflow Pipeline*"
        )
    )


def handle_question():
    """Process a question classification."""
    return Event(
        message=(
            "**Question Received**\n\n"
            "Your question has been routed to our knowledge base. "
            "A support agent will respond shortly.\n\n"
            "---\n*Processed by Graph Workflow Pipeline*"
        )
    )


def handle_feedback():
    """Process a feedback classification."""
    return Event(
        message=(
            "**Feedback Appreciated**\n\n"
            "Thank you for sharing your thoughts! Your feedback "
            "helps us improve our product.\n\n"
            "---\n*Processed by Graph Workflow Pipeline*"
        )
    )


# ---------- Workflow ----------

root_agent = Workflow(
    name="root_agent",
    edges=[
        ("START", classifier_agent, route_by_category),
        (
            route_by_category,
            {
                "BUG_REPORT": handle_bug_report,
                "FEATURE_REQUEST": handle_feature_request,
                "QUESTION": handle_question,
                "FEEDBACK": handle_feedback,
            },
        ),
    ],
)
