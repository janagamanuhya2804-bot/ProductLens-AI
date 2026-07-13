"""
Nir Eyal's Hook Model (Trigger, Action, Variable Reward, Investment).
"""

from typing import Dict, Any, List
from pydantic import BaseModel, Field


class HookModelData(BaseModel):
    """Data representation of the Hook Model."""
    trigger_internal: str = Field(..., description="Internal emotional driver (e.g. fear of missing out, seeking validation).")
    trigger_external: str = Field(..., description="External cue (e.g. notifications, creator post links, search bar prompt).")
    action: str = Field(..., description="Simplest behavior done in anticipation of reward (e.g. entering a search query).")
    variable_reward: str = Field(..., description="The reward that leaves the user wanting more (e.g. discovery of unexpected business insights).")
    investment: str = Field(..., description="Work done to load the next trigger (e.g. custom prompts, saving favorite analyses).")


class HookModelAnalysis:
    """Class to perform Hook Model evaluation."""

    def __init__(self) -> None:
        pass

    def run(self, context_data: List[Dict[str, Any]]) -> HookModelData:
        """
        Processes context data and maps to Hook Model.
        
        Args:
            context_data: Extracted research context.
            
        Returns:
            HookModelData: Populated Hook fields.
        """
        # Placeholder implementation
        return HookModelData(
            trigger_internal="Fear of running out of engaging tech topics to post; wanting to look smart to colleagues.",
            trigger_external="Seeing a viral product launch on Product Hunt or Twitter; reading a newsletter prompt.",
            action="Entering the name or natural language query into ProductLens AI and hitting 'Analyze'.",
            variable_reward="Novel contrarian opinions, ready-made Twitter hooks, and custom framework visualizations.",
            investment="Exporting markdown reports, tweaking prompt constraints, and referencing historical analysis files."
        )
