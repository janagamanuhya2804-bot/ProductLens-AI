"""
Source Cleaner filters text, strips boilerplate layout artifacts, 
and resolves redundant paragraphs to construct rich context inputs.
"""

import re
from typing import List
from src.models.schemas import SearchResult


class SourceCleaner:
    """Cleaning engine for crawled webpage body text."""

    def __init__(self) -> None:
        pass

    def clean(self, sources: List[SearchResult]) -> List[SearchResult]:
        """
        Deduplicates paragraphs and removes boilerplate markup.
        
        Args:
            sources: Aggregated SearchResult resources.
            
        Returns:
            List[SearchResult]: Format-cleaned sources.
        """
        cleaned_sources: List[SearchResult] = []

        for source in sources:
            text = source.content
            
            # Remove HTML tags (fallback sanity check)
            text = re.sub(r'<[^>]+>', ' ', text)
            
            # Split into lines and deduplicate identical blocks
            lines = text.split("\n")
            seen_lines = set()
            unique_lines = []
            
            for line in lines:
                cleaned_line = line.strip()
                if not cleaned_line:
                    continue
                # Normalize spaces
                cleaned_line = " ".join(cleaned_line.split())
                
                # Exclude duplicate sentences/phrases
                if len(cleaned_line) > 10:
                    if cleaned_line.lower() in seen_lines:
                        continue
                    seen_lines.add(cleaned_line.lower())
                unique_lines.append(cleaned_line)

            # Join lines back with single spacing
            cleaned_content = "\n".join(unique_lines)
            
            # Remove any navigation fragments or header templates (e.g. "Home Product Pricing Login Sign Up")
            cleaned_content = re.sub(
                r'(home|about|pricing|login|sign up|sign-up|contact us|careers)\s*\|\s*(home|about|pricing|login|sign up)', 
                '', 
                cleaned_content, 
                flags=re.IGNORECASE
            )

            cleaned_sources.append(
                SearchResult(
                    id=source.id,
                    title=source.title,
                    url=source.url,
                    content=cleaned_content,
                    source_type=source.source_type,
                    relevance_score=source.relevance_score
                )
            )

        return cleaned_sources
