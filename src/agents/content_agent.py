"""
ContentAgent synthesizes creator-ready assets (reels, LinkedIn post, Twitter thread, carousel)
based strictly on strategic insights and framework outputs.
"""

import os
from typing import List, Dict, Any
from src.models.schemas import SearchResult, CreatorAssets
from src.services.llm_service import LLMService


class ContentAgent:
    """Agent class for creator asset generation."""

    def __init__(self, llm_service: LLMService) -> None:
        self.llm = llm_service
        self.prompt_path = os.path.join(os.path.dirname(__file__), "..", "prompts", "content_prompt.md")

    def _load_prompt(self) -> str:
        """Loads prompt instructions from file."""
        if os.path.exists(self.prompt_path):
            with open(self.prompt_path, "r", encoding="utf-8") as f:
                return f.read()
        return "You are the Content Agent. Repurpose strategic research findings into social hooks."

    def generate_creator_assets(self, query: str, context: List[SearchResult]) -> CreatorAssets:
        """
        Creates copy-pasteable social assets based on research context.
        
        Args:
            query: Target research query.
            context: List of parsed SearchResult documents.
            
        Returns:
            CreatorAssets: Structured social assets in validated format.
        """
        system_prompt = self._load_prompt()

        baseline = {
            "instagram_reel": {
                "hook": "Stop building generic AI wrapper apps. Here is the strategic teardown of {query}.",
                "script": "Scene 1: Show the zero-friction landing page. Narration: Chat is a terrible UX for deep research. Scene 2: Highlight how {query} decoupled scraper APIs from LLMs to save 90% of token count.",
                "cta": "Comment 'TEARDOWN' and I'll send you the full SWOT analysis."
            },
            "linkedin_post": (
                "🚨 Why {query} is quietly winning the product war that everyone else is losing.\n\n"
                "Most startups fail because they build general chatbots. {query} succeeded because of two strategic decisions:\n\n"
                "1. Decoupling Web Retrieval: Using specialized scraper APIs like Context.dev to get clean Markdown, cutting down token noise.\n"
                "2. Zero-Friction UX: No signups, no logins, no databases. Direct value in under 10 seconds.\n\n"
                "What is your take on remaining login-free for viral loops? Let's discuss in the comments. 👇"
            ),
            "twitter_thread": [
                "1/ {query} is growing fast. But behind the scenes, there is a masterclass in Product-Led Growth (PLG) and retrieval engineering. 🧵👇",
                "2/ The functional job is simple: research products under 5 minutes. The emotional job is fear of looking uninformed on social feeds.",
                "3/ Monolith apps crash. {query} mitigated supplier power by structuring independent agent prompting loops. Smart PM thinking.",
                "4/ Lesson: Stop building chat wrappers. Decouple retrieval from reasoning. Fin. 🔚"
            ],
            "carousel": [
                "Slide 1: Strategic PM Teardown of {query}",
                "Slide 2: The Core Problem & Target Users",
                "Slide 3: SWOT Matrix Analysis (Strengths vs Weaknesses)",
                "Slide 4: Pirate Funnel Growth Metrics (AARRR loop)",
                "Slide 5: Key Takeaways for your SaaS build"
            ],
            "newsletter_summary": (
                "In this week's analysis, we tear down {query}. "
                "By optimizing search rankers and leveraging structured Pydantic reports, {query} "
                "bypasses standard chatbot friction to deliver direct, factual business insights for creators."
            ),
            "content_hooks": [
                "The secret PLG engine behind {query}'s massive growth.",
                "Why {query} is rendering general chatbots obsolete.",
                "How to build a 5-minute research pipeline without databases.",
                "The SWOT analysis they don't want you to see about {query}.",
                "This one UX decision saved {query} millions in acquisition costs.",
                "How {query} cuts LLM token bills by 90%.",
                "Is {query} actually a product, or just a feature?",
                "The JTBD teardown: why people really use {query}.",
                "Why general search engines are failing technology analysts.",
                "The blueprint for building developer research terminals."
            ],
            "discussion_questions": [
                "Is {query}'s database-free strategy viable long-term?",
                "How will search engines respond to custom framework scrapers?",
                "Does zero login friction offset the loss of email lead capture?",
                "Should B2B tools prioritize creator templates or enterprise metrics?",
                "What is the bottleneck for scaling real-time web scrapers?",
                "How do you measure confidence ratings in automated summaries?",
                "Is Markdown or raw HTML better for LLM reasoning pipelines?",
                "Would you pay for custom domain exports in {query}?",
                "What is the biggest risk for {query} in the next 12 months?",
                "How can builders bypass anti-bot crawlers sustainably?"
            ],
            "contrarian_angles": [
                "Chat interfaces are actually a step backward for strategic product research.",
                "No-account onboarding is better than email wall lists for early SaaS traction.",
                "API key friction is a feature, not a bug—it filters for high-value users.",
                "Citations are more important than model parameters for RAG pipelines.",
                "Web scraping is a commodity; the orchestrator layer is the actual moat.",
                "Most startups don't need a database, just organized JSON file storage.",
                "Creators care more about pre-made slide outlines than detailed spreadsheets.",
                "Monetizing raw search is easier than monetizing general advice.",
                "Structured frameworks are better than prompt tuning for reducing hallucinations.",
                "Tailwinds matter more than product features for early-stage startup timing."
            ],
            "future_research_ideas": [
                "Deep dive into the pricing models of comparable developer platforms.",
                "Benchmarking scraping success rates against anti-bot providers.",
                "Evaluation of multi-agent latency under asynchronous queues.",
                "Analyzing user retention loops in login-free applications."
            ]
        }

        data = self.llm.query_structured_section("creator_assets", system_prompt, context, query, baseline)
        return CreatorAssets.model_validate(data)
