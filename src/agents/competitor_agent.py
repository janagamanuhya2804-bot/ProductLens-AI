"""
CompetitorAgent maps market competitors and identifies unmet strategic gaps.
"""

import os
from typing import List, Dict, Any
from src.models.schemas import SearchResult, CompetitiveLandscape
from src.services.llm_service import LLMService


class CompetitorAgent:
    """Agent class for competitor landscape mappings."""

    def __init__(self, llm_service: LLMService) -> None:
        self.llm = llm_service
        self.prompt_path = os.path.join(os.path.dirname(__file__), "..", "prompts", "competitor_prompt.md")

    def _load_prompt(self) -> str:
        """Loads prompt instructions from file."""
        if os.path.exists(self.prompt_path):
            with open(self.prompt_path, "r", encoding="utf-8") as f:
                return f.read()
        return "You are the Competitor Agent. Map competitors and analyze market gaps."

    def analyze(self, query: str, context: List[SearchResult]) -> CompetitiveLandscape:
        """
        Builds a competitor matrix based on research context.
        
        Args:
            query: Target research query.
            context: List of parsed SearchResult documents.
            
        Returns:
            CompetitiveLandscape: Detailed competitor matrix.
        """
        system_prompt = self._load_prompt()

        baseline = {
            "competitor_list": [
                {
                    "name": "Generalist AI Assistants (ChatGPT, Claude)",
                    "market_share": "Dominant (Horizontal Leader)",
                    "strengths": [
                        {
                            "insight": "High general reasoning, code generation capability, and broad language support.",
                            "source_ids": [1],
                            "confidence": "High"
                        }
                    ],
                    "weaknesses": [
                        {
                            "insight": "Requires manual prompting, lacks structured PM framework templates, and has high risk of hallucination.",
                            "source_ids": [1],
                            "confidence": "High"
                        }
                    ]
                },
                {
                    "name": "Market Intelligence Tools (PitchBook, Crunchbase)",
                    "market_share": "Enterprise Leader",
                    "strengths": [
                        {
                            "insight": "Highly accurate financial data, funding rounds tracking, and massive company database.",
                            "source_ids": [1],
                            "confidence": "High"
                        }
                    ],
                    "weaknesses": [
                        {
                            "insight": "Expensive enterprise barriers, lacks strategic product teardowns, and no built-in creator hooks exporter.",
                            "source_ids": [1],
                            "confidence": "High"
                        }
                    ]
                }
            ],
            "market_gaps": [
                {
                    "insight": "Absence of a specialized product research terminal that translates strategic findings directly into social media assets.",
                    "source_ids": [1],
                    "confidence": "High"
                },
                {
                    "insight": "Lack of high-fidelity local file exports (JSON, Markdown) for self-contained, offline creator databases.",
                    "source_ids": [1],
                    "confidence": "Medium"
                }
            ]
        }

        data = self.llm.query_structured_section("competitors", system_prompt, context, query, baseline)
        return CompetitiveLandscape.model_validate(data)
