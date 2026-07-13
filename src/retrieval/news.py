"""
Retrieval client to fetch recent tech/business news feeds using search endpoints.
"""

from typing import List, Dict, Any, Optional
import os
import requests
from dotenv import load_dotenv

load_dotenv()


class NewsClient:
    """Wrapper client for news aggregation using search endpoints."""

    def __init__(self, context_api_key: Optional[str] = None) -> None:
        self.api_key = context_api_key or os.getenv("CONTEXT_API_KEY")

    def fetch_recent_news(self, query: str) -> List[Dict[str, Any]]:
        """
        Queries news aggregation via Context.dev or fallback query strategies.
        
        Args:
            query: The research query target.
            
        Returns:
            List[Dict[str, Any]]: Found articles list.
        """
        # If Context.dev API key is available, execute a search on recent news
        if self.api_key:
            url = "https://api.context.dev/v1/web/search"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "query": f"{query} news",
                "numResults": 10,
                "freshness": "last_month"
            }
            try:
                response = requests.post(url, headers=headers, json=payload, timeout=15)
                if response.status_code == 200:
                    data = response.json()
                    results = []
                    for idx, hit in enumerate(data.get("results", [])):
                        results.append({
                            "title": hit.get("title", "News Article"),
                            "url": hit.get("url", ""),
                            "snippet": hit.get("description", ""),
                            "source": "Context.dev News",
                            "date": "Recent"
                        })
                    return results
            except Exception:
                pass
                
        # Simple static backup if API fails or no key
        return []
