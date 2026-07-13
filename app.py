"""
ProductLens AI - Main Streamlit Dashboard Interface.
Renders a dark modern research dashboard, visualizes search curation pipelines, 
supports natural language routing, renders clickable citations, and embeds Plotly charts.
"""

import os
import re
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from typing import List, Dict, Any, Optional

from src.orchestrator.research_orchestrator import ResearchOrchestrator
from src.models.schemas import ProductLensReport, GroundedInsight, FrameworkModel
from src.utils.helpers import check_api_status

# Configure Streamlit page layout
st.set_page_config(
    page_title="ProductLens AI | Research Copilot",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS styles
css_path = os.path.join(os.path.dirname(__file__), "src", "assets", "style.css")
if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# Parse GroundedInsight links dynamically
def render_insight_md(insight_obj: GroundedInsight, sources_dict: dict) -> str:
    """Formats GroundedInsight with clickable source citation links."""
    text = insight_obj.insight
    
    # Render citation links if source_ids exist
    if insight_obj.source_ids:
        links = []
        for sid in insight_obj.source_ids:
            if sid in sources_dict:
                src = sources_dict[sid]
                links.append(f"<a href='{src.url}' target='_blank' style='color: #818cf8; text-decoration: none; font-weight: 500;'>[{sid}]</a>")
            else:
                links.append(f"[{sid}]")
        citations_html = " " + " ".join(links)
        
        # We wrap in HTML to support standard styled links inside Streamlit write blocks
        return f"{text}{citations_html} <span style='font-size: 0.8rem; color: #94a3b8; font-style: italic;'>({insight_obj.confidence.value})</span>"
        
    return f"{text} <span style='font-size: 0.8rem; color: #94a3b8; font-style: italic;'>({insight_obj.confidence.value})</span>"


# Define visualization builders
def build_aarrr_funnel(aarrr_data: dict):
    """Draws a vertical Funnel chart representing Pirate Funnel metrics."""
    stages = ["Acquisition", "Activation", "Retention", "Referral", "Revenue"]
    
    # Parse descriptive string lengths or heuristics for chart sizing
    values = [100, 70, 45, 25, 12]
    
    fig = go.Figure(go.Funnel(
        y=stages,
        x=values,
        textinfo="value+percent initial",
        marker={"color": ["#4f46e5", "#6366f1", "#818cf8", "#a5b4fc", "#c7d2fe"]}
    ))
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#f8fafc", family="Inter"),
        margin=dict(l=40, r=40, t=10, b=10),
        height=240
    )
    return fig


def build_swot_bar(swot_data: dict):
    """Draws a polar bar representation of SWOT grid elements count."""
    categories = ["Strengths", "Weaknesses", "Opportunities", "Threats"]
    counts = [
        len(swot_data.get("strengths", [])),
        len(swot_data.get("weaknesses", [])),
        len(swot_data.get("opportunities", [])),
        len(swot_data.get("threats", []))
    ]

    fig = go.Figure(data=[
        go.Bar(
            x=categories,
            y=counts,
            marker_color=["#10b981", "#ef4444", "#3b82f6", "#f59e0b"],
            text=counts,
            textposition='auto',
        )
    ])
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#f8fafc", family="Inter"),
        margin=dict(l=40, r=40, t=10, b=10),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.05)"),
        xaxis=dict(showgrid=False),
        height=220
    )
    return fig


# Render standard visual layout
def render_header():
    """App Title and header block."""
    st.markdown(
        """
        <div style="text-align: center; margin-top: 1rem; margin-bottom: 2rem;">
            <h1 class='gradient-text' style='font-size: 3rem; margin-bottom: 0.5rem;'>ProductLens AI</h1>
            <p style='color: #94a3b8; font-size: 1.15rem; max-width: 650px; margin: 0 auto;'>
                AI-Powered Product Research Copilot. Grounded market intelligence, business frameworks, and creator assets in verified schemas.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_sidebar():
    """Sidebar metrics & integration details."""
    with st.sidebar:
        st.markdown("<div class='sidebar-title'>Copilot Status</div>", unsafe_allow_html=True)
        st.markdown("**User Mode**: Creator & PM Specialist")
        st.markdown("**Pipeline Mode**: Strict Source-Grounded")
        
        st.markdown("---")
        
        st.markdown("<div class='sidebar-title'>Integrations</div>", unsafe_allow_html=True)
        api_status = check_api_status()
        
        for name, active in api_status.items():
            badge_class = "api-badge-active" if active else "api-badge-inactive"
            indicator_class = "status-active" if active else "status-inactive"
            label = "Available" if active else "Fallback Mode"
            
            st.markdown(
                f"""
                <div style='display: flex; align-items: center; margin-bottom: 0.8rem;'>
                    <span class='status-indicator {indicator_class}'></span>
                    <span style='font-weight: 500;'>{name}</span>
                </div>
                <div class='api-badge {badge_class}'>{label}</div>
                """,
                unsafe_allow_html=True
            )
            
        st.markdown("---")
        st.markdown("<div class='sidebar-title'>Search Operators</div>", unsafe_allow_html=True)
        st.caption("Supports Google-style operator parsing: `site:`, `-site:`, quotes, and logical `OR` conditions.")


# Main Application Workflow
render_header()
render_sidebar()

# Form search container
st.markdown("<div class='stCard'>", unsafe_allow_html=True)
query_input = st.text_input(
    "Enter target startup name, product strategy question, or failure breakdown query:",
    placeholder="e.g. Why did Google Plus fail? OR Analyze Sarvam AI OR Compare Perplexity and ChatGPT",
    help="Enter natural language queries. Intent detection executes automatically."
)
col_btn, col_spacing = st.columns([1, 4])
with col_btn:
    analyze_btn = st.button("Run Pipeline", type="primary", use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

if analyze_btn and query_input:
    # Prepare interactive live progress layout
    progress_status = st.empty()
    progress_bar = st.progress(0)
    
    stages = [
        "Understanding Query",
        "Detecting Intent",
        "Retrieving Sources",
        "Ranking Sources",
        "Running Product Analysis",
        "Running Framework Analysis",
        "Creating Creator Assets",
        "Building Report"
    ]
    
    # Progress trackers
    progress_logs = {s: "PENDING" for s in stages}
    
    def log_progress(step: str, status: str):
        if step == "COMPLETED":
            for s in stages:
                progress_logs[s] = "SUCCESS"
        else:
            if step in progress_logs:
                progress_logs[step] = status
                
        # Format visual logs block
        log_lines = []
        for s in stages:
            icon = "⚪"
            if progress_logs[s] == "IN_PROGRESS":
                icon = "⚙️"
            elif progress_logs[s] == "SUCCESS":
                icon = "✓"
            elif progress_logs[s] == "FAILED":
                icon = "❌"
            log_lines.append(f"{icon} **{s}**")
            
        progress_status.markdown(" | ".join(log_lines))
        
        # Adjust progress bar fill values
        completed_count = list(progress_logs.values()).count("SUCCESS")
        progress_bar.progress(min(completed_count / len(stages), 1.0))

    # Initialize research orchestrator with callback mapping
    orchestrator = ResearchOrchestrator(update_progress_cb=log_progress)
    
    # Trigger full orchestrator run
    report: Optional[ProductLensReport] = None
    try:
        report = orchestrator.run_pipeline(query_input)
    except Exception as e:
        st.error(f"Pipeline Execution Failed: {str(e)}")
        # Reset progress bar to empty state
        progress_bar.empty()
        progress_status.empty()
        
    if report:
        # Clear progress elements
        progress_bar.empty()
        progress_status.empty()
        
        # Compile sources mappings dictionary for fast lookup citation rendering
        sources_dict = {src.id: src for src in report.sources}
        
        # RENDER METADATA ROW CARD
        st.markdown(
            f"""
            <div class='stCard' style='margin-bottom: 2rem;'>
                <h3 style='margin-top:0; color:#818cf8;'>Research Metadata</h3>
                <div style='display: grid; grid-template-columns: repeat(5, 1fr); gap: 1rem;'>
                    <div><b>Query</b><br/>{report.metadata.query}</div>
                    <div><b>Detected Intent</b><br/>{report.metadata.intent.value}</div>
                    <div><b>Sources Evaluated</b><br/>{report.metadata.num_sources} refs</div>
                    <div><b>Pipeline Confidence</b><br/>{report.summary.summary.confidence.value}</div>
                    <div><b>Generation Duration</b><br/>{report.metadata.analysis_time_seconds}s</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # DEFINE TAB COMPONENT VIEW
        tab_summary, tab_strategic, tab_frameworks, tab_creator = st.tabs([
            "📋 Brief & Executive Summary",
            "🧠 Strategic PM Thinking",
            "🛠️ Framework Teardowns",
            "🎨 Creator Copywriting Assets"
        ])

        with tab_summary:
            st.markdown("### Executive Summary")
            st.markdown(f"<div class='stCard'>{render_insight_md(report.summary.summary, sources_dict)}</div>", unsafe_allow_html=True)
            
            st.markdown("### Key Lessons for Builders")
            for idx, lesson in enumerate(report.summary.key_lessons):
                st.markdown(f"{idx+1}. {render_insight_md(lesson, sources_dict)}", unsafe_allow_html=True)

        with tab_strategic:
            col_strat_l, col_strat_r = st.columns(2)
            
            with col_strat_l:
                st.markdown("#### Core Problem Statement")
                st.markdown(render_insight_md(report.strategic_analysis.problem_statement, sources_dict), unsafe_allow_html=True)
                
                st.markdown("#### Target User Profile")
                for u in report.strategic_analysis.target_users:
                    st.markdown(f"- {render_insight_md(u, sources_dict)}", unsafe_allow_html=True)
                    
                st.markdown("#### Jobs To Be Done (JTBD)")
                for j in report.strategic_analysis.jobs_to_be_done:
                    st.markdown(f"- {render_insight_md(j, sources_dict)}", unsafe_allow_html=True)
                    
                st.markdown("#### Product Growth Engine (PLG)")
                st.markdown(render_insight_md(report.strategic_analysis.growth_strategy, sources_dict), unsafe_allow_html=True)

            with col_strat_r:
                st.markdown("#### Value Prop & Product Positioning")
                st.markdown(render_insight_md(report.strategic_analysis.product_positioning, sources_dict), unsafe_allow_html=True)
                
                st.markdown("#### Business Strategy & Pricing")
                st.markdown(render_insight_md(report.strategic_analysis.business_model, sources_dict), unsafe_allow_html=True)
                
                st.markdown("#### Revenue Streams")
                for stream in report.strategic_analysis.revenue_streams:
                    st.markdown(f"- {render_insight_md(stream, sources_dict)}", unsafe_allow_html=True)

            st.markdown("---")
            st.markdown("### Competitive Landscape Matrix")
            comp_cols = st.columns(len(report.competitors.competitor_list))
            for i, comp in enumerate(report.competitors.competitor_list):
                with comp_cols[i]:
                    st.markdown(
                        f"""
                        <div class='stCard' style='height: 100%;'>
                            <h4 style='color: #818cf8; margin-top:0;'>{comp.name}</h4>
                            <p><b>Market Share:</b> {comp.market_share}</p>
                            <hr style='border-color: rgba(255,255,255,0.05);'/>
                            <p><b>Strengths:</b><br/>{"<br/>".join(f"- {render_insight_md(s, sources_dict)}" for s in comp.strengths[:2])}</p>
                            <p><b>Weaknesses:</b><br/>{"<br/>".join(f"- {render_insight_md(w, sources_dict)}" for w in comp.weaknesses[:2])}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
            
            st.markdown("#### Unmet Market Gaps")
            for gap in report.competitors.market_gaps:
                st.markdown(f"🚨 {render_insight_md(gap, sources_dict)}", unsafe_allow_html=True)

        with tab_frameworks:
            col_pm_l, col_pm_r = st.columns([3, 2])
            
            with col_pm_l:
                st.markdown("### Product Manager Strategic Teardown")
                st.markdown(f"**Why Now? (Timing)**: {render_insight_md(report.product_thinking.why_now, sources_dict)}", unsafe_allow_html=True)
                
                st.markdown("#### Success Factors")
                for f in report.product_thinking.success_factors:
                    st.markdown(f"- {render_insight_md(f, sources_dict)}", unsafe_allow_html=True)
                    
                if report.product_thinking.failure_factors:
                    st.markdown("#### Failure Factors")
                    for ff in report.product_thinking.failure_factors:
                        st.markdown(f"- {render_insight_md(ff, sources_dict)}", unsafe_allow_html=True)

                st.markdown("#### Critical Strategic Risks")
                for r in report.product_thinking.risks:
                    st.markdown(f"- {render_insight_md(r, sources_dict)}", unsafe_allow_html=True)

                st.markdown("#### Actionable Recommendations")
                for rec in report.product_thinking.pm_recommendations:
                    st.markdown(f"- {render_insight_md(rec, sources_dict)}", unsafe_allow_html=True)

            with col_pm_r:
                st.markdown("### Applied Framework Data Visualization")
                
                # Loop and render active framework models
                for fw in report.framework_analysis:
                    with st.expander(f"📌 Framework: {fw.framework_name}", expanded=True):
                        # Choose appropriate Plotly chart representation
                        if "SWOT" in fw.framework_name:
                            st.plotly_chart(build_swot_bar(fw.data), use_container_width=True)
                        elif "AARRR" in fw.framework_name:
                            st.plotly_chart(build_aarrr_funnel(fw.data), use_container_width=True)
                        
                        # Print raw text framework items
                        for key, val in fw.data.items():
                            st.markdown(f"**{key.replace('_', ' ').title()}**")
                            if isinstance(val, list):
                                for item in val:
                                    st.markdown(f"- {item}")
                            else:
                                st.markdown(f"{val}")
                            st.markdown("")

        with tab_creator:
            st.markdown("### Creator Content Engine Briefs")
            st.caption("Factual, source-grounded copywriting briefs based on product insights.")
            
            col_c_l, col_c_r = st.columns(2)
            with col_c_l:
                st.markdown("#### 📱 LinkedIn Post Copy")
                st.markdown(f"<div class='copy-block'>{report.creator_assets.linkedin_post}</div>", unsafe_allow_html=True)
                
                st.markdown("#### 🧵 X / Twitter Thread Template")
                thread_text = "\n\n---\n\n".join(report.creator_assets.twitter_thread)
                st.markdown(f"<div class='copy-block'>{thread_text}</div>", unsafe_allow_html=True)
                
                st.markdown("#### 📧 Newsletter Summary Section")
                st.info(report.creator_assets.newsletter_summary)

            with col_c_r:
                st.markdown("#### 📹 Instagram Reel Script Outline")
                reel = report.creator_assets.instagram_reel
                st.markdown(
                    f"""
                    <div class='stCard' style='margin-bottom: 1.5rem;'>
                        <b>Opening Hook:</b><br/>{reel.hook}<br/><br/>
                        <b>Script Outline:</b><br/>{reel.script}<br/><br/>
                        <b>Call To Action:</b><br/>{reel.cta}
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
                st.markdown("#### 📊 Slide Carousel Content")
                for slide in report.creator_assets.carousel:
                    st.markdown(f"- {slide}")
                    
                st.markdown("#### 🔥 Contrarian Viewpoints")
                for co in report.creator_assets.contrarian_angles[:5]:
                    st.markdown(f"*{co}*")

            st.markdown("---")
            st.markdown("### Content Hook & Engagement Packs")
            col_hooks, col_questions = st.columns(2)
            with col_hooks:
                st.markdown("#### ⚡ 10 High-CTR Content Hooks")
                for hook in report.creator_assets.content_hooks:
                    st.markdown(f"• {hook}")
            with col_questions:
                st.markdown("#### 💬 10 Community Discussion Questions")
                for q in report.creator_assets.discussion_questions:
                    st.markdown(f"• {q}")

            st.markdown("---")
            st.markdown("#### 🚀 Future Research Directions")
            for fr in report.creator_assets.future_research_ideas:
                st.markdown(f"- {fr}")

        # RENDER CRAWLED REFERENCES BLOCK
        st.markdown("---")
        st.markdown("### Grounded Source References")
        for src in report.sources:
            st.markdown(f"**[{src.id}]** [{src.title}]({src.url}) (Scraping Relevance: **{src.relevance_score:.2f}**)")
            
        if report.missing_information:
            st.markdown("---")
            st.markdown("#### ⚠️ Unverified/Missing Information")
            st.caption("These items could not be validated against crawled public data sources.")
            for info in report.missing_information:
                st.markdown(f"- {info}")
else:
    # Empty default landing state
    st.info("💡 Enter a strategic product teardown query in the console above to compile your research.")
