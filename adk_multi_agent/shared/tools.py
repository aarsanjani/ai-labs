"""Shared tool functions used by agents across workflows."""

from datetime import datetime, timezone


def get_current_timestamp() -> str:
    """Return the current UTC timestamp."""
    return datetime.now(timezone.utc).isoformat()


def format_as_markdown(title: str, body: str) -> str:
    """Format content as a Markdown document."""
    return f"# {title}\n\n{body}\n\n---\n*Generated at {get_current_timestamp()}*"


def format_as_html(title: str, body: str) -> str:
    """Format content as an HTML document."""
    timestamp = get_current_timestamp()
    return (
        f"<!DOCTYPE html>\n<html>\n<head><title>{title}</title></head>\n"
        f"<body>\n<h1>{title}</h1>\n<div>{body}</div>\n"
        f"<footer><em>Generated at {timestamp}</em></footer>\n"
        f"</body>\n</html>"
    )


def word_count(text: str) -> int:
    """Count the number of words in a text string."""
    return len(text.split())


def calculate_readability_score(text: str) -> dict[str, float]:
    """Calculate a simple readability score based on sentence and word length."""
    sentences = [s.strip() for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    words = text.split()
    if not sentences or not words:
        return {"avg_sentence_length": 0.0, "avg_word_length": 0.0, "score": 0.0}

    avg_sentence_len = len(words) / len(sentences)
    avg_word_len = sum(len(w) for w in words) / len(words)
    score = max(0.0, min(100.0, 100.0 - (avg_sentence_len - 15) * 2 - (avg_word_len - 5) * 5))
    return {
        "avg_sentence_length": round(avg_sentence_len, 1),
        "avg_word_length": round(avg_word_len, 1),
        "score": round(score, 1),
    }
