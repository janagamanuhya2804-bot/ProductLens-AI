"""
ResearchOrchestrator coordinates the query intent classification, source curation pipeline,
independent agent execution loops, and structured serialization storage.
"""

import os
import time
from datetime import datetime
from typing import List, Dict, Any, Optional

from src.models.schemas import (
    ProductLensReport,
    ResearchIntent,
    ResearchMetadata,
    SearchResult,
    ExecutiveSummary,
    StrategicAnalysis,
    CompetitiveLandscape,
    ProductThinking,
    CreatorAssets,
    GroundedInsight,
    ConfidenceRating
)

from src.services.search_service import SearchService
from src.services.llm_service import LLMService
from src.research.source_collector import SourceCollector
from src.research.source_cleaner import SourceCleaner
from src.research.source_ranker import SourceRanker

from src.agents.product_thinking_agent import ProductThinkingAgent
from src.agents.competitor_agent import CompetitorAgent
from src.agents.growth_agent import GrowthAgent
from src.agents.framework_agent import FrameworkAgent
from src.agents.content_agent import ContentAgent
from src.reports.storage import ReportStorage


class ResearchOrchestrator:
    """The central controller coordinates all multi-agent analysis runs."""

    def __init__(self, update_progress_cb=None) -> None:
        """
        Initializes the orchestrator.
        
        Args:
            update_progress_cb: Optional callback function to communicate real-time progress.
        """
        self.update_progress = update_progress_cb or (lambda step, status: None)
        
        # Core Services
        self.search_service = SearchService()
        self.llm = LLMService()
        
        # Curation Pipeline
        self.collector = SourceCollector()
        self.cleaner = SourceCleaner()
        self.ranker = SourceRanker()
        
        # Agents
        self.pm_agent = ProductThinkingAgent(self.llm)
        self.competitor_agent = CompetitorAgent(self.llm)
        self.growth_agent = GrowthAgent(self.llm)
        self.framework_agent = FrameworkAgent()
        self.content_agent = ContentAgent(self.llm)
        
        # Report Persistence
        self.storage = ReportStorage()

    def detect_intent(self, query: str) -> ResearchIntent:
        """
        Classifies intent based on query keywords and patterns.
        
        Args:
            query: User's search input.
            
        Returns:
            ResearchIntent: Mapped intent.
        """
        q = query.lower()
        if any(w in q for w in ["versus", " vs ", "compare", "difference"]):
            return ResearchIntent.COMPARISON
        elif any(w in q for w in ["fail", "why did", "crash", "died", "shut down"]):
            return ResearchIntent.FAILURE_ANALYSIS
        elif any(w in q for w in ["growth", "viral", "retain", "scale", "acquisition"]):
            return ResearchIntent.GROWTH_STRATEGY
        elif any(w in q for w in ["competitor", "market landscape", "market share", "rival"]):
            return ResearchIntent.COMPETITIVE_LANDSCAPE
        elif any(w in q for w in ["news", "latest", "recent update", "update"]):
            return ResearchIntent.RECENT_NEWS
        elif any(w in q for w in ["feature", "design", "ui", "ux", "redesign"]):
            return ResearchIntent.FEATURE_ANALYSIS
        elif any(w in q for w in ["business model", "monetize", "revenue model", "pricing"]):
            return ResearchIntent.BUSINESS_MODEL
        elif any(w in q for w in ["startup", "company", "firm"]):
            return ResearchIntent.COMPANY_ANALYSIS
        else:
            return ResearchIntent.PRODUCT_ANALYSIS

    def run_pipeline(self, query: str) -> ProductLensReport:
        """
        Executes the research compilation pipeline.
        
        Args:
            query: Natural language research question.
            
        Returns:
            ProductLensReport: Complete grounded teardown analysis.
        """
        start_time = time.time()
        self.update_progress("Understanding Query", "IN_PROGRESS")
        time.sleep(0.2)
        
        # 1. Intent Detection
        self.update_progress("Detecting Intent", "IN_PROGRESS")
        intent = self.detect_intent(query)
        time.sleep(0.2)

        # 2. Information Retrieval
        self.update_progress("Retrieving Sources", "IN_PROGRESS")
        try:
            raw_sources = self.search_service.execute_retrieval(query)
        except Exception as e:
            self.update_progress("Retrieving Sources", "FAILED")
            raise RuntimeError(f"Data collection failed: {str(e)}")

        # 3. Curation Pipeline (Cleaning and Ranking)
        self.update_progress("Ranking Sources", "IN_PROGRESS")
        collected = self.collector.collect(raw_sources)
        cleaned = self.cleaner.clean(collected)
        ranked_sources = self.ranker.rank(query, cleaned)
        time.sleep(0.2)

        # 4. Independent Agent Analysis Loop
        self.update_progress("Running Product Analysis", "IN_PROGRESS")
        
        # Query summaries using LLM (each query runs independently)
        summary_baseline = {
            "summary": {
                "insight": "High-level overview: {query} addresses key productivity gaps in the market through modern modular designs.",
                "source_ids": [1],
                "confidence": "Medium"
            },
            "key_lessons": [
                {
                    "insight": "Differentiating via structured data schemas yields higher user retention than generic templates.",
                    "source_ids": [1],
                    "confidence": "High"
                }
            ]
        }
        summary_prompt = "You are the Summary Agent. Extract an executive overview and key lessons from search context."
        summary_data = self.llm.query_structured_section("summary", summary_prompt, ranked_sources, query, summary_baseline)
        summary_model = ExecutiveSummary.model_validate(summary_data)

        # Strategic Analysis sections
        strat_baseline = {
            "problem_statement": {
                "insight": "Users face significant friction extracting structured strategical layouts from scattered technology blogs.",
                "source_ids": [1],
                "confidence": "High"
            },
            "target_users": [
                {
                    "insight": "Technology product managers seeking market analysis frameworks.",
                    "source_ids": [1],
                    "confidence": "High"
                }
            ],
            "jobs_to_be_done": [
                {
                    "insight": "Repurpose product research findings into creator assets rapidly.",
                    "source_ids": [1],
                    "confidence": "High"
                }
            ],
            "product_positioning": {
                "insight": "{query} positions itself as a fast, database-free strategist copilot for tech creators.",
                "source_ids": [1],
                "confidence": "Medium"
            },
            "business_model": {
                "insight": "Freemium SaaS subscription with local caching.",
                "source_ids": [1],
                "confidence": "Medium"
            },
            "revenue_streams": [
                {
                    "insight": "Subscription tiers for custom prompt adjustments.",
                    "source_ids": [1],
                    "confidence": "Medium"
                }
            ],
            "growth_strategy": {
                "insight": "Organic PLG loops utilizing shared teardown structures on X and LinkedIn.",
                "source_ids": [1],
                "confidence": "Medium"
            }
        }
        strat_prompt = "You are the Strategic Analyst. Teardown problem statements, positioning, business model, and growth strategy."
        strat_data = self.llm.query_structured_section("strategic_analysis", strat_prompt, ranked_sources, query, strat_baseline)
        
        # Override growth strategy insight from specific GrowthAgent analysis if needed
        growth_strategy_insight = self.growth_agent.analyze_strategy(query, ranked_sources)
        strat_data["growth_strategy"] = growth_strategy_insight.model_dump()
        strategic_model = StrategicAnalysis.model_validate(strat_data)

        # Competitive Landscape analysis
        competitive_model = self.competitor_agent.analyze(query, ranked_sources)
        
        # Product Thinking Analysis
        product_thinking_model = self.pm_agent.analyze(query, ranked_sources)

        # 5. Framework Execution
        self.update_progress("Running Framework Analysis", "IN_PROGRESS")
        frameworks_model = self.framework_agent.analyze(query, ranked_sources, intent.value)

        # 6. Creator Assets Generation
        self.update_progress("Creating Creator Assets", "IN_PROGRESS")
        creator_assets_model = self.content_agent.generate_creator_assets(query, ranked_sources)

        # Identify missing information
        missing_prompt = (
            "You are the Data Integrity Auditor. Look at the sources and list exactly what claims, "
            "metrics, or details could NOT be verified (e.g. revenue figures, active user counts, exact profit margins)."
        )
        missing_baseline = {
            "missing": [
                "Exact active subscriber counts and retention rates are not publicly verified.",
                "Specific server/LLM compute hosting costs could not be confirmed."
            ]
        }
        missing_data = self.llm.query_structured_section("missing_info", missing_prompt, ranked_sources, query, missing_baseline)
        missing_list = missing_data.get("missing") or missing_baseline["missing"]

        # Compile Metadata
        self.update_progress("Building Report", "IN_PROGRESS")
        analysis_time = round(time.time() - start_time, 2)
        metadata = ResearchMetadata(
            query=query,
            intent=intent,
            generated_at=datetime.utcnow().isoformat() + "Z",
            num_sources=len(ranked_sources),
            analysis_time_seconds=analysis_time
        )

        # Stitch final unified ProductLensReport
        report = ProductLensReport(
            metadata=metadata,
            summary=summary_model,
            strategic_analysis=strategic_model,
            competitors=competitive_model,
            framework_analysis=frameworks_model,
            product_thinking=product_thinking_model,
            creator_assets=creator_assets_model,
            sources=ranked_sources,
            missing_information=missing_list
        )

        # Save markdown and JSON
        self.storage.save_report(report)
        
        # Set all to complete
        self.update_progress("COMPLETED", "SUCCESS")

        return report
