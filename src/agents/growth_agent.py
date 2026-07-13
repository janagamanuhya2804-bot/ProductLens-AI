"""
GrowthAgent evaluates PLG engines, acquisition loops, and marketing metrics.
"""

import os
from typing import List, Dict, Any
from src.models.schemas import SearchResult, GroundedInsight, ConfidenceRating
from src.services.llm_service import LLMService


class GrowthAgent:
    """Agent class focused on growth teardowns and acquisition loop models."""

    def __init__(self, llm_service: LLMService) -> None:
        self.llm = llm_service
        self.prompt_path = os.path.join(os.path.dirname(__file__), "..", "prompts", "growth_prompt.md")

    def _load_prompt(self) -> str:
        """Loads prompt instructions from file."""
        if os.path.exists(self.prompt_path):
            with open(self.prompt_path, "r", encoding="utf-8") as f:
                return f.read()
        return "You are the Growth Agent. Analyze growth loops, viral mechanics, and acquisition models."

    def analyze_strategy(self, query: str, context: List[SearchResult]) -> GroundedInsight:
        """
        Analyzes the growth strategy section based on search resources.
        
        Args:
            query: Target research query.
            context: List of parsed SearchResult documents.
            
        Returns:
            GroundedInsight: Grounded insight representing growth mechanics.
        """
        system_prompt = self._load_prompt()

        baseline = {
            "insight": (
                "{query} leverages product-led growth (PLG) where the core loop involves creators "
                "sharing high-quality strategic teardown assets. These assets act as billboard ads that attract other "
                "creators, initiating a self-sustaining organic referral engine."
            ),
            "source_ids": [1],
            "confidence": "Medium"
        }

        data = self.llm.query_structured_section("growth_strategy", system_prompt, context, query, baseline)
        return GroundedInsight.model_validate(data)
