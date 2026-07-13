"""
FrameworkAgent automatically selects and runs specific business/PM frameworks.
"""

from typing import List, Dict, Any
from src.models.schemas import SearchResult, FrameworkModel
from src.frameworks.swot import SWOTAnalysis
from src.frameworks.jtbd import JTBDAnalysis
from src.frameworks.porter import PorterAnalysis
from src.frameworks.blue_ocean import BlueOceanAnalysis
from src.frameworks.network_effects import NetworkEffectsAnalysis
from src.frameworks.hook_model import HookModelAnalysis
from src.frameworks.aarrr import AARRRAnalysis


class FrameworkAgent:
    """Agent class coordinating the execution of PM frameworks."""

    def __init__(self) -> None:
        self.frameworks = {
            "SWOT": SWOTAnalysis(),
            "Jobs To Be Done": JTBDAnalysis(),
            "Porter's Five Forces": PorterAnalysis(),
            "Blue Ocean Strategy": BlueOceanAnalysis(),
            "Network Effects": NetworkEffectsAnalysis(),
            "Hook Model": HookModelAnalysis(),
            "AARRR": AARRRAnalysis()
        }

    def analyze(self, query: str, context: List[SearchResult], intent: str) -> List[FrameworkModel]:
        """
        Selects relevant frameworks dynamically based on query intent and runs them.
        
        Args:
            query: User's search query.
            context: List of parsed SearchResult documents.
            intent: The detected research intent.
            
        Returns:
            List[FrameworkModel]: List of completed framework analyses.
        """
        # Determine relevant frameworks
        selected_keys = []

        if "fail" in intent.lower() or "fail" in query.lower():
            selected_keys = ["SWOT", "Jobs To Be Done"]
        elif "growth" in intent.lower() or "growth" in query.lower() or "scale" in query.lower():
            selected_keys = ["AARRR", "Hook Model", "Network Effects"]
        elif "compare" in intent.lower() or "versus" in query.lower() or " vs " in query.lower():
            selected_keys = ["Blue Ocean Strategy", "Porter's Five Forces"]
        elif "business model" in intent.lower() or "monetize" in query.lower():
            selected_keys = ["Blue Ocean Strategy", "SWOT"]
        else:
            # Default selection
            selected_keys = ["SWOT", "Jobs To Be Done", "Hook Model"]

        outputs: List[FrameworkModel] = []
        context_dicts = [
            {"title": s.title, "url": s.url, "content": s.content}
            for s in context
        ]

        for key in selected_keys:
            processor = self.frameworks.get(key)
            if processor:
                framework_data = processor.run(context_dicts)
                # Ensure query placeholder replacement in static text
                def replace_placeholders(d: Any) -> Any:
                    if isinstance(d, dict):
                        return {k: replace_placeholders(v) for k, v in d.items()}
                    elif isinstance(d, list):
                        return [replace_placeholders(x) for x in d]
                    elif isinstance(d, str):
                        return d.replace("{query}", query)
                    return d
                
                cleaned_data = replace_placeholders(framework_data.model_dump())

                outputs.append(
                    FrameworkModel(
                        framework_name=key,
                        data=cleaned_data
                    )
                )

        return outputs
