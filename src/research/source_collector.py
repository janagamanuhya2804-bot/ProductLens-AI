"""
Source Collector pools and maps gathered research documents.
"""

from typing import List
from src.models.schemas import SearchResult


class SourceCollector:
    """Aggregates retrieved documents and guarantees consecutive grounding indices."""

    def __init__(self) -> None:
        pass

    def collect(self, raw_results: List[SearchResult]) -> List[SearchResult]:
        """
        Groups raw sources and assigns incremental source IDs for clean citing.
        
        Args:
            raw_results: Scraped search result models.
            
        Returns:
            List[SearchResult]: Aggregated and numbered references.
        """
        collected: List[SearchResult] = []
        for index, res in enumerate(raw_results):
            collected.append(
                SearchResult(
                    id=index + 1,
                    title=res.title,
                    url=res.url,
                    content=res.content,
                    source_type=res.source_type,
                    relevance_score=res.relevance_score
                )
            )
        return collected
