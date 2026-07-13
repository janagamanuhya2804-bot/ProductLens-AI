"""
Handles saving and formatting ProductLensReports in JSON and Markdown formats.
"""

import json
import os
import re
from typing import Dict
from src.models.schemas import ProductLensReport, GroundedInsight


class ReportStorage:
    """Handles persistence of generated strategic reports."""

    def __init__(self, base_dir: str = "reports") -> None:
        self.base_dir = base_dir
        self.json_dir = os.path.join(base_dir, "json")
        self.md_dir = os.path.join(base_dir, "markdown")
        self.pdf_dir = os.path.join(base_dir, "pdf")

        os.makedirs(self.json_dir, exist_ok=True)
        os.makedirs(self.md_dir, exist_ok=True)
        os.makedirs(self.pdf_dir, exist_ok=True)

    def _sanitize_filename(self, query: str) -> str:
        sanitized = query.strip().lower()
        sanitized = re.sub(r'[^a-z0-9_\-\s]', '', sanitized)
        sanitized = re.sub(r'\s+', '_', sanitized)
        return sanitized or "untitled_query"

    def save_report(self, report: ProductLensReport) -> Dict[str, str]:
        """
        Saves report as JSON and formatted Markdown.
        
        Args:
            report: Mapped ProductLensReport.
            
        Returns:
            Dict[str, str]: Mapped stored file paths.
        """
        prefix = self._sanitize_filename(report.metadata.query)

        # 1. Save JSON
        json_path = os.path.join(self.json_dir, f"{prefix}.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(report.model_dump(), f, indent=2, ensure_ascii=False)

        # 2. Save Markdown
        md_path = os.path.join(self.md_dir, f"{prefix}.md")
        md_content = self.generate_markdown(report)
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(md_content)

        return {
            "json": json_path,
            "markdown": md_path
        }

    def _fmt(self, gi: GroundedInsight) -> str:
        """Formats GroundedInsight into a string with citations."""
        citations = f" [Source: {', '.join(map(str, gi.source_ids))}]" if gi.source_ids else ""
        return f"{gi.insight}{citations} *(Confidence: {gi.confidence.value})*"

    def generate_markdown(self, report: ProductLensReport) -> str:
        """Compiles Report structure to readable Markdown format."""
        meta = report.metadata
        lines = [
            f"# ProductLens AI Teardown Report: {meta.query}",
            f"- **Research Intent**: {meta.intent.value}",
            f"- **Generated At**: {meta.generated_at}",
            f"- **Sources Evaluated**: {meta.num_sources}",
            f"- **Analysis Duration**: {meta.analysis_time_seconds} seconds",
            "\n---\n",
            "## Executive Summary",
            self._fmt(report.summary.summary),
            "\n### Key Lessons for Builders",
        ]
        
        for lesson in report.summary.key_lessons:
            lines.append(f"- {self._fmt(lesson)}")

        lines.extend([
            "\n## Strategic Analysis Teardown",
            f"### Core Problem Statement\n{self._fmt(report.strategic_analysis.problem_statement)}\n",
            "### Target Users"
        ])
        for user in report.strategic_analysis.target_users:
            lines.append(f"- {self._fmt(user)}")

        lines.append("\n### Jobs To Be Done (JTBD)")
        for jtbd in report.strategic_analysis.jobs_to_be_done:
            lines.append(f"- {self._fmt(jtbd)}")

        lines.extend([
            f"\n### Product Positioning\n{self._fmt(report.strategic_analysis.product_positioning)}\n",
            f"### Business Model\n{self._fmt(report.strategic_analysis.business_model)}\n",
            "### Revenue Streams"
        ])
        for stream in report.strategic_analysis.revenue_streams:
            lines.append(f"- {self._fmt(stream)}")

        lines.extend([
            f"\n### Growth Strategy\n{self._fmt(report.strategic_analysis.growth_strategy)}",
            "\n---\n",
            "## Competitive Landscape Analysis"
        ])
        
        # Mapped Competitors
        for comp in report.competitors.competitor_list:
            lines.append(f"### Competitor: {comp.name} ({comp.market_share})")
            lines.append("**Strengths**:")
            for s in comp.strengths:
                lines.append(f"- {self._fmt(s)}")
            lines.append("**Weaknesses**:")
            for w in comp.weaknesses:
                lines.append(f"- {self._fmt(w)}")
            lines.append("")

        lines.append("### Unmet Market Gaps")
        for gap in report.competitors.market_gaps:
            lines.append(f"- {self._fmt(gap)}")

        lines.extend([
            "\n---\n",
            "## Strategic Product Thinking",
            f"### Why Now? (Market Timing)\n{self._fmt(report.product_thinking.why_now)}\n",
            "### Success Factors"
        ])
        for factor in report.product_thinking.success_factors:
            lines.append(f"- {self._fmt(factor)}")

        if report.product_thinking.failure_factors:
            lines.append("\n### Failure Factors")
            for factor in report.product_thinking.failure_factors:
                lines.append(f"- {self._fmt(factor)}")

        lines.append("\n### Key Operational/Strategic Risks")
        for risk in report.product_thinking.risks:
            lines.append(f"- {self._fmt(risk)}")

        lines.append("\n### Future Expansion Opportunities")
        for opp in report.product_thinking.future_opportunities:
            lines.append(f"- {self._fmt(opp)}")

        lines.append("\n### Actionable PM Recommendations")
        for rec in report.product_thinking.pm_recommendations:
            lines.append(f"- {self._fmt(rec)}")

        lines.extend([
            "\n---\n",
            "## Business & Product Management Frameworks"
        ])
        for fw in report.framework_analysis:
            lines.append(f"### Framework: {fw.framework_name}")
            for k, v in fw.data.items():
                lines.append(f"**{k.replace('_', ' ').title()}**:")
                if isinstance(v, list):
                    for val in v:
                        lines.append(f"  - {val}")
                else:
                    lines.append(f"  {v}")
            lines.append("")

        # Creator assets
        ca = report.creator_assets
        lines.extend([
            "\n---\n",
            "## Creator Content Opportunities",
            "### Instagram Reel Asset Blueprint",
            f"**Hook**: {ca.instagram_reel.hook}",
            f"**Script**: {ca.instagram_reel.script}",
            f"**CTA**: {ca.instagram_reel.cta}",
            "\n### LinkedIn Post Outline",
            f"```text\n{ca.linkedin_post}\n```",
            "\n### Twitter/X Thread Blueprint"
        ])
        for i, tweet in enumerate(ca.twitter_thread):
            lines.append(f"{i+1}/ {tweet}")

        lines.append("\n### Carousel Slide Plan")
        for slide in ca.carousel:
            lines.append(f"- {slide}")

        lines.extend([
            f"\n### Newsletter Summary\n{ca.newsletter_summary}\n",
            "### 10 Content Hooks"
        ])
        for hook in ca.content_hooks:
            lines.append(f"- {hook}")

        lines.append("\n### 10 Discussion Questions")
        for dq in ca.discussion_questions:
            lines.append(f"- {dq}")

        lines.append("\n### 10 Contrarian Angles")
        for angle in ca.contrarian_angles:
            lines.append(f"- {angle}")

        lines.append("\n### Future Research Ideas")
        for idea in ca.future_research_ideas:
            lines.append(f"- {idea}")

        lines.extend([
            "\n---\n",
            "## Missing/Unverified Information"
        ])
        for info in report.missing_information:
            lines.append(f"- {info}")

        lines.extend([
            "\n---\n",
            "## Grounded References & Sources"
        ])
        for src in report.sources:
            lines.append(f"[{src.id}] **{src.title}** - [Source Link]({src.url}) *(Score: {src.relevance_score:.2f})*")

        return "\n".join(lines)
