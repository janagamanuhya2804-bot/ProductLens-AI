"""
SearchService coordinates web search and scraping queries across Tavily and Context.dev.
Supports fallback logic and assigns incremental source IDs for grounding citations.
"""

import os
from typing import List, Dict, Any
import requests
from src.models.schemas import SearchResult
from src.retrieval.tavily import TavilyClient
from src.retrieval.news import NewsClient
from src.retrieval.scraper import WebScraper


class SearchService:
    """Retrieval service orchestrator."""

    def __init__(self) -> None:
        self.context_api_key = os.getenv("CONTEXT_API_KEY")
        self.tavily = TavilyClient()
        self.scraper = WebScraper()
        self.news = NewsClient()

    def execute_retrieval(self, query: str) -> List[SearchResult]:
        """
        Coordinates searches across APIs. Uses Context.dev first (since it gathers
        clean markdown and searches in a single request), falling back to Tavily and scrapers.
        
        Args:
            query: Natural language search terms.
            
        Returns:
            List[SearchResult]: Parsed, Grounded SearchResult documents.
        """
        raw_results: List[Dict[str, Any]] = []
        source_origin = "context_dev"

        # 1. Try Context.dev web search API if key is present
        if self.context_api_key:
            url = "https://api.context.dev/v1/web/search"
            headers = {
                "Authorization": f"Bearer {self.context_api_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "query": query,
                "numResults": 10,
                "markdownOptions": {
                    "enabled": True,
                    "useMainContentOnly": True
                }
            }
            try:
                response = requests.post(url, headers=headers, json=payload, timeout=25)
                if response.status_code == 200:
                    data = response.json()
                    for hit in data.get("results", []):
                        raw_results.append({
                            "title": hit.get("title", "Untitled Source"),
                            "url": hit.get("url", ""),
                            "content": hit.get("markdown", {}).get("markdown") or hit.get("description", ""),
                            "relevance": hit.get("score", 1.0)
                        })
            except Exception:
                # Fallback to Tavily if Context.dev call fails
                pass

        # 2. Try Tavily Search API if Context.dev returned nothing
        if not raw_results:
            source_origin = "tavily"
            try:
                tav_hits = self.tavily.search(query)
                for hit in tav_hits:
                    raw_results.append({
                        "title": hit.get("title", "Untitled Source"),
                        "url": hit.get("url", ""),
                        "content": hit.get("content", ""),
                        "relevance": hit.get("score", 0.90)
                    })
            except Exception:
                # Both Context.dev and Tavily failed or are unconfigured
                pass

        # 3. Compile raw hits into verified SearchResult model items (assigning ID numbers)
        results: List[SearchResult] = []
        for idx, item in enumerate(raw_results):
            content_str = item.get("content", "").strip()
            if not content_str:
                continue
                
            results.append(
                SearchResult(
                    id=idx + 1,
                    title=item.get("title", "Reference Source"),
                    url=item.get("url", ""),
                    content=content_str,
                    source_type=source_origin,
                    relevance_score=float(item.get("relevance", 0.90))
                )
            )

        # 4. If no results found and no API configured, raise exception to trigger fallback dashboard display
        if not results:
            raise RuntimeError(
                "Retrieval failed. No search results returned from Tavily or Context.dev APIs. "
                "Ensure CONTEXT_API_KEY or TAVILY_API_KEY are configured in your env file."
            )

        return results
