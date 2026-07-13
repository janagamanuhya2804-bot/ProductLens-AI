"""
Source Ranker calculates relevance metrics for sources against user queries.
"""

from typing import List
from src.models.schemas import SearchResult


class SourceRanker:
    """Relevance ranking engine based on term alignment and position."""

    def __init__(self) -> None:
        pass

    def rank(self, query: str, sources: List[SearchResult]) -> List[SearchResult]:
        """
        Ranks sources and sorts them descending by confidence score.
        
        Args:
            query: The user research query.
            sources: List of clean SearchResult documents.
            
        Returns:
            List[SearchResult]: Sorted list of reference documents.
        """
        query_terms = set(query.lower().split())
        if not query_terms:
            return sources

        for src in sources:
            score = 0.1  # base score
            title_lower = src.title.lower()
            content_lower = src.content.lower()

            # Count occurrences of query terms
            matches = 0
            for term in query_terms:
                # Big boost if query term in title
                if term in title_lower:
                    score += 0.3
                    matches += 1
                # Normal boost if in body content
                if term in content_lower:
                    score += 0.1
                    matches += 1

            # Normalize based on query length
            score = min(score + (matches / (len(query_terms) * 2)), 1.0)
            src.relevance_score = round(score, 3)

        # Sort descending by relevance score
        sorted_sources = sorted(sources, key=lambda x: x.relevance_score, reverse=True)
        
        # Re-assign sequential IDs starting from 1 to keep index matches clean
        for idx, src in enumerate(sorted_sources):
            src.id = idx + 1

        return sorted_sources
