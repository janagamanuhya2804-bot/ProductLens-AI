"""
Retrieval client for the Tavily Search API.
Coordinates search query execution via Tavily REST endpoint.
"""

import os
from typing import List, Dict, Any, Optional
import requests
from dotenv import load_dotenv

load_dotenv()


class TavilyClient:
    """REST Client for the Tavily Search API."""

    def __init__(self, api_key: Optional[str] = None) -> None:
        """
        Initializes the Tavily Search client.
        
        Args:
            api_key: Optional Tavily API Key. Reads from environment if omitted.
        """
        self.api_key = api_key or os.getenv("TAVILY_API_KEY")
        self.api_url = "https://api.tavily.com/search"

    def search(self, query: str, max_results: int = 10) -> List[Dict[str, Any]]:
        """
        Executes a web search query via Tavily REST endpoint.
        
        Args:
            query: The search terms or query string.
            max_results: Maximum number of search hits.
            
        Returns:
            List[Dict[str, Any]]: Structured Tavily search results.
        """
        if not self.api_key:
            # Silence error or raise to let orchestrator handle fallback
            raise ValueError("Tavily API Key is missing. Configure TAVILY_API_KEY in your .env file.")

        payload = {
            "api_key": self.api_key,
            "query": query,
            "max_results": max_results,
            "search_depth": "advanced",
            "include_raw_content": False
        }

        try:
            response = requests.post(self.api_url, json=payload, timeout=15)
            if response.status_code == 200:
                data = response.json()
                results = []
                for idx, hit in enumerate(data.get("results", [])):
                    results.append({
                        "title": hit.get("title", "No Title"),
                        "url": hit.get("url", ""),
                        "content": hit.get("content", ""),
                        "score": hit.get("score", 1.0 - (idx * 0.05))
                    })
                return results
            else:
                raise IOError(f"Tavily API responded with status {response.status_code}: {response.text}")
        except Exception as e:
            # bubble up error for graceful degradation in service layer
            raise RuntimeError(f"Tavily Search call failed: {str(e)}")
