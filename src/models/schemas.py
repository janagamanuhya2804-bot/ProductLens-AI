"""
Structured Pydantic models for ProductLens AI reports.
Enforces type constraints, source grounding, confidence ratings, and creator assets.
"""

from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class ResearchIntent(str, Enum):
    """Supported intent categories for natural language research queries."""
    COMPANY_ANALYSIS = "Company Analysis"
    PRODUCT_ANALYSIS = "Product Analysis"
    COMPARISON = "Competitor Comparison"
    FAILURE_ANALYSIS = "Failure Analysis"
    GROWTH_STRATEGY = "Growth Strategy"
    BUSINESS_MODEL = "Business Model"
    FEATURE_ANALYSIS = "Feature Analysis"
    RECENT_NEWS = "Recent Product News"


class ConfidenceRating(str, Enum):
    """Confidence levels based on source richness and alignment."""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class SearchResult(BaseModel):
    """Grounded reference source containing parsed metadata and identifier."""
    id: int = Field(..., description="Unique source identifier index (e.g. 1, 2, 3).")
    title: str = Field(..., description="Title of the source webpage.")
    url: str = Field(..., description="Canonical source URL.")
    content: str = Field(..., description="Cleaned, boilerplate-free textual context.")
    source_type: str = Field("web", description="Origin of retrieval (e.g., tavily, context_dev, scraper).")
    relevance_score: float = Field(1.0, description="Computed match ranking score.")


class GroundedInsight(BaseModel):
    """An analytical insight linked back to its source materials for verification."""
    insight: str = Field(..., description="The factual observation or analysis.")
    source_ids: List[int] = Field(default_factory=list, description="IDs of sources supporting this insight.")
    confidence: ConfidenceRating = Field(ConfidenceRating.MEDIUM, description="Confidence in this assertion.")


class ExecutiveSummary(BaseModel):
    """Grounded summary of the target query."""
    summary: GroundedInsight = Field(..., description="High-level summary.")
    key_lessons: List[GroundedInsight] = Field(default_factory=list, description="Core learnings for builders.")


class StrategicAnalysis(BaseModel):
    """Factual teardown of core problem, positioning, and monetization."""
    problem_statement: GroundedInsight = Field(..., description="Target pain point solved.")
    target_users: List[GroundedInsight] = Field(default_factory=list, description="Primary customer demographics.")
    jobs_to_be_done: List[GroundedInsight] = Field(default_factory=list, description="Underlying functional/emotional tasks.")
    product_positioning: GroundedInsight = Field(..., description="Value proposition and market stance.")
    business_model: GroundedInsight = Field(..., description="How value is created and captured.")
    revenue_streams: List[GroundedInsight] = Field(default_factory=list, description="Specific pricing and monetization avenues.")
    growth_strategy: GroundedInsight = Field(..., description="Acquisition loops and scaling engines.")


class CompetitorCard(BaseModel):
    """Competitor profile details."""
    name: str = Field(..., description="Name of rival product.")
    market_share: str = Field(..., description="Estimated positioning (e.g. Challenger, incumbent).")
    strengths: List[GroundedInsight] = Field(default_factory=list, description="Key competitive strengths.")
    weaknesses: List[GroundedInsight] = Field(default_factory=list, description="Key vulnerabilities.")


class CompetitiveLandscape(BaseModel):
    """Competitive mapping and strategic market holes."""
    competitor_list: List[CompetitorCard] = Field(default_factory=list, description="List of direct/indirect competitors.")
    market_gaps: List[GroundedInsight] = Field(default_factory=list, description="Unmet buyer needs in the industry.")


class ProductThinking(BaseModel):
    """PM strategic thinking teardown."""
    why_now: GroundedInsight = Field(..., description="Timing factors and tailwinds.")
    success_factors: List[GroundedInsight] = Field(default_factory=list, description="Core success drivers.")
    failure_factors: List[GroundedInsight] = Field(default_factory=list, description="Factors of failure (if applicable).")
    risks: List[GroundedInsight] = Field(default_factory=list, description="Critical operational/strategic risks.")
    future_opportunities: List[GroundedInsight] = Field(default_factory=list, description="Key potential expansion paths.")
    pm_recommendations: List[GroundedInsight] = Field(default_factory=list, description="Actionable product recommendations.")


class FrameworkModel(BaseModel):
    """Representation of an applied PM framework."""
    framework_name: str = Field(..., description="SWOT, Porter, JTBD, Hook, Blue Ocean, AARRR, etc.")
    data: Dict[str, Any] = Field(..., description="JSON representation of framework outputs.")


class InstagramReelAsset(BaseModel):
    """Creator asset blueprint for video reels."""
    hook: str = Field(..., description="Spicy opening hook script.")
    script: str = Field(..., description="Visual scene-by-scene script sequence.")
    cta: str = Field(..., description="Call to action for engagement.")


class CreatorAssets(BaseModel):
    """Ready-made visual and copy assets for creator distribution."""
    instagram_reel: InstagramReelAsset = Field(..., description="Video script blueprint.")
    linkedin_post: str = Field(..., description="Full LinkedIn post copy with spacing and hook.")
    twitter_thread: List[str] = Field(..., description="Complete tweet thread list.")
    carousel: List[str] = Field(..., description="Slide-by-slide slide topics.")
    newsletter_summary: str = Field(..., description="Bullet summary for email distributions.")
    content_hooks: List[str] = Field(..., description="10 high-CTR attention-grabbing copy headlines.")
    discussion_questions: List[str] = Field(..., description="10 engaging prompts for community discussions.")
    contrarian_angles: List[str] = Field(..., description="10 spicy or counter-intuitive viewpoints.")
    future_research_ideas: List[str] = Field(..., description="Topics or questions to explore next.")


class ResearchMetadata(BaseModel):
    """Analytics and tracing metrics for the analysis execution."""
    query: str = Field(..., description="User search query.")
    intent: ResearchIntent = Field(..., description="Classified intent.")
    generated_at: str = Field(..., description="ISO timestamp of generation.")
    num_sources: int = Field(..., description="Total references used in grounding.")
    analysis_time_seconds: float = Field(..., description="Duration taken to compile analysis.")


class ProductLensReport(BaseModel):
    """Complete, self-contained strategic research report."""
    metadata: ResearchMetadata = Field(..., description="Tracing metadata details.")
    summary: ExecutiveSummary = Field(..., description="High-level brief.")
    strategic_analysis: StrategicAnalysis = Field(..., description="Market context and mechanics.")
    competitors: CompetitiveLandscape = Field(..., description="Competitive matrix.")
    framework_analysis: List[FrameworkModel] = Field(default_factory=list, description="Structured business framework results.")
    product_thinking: ProductThinking = Field(..., description="Strategic PM analysis.")
    creator_assets: CreatorAssets = Field(..., description="Visual templates and outlines.")
    sources: List[SearchResult] = Field(default_factory=list, description="Retrieval source references.")
    missing_information: List[str] = Field(default_factory=list, description="List of strategic data gaps that could not be verified.")
