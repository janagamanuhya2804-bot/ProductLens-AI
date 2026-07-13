"""
Jobs To Be Done (JTBD) Framework.
"""

from typing import Dict, Any, List
from pydantic import BaseModel, Field


class JTBDData(BaseModel):
    """Data representation of a JTBD breakdown."""
    functional_jobs: List[str] = Field(default_factory=list, description="Core functional tasks user is trying to get done.")
    emotional_jobs: List[str] = Field(default_factory=list, description="How the user wants to feel or avoid feeling.")
    social_jobs: List[str] = Field(default_factory=list, description="How the user wants to be perceived by others.")
    pains: List[str] = Field(default_factory=list, description="Frictions, barriers, or negative outcomes.")
    gains: List[str] = Field(default_factory=list, description="Positive outcomes, values, or unexpected benefits.")


class JTBDAnalysis:
    """Class to perform Jobs To Be Done (JTBD) evaluation."""

    def __init__(self) -> None:
        pass

    def run(self, context_data: List[Dict[str, Any]]) -> JTBDData:
        """
        Processes context data and maps out JTBD metrics.
        
        Args:
            context_data: Extracted research context.
            
        Returns:
            JTBDData: Populated JTBD fields.
        """
        # Placeholder implementation
        return JTBDData(
            functional_jobs=[
                "Research a startup strategy within 5 minutes for a newsletter outline.",
                "Verify competitive positioning of a new SaaS product."
            ],
            emotional_jobs=[
                "Feel confident that the shared data is verified and accurate.",
                "Reduce anxiety of missing key tech updates or competitors."
            ],
            social_jobs=[
                "Establish authority as a technology thought leader on LinkedIn.",
                "Be perceived as the go-to product manager for trend insights."
            ],
            pains=[
                "Hours wasted digging through scattered blog posts and press releases.",
                "Struggling to extract actual strategic frameworks from marketing copy."
            ],
            gains=[
                "Instantly publishable structured research outputs.",
                "Clear insights about why a competitor is winning or losing."
            ]
        )
