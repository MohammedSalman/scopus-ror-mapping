"""Similarity scoring functions."""

from rapidfuzz import fuzz


def compute_similarity(source_name: str, candidate_name: str) -> float:
    """Compute normalized similarity score between two affiliation names."""
    if not source_name or not candidate_name:
        return 0.0

    score = fuzz.token_sort_ratio(source_name, candidate_name)
    return round(score / 100.0, 4)


def accept_match(score: float, threshold: float = 0.85) -> bool:
    """Return True when a similarity score meets the selected threshold."""
    return score >= threshold
