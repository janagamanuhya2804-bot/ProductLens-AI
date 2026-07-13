"""
Scraper utility to retrieve raw HTML and parse text content using BeautifulSoup.
Serves as a local crawler fallback when API scrapers are bypassed.
"""

import requests
from bs4 import BeautifulSoup
from typing import Optional


class WebScraper:
    """HTML parser and downloader client."""

    def __init__(self, timeout_seconds: int = 15) -> None:
        self.timeout = timeout_seconds
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            )
        }

    def scrape(self, url: str) -> Optional[str]:
        """
        Downloads a webpage and extracts clean body text.
        
        Args:
            url: Page destination URL.
            
        Returns:
            Optional[str]: Parsed text content, or None if download fails.
        """
        if not url.startswith("http"):
            return None

        try:
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, "html.parser")
                
                # Strip style, scripts, headers, nav, footer, sidebar
                for element in soup(["script", "style", "nav", "header", "footer", "sidebar", "aside"]):
                    element.decompose()
                
                # Get clean content text
                text = soup.get_text(separator=" ")
                # Strip excess whitespaces
                cleaned = " ".join(text.split())
                return cleaned
            return None
        except Exception as e:
            # Degrade gracefully
            return None
