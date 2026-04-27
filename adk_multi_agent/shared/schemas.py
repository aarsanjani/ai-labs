"""Shared Pydantic schemas used across multi-agent workflows."""

from pydantic import BaseModel


class ContentBrief(BaseModel):
    """Input brief for content creation."""
    topic: str
    audience: str
    tone: str


class ClassificationResult(BaseModel):
    """Result of content classification."""
    category: str
    confidence: str
    reasoning: str


class ResearchFindings(BaseModel):
    """Research findings on a topic."""
    topic: str
    key_points: list[str]
    sources: list[str]
    summary: str


class DraftContent(BaseModel):
    """Draft content produced by a writer agent."""
    title: str
    body: str
    word_count: int


class ReviewFeedback(BaseModel):
    """Review feedback from an editor agent."""
    quality_score: int
    strengths: list[str]
    improvements: list[str]
    approved: bool


class PublishedContent(BaseModel):
    """Final published content."""
    title: str
    body: str
    category: str
    metadata: dict[str, str]
