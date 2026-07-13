"""
ReportGenerator coordinates the full analysis lifecycle to construct a cohesive ProductLensReport.
"""

from src.models.schemas import ProductLensReport


class ReportGenerator:
    """Service to coordinate the generation of product research documents."""

    def __init__(self) -> None:
        pass

    def generate(self, query: str) -> ProductLensReport:
        """
        Coordinates the compilation of an intelligence research report.
        
        Args:
            query: User's natural language research query.
            
        Returns:
            ProductLensReport: Final structured analysis report.
        """
        # Defer import locally to prevent circular module initialization loops
        from src.orchestrator.research_orchestrator import ResearchOrchestrator
        orchestrator = ResearchOrchestrator()
        return orchestrator.run_pipeline(query)
