# 🔍 ProductLens AI

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python: 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit: 1.40+](https://img.shields.io/badge/Streamlit-1.40%2B-red.svg)](https://streamlit.io/)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg)](CONTRIBUTING.md)

**ProductLens AI** is an AI-powered Product Research Copilot built for content creators, aspiring product managers, and technology strategy analysts. 

Rather than functioning as a generic chat interface, **ProductLens AI** acts as an internal research terminal. It takes any startup, app, product, or strategy query and compiles a structured, source-grounded product teardown report complete with strategic frameworks, target user personas, PLG loops, competitive matrices, and copy-pasteable social assets (LinkedIn post, X thread, Instagram Reel script).

---

## 📸 Interface Screenshots & Demo

### 🚀 Search Dashboard & Intent Classification
![Search Dashboard](https://raw.githubusercontent.com/username/productlens-ai/main/assets/screenshots/dashboard_mock.png)
*Placeholder: Interface displaying search query console and real-time execution logger.*

### 📊 Applied Business Frameworks
![Frameworks Cards](https://raw.githubusercontent.com/username/productlens-ai/main/assets/screenshots/frameworks_mock.png)
*Placeholder: Visual layout showing Plotly SWOT and Pirate metric funnel chart integrations.*

---

## ⚙️ Architecture & Data Flow

```mermaid
graph TD
    User([User Query]) --> |1. Input Query| App[Streamlit app.py]
    App --> |2. Delegate Run| Orchestrator[ResearchOrchestrator]
    
    Orchestrator --> |3. Intent Detection| Intent[Intent Classifier]
    Orchestrator --> |4. Fetch| Retrieval[Search Service]
    Retrieval --> |Context.dev search| API1[Context.dev API]
    Retrieval --> |Tavily search| API2[Tavily API]
    Retrieval --> |Crawler backup| BS4[BeautifulSoup Scraper]
    
    API1 & API2 & BS4 --> |Raw context| Collector[Source Collector]
    Collector --> Cleaner[Source Cleaner] --> Ranker[Source Ranker]
    
    Ranker --> |Clean Grounded Sources| Agents[Multi-Agent Pipeline]
    
    Agents --> PM[PM Thinking Agent]
    Agents --> Comp[Competitor Agent]
    Agents --> Growth[Growth Agent]
    Agents --> Framework[Framework Agent]
    Agents --> Content[Content Agent]
    
    PM & Comp & Growth & Framework & Content --> |JSON Schemas| Validator[Pydantic Validator]
    
    Validator --> |Validated Data| Orchestrator
    Orchestrator --> |5. Save File| Storage[ReportStorage]
    Storage --> |JSON & Markdown| Reports[(reports/ Directory)]
    Orchestrator --> |6. Render Page| App
```

---

## ✨ Features

- **Query Intent Classifier**: Automatically maps queries to custom categories (e.g. Failure Analysis, Growth Strategy, Competitor Comparison, Product Analysis).
- **Advanced Context Curation**: Pools web data, strips HTML boilerplate (headers, footer navigation, advertisement banners), deduplicates paragraphs, and ranks sections based on term match.
- **Strict Grounded Citations**: Every strategic section lists its references. Citations are parsed in the dashboard into clickable hyperlinks directing to source URLs.
- **Interactive Framework Visualizations**: Auto-populates business models and renders dynamic charts (e.g. Plotly SWOT grids, vertical AARRR conversion funnels).
- **Creator Copywriting Engine**: Synthesizes content assets, hooks, newsletters, and contrarian angles ready for social platforms.
- **Zero-Crash Heuristics Fallback**: Works out-of-the-box even without LLM keys using a rule-based Local Strategist heuristics parsing engine.

---

## 🛠️ Tech Stack

- **Frontend**: Streamlit, HTML, Vanilla CSS
- **Orchestration**: Python, Pydantic (data validations)
- **Search & Scraping**: Context.dev API, Tavily API, BeautifulSoup4, Requests
- **Visualizations**: Plotly, Pandas
- **Configurations**: Python-dotenv, Typings

---

## 📁 Repository Directory Structure

```text
productlens-ai/
├── .github/                   # GitHub issues & PR templates
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   └── PULL_REQUEST_TEMPLATE.md
├── reports/                   # Ignored local report files
│   ├── json/
│   ├── markdown/
│   └── pdf/
├── src/                       # Source code root
│   ├── agents/                # PM, Growth, and Competitor agents
│   ├── assets/                # Styling CSS assets
│   ├── frameworks/            # Business models SWOT, AARRR, Hook logic
│   ├── models/                # Pydantic schema declarations
│   ├── orchestrator/          # Research orchestrator controller
│   ├── prompts/               # System instruction prompts
│   ├── reports/               # Local report serialization storage
│   ├── retrieval/             # Search API clients and BeautifulSoup crawler
│   ├── services/              # LLM and search coordinators
│   └── utils/                 # Logging and config helpers
├── app.py                     # Entry Streamlit app dashboard
├── .env.example               # Environment variables configuration template
├── requirements.txt           # Project package dependencies
├── LICENSE                    # MIT Open Source License
├── CHANGELOG.md               # Versioning log
├── CONTRIBUTING.md            # Development guide
├── CODE_OF_CONDUCT.md         # Community code of conduct guidelines
└── SECURITY.md                # Security policy and vulnerability disclosures
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+ installed on your system.

### 1. Clone the repository
```bash
git clone https://github.com/your-username/productlens-ai.git
cd productlens-ai
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables
Copy the template configuration file:
```bash
cp .env.example .env
```
Open `.env` and fill in your keys:
```ini
# Primary search retrieval API key
CONTEXT_API_KEY=your_context_dev_key_here

# Fallback search API key
TAVILY_API_KEY=your_tavily_key_here

# Optional: Add OpenAI key for LLM report completions.
# If left empty, the app runs using the local heuristics engine.
OPENAI_API_KEY=
```

### 4. Run the Streamlit application
```bash
streamlit run app.py
```
Open your browser and navigate to `http://localhost:8501`.

---

## 🔍 Sample Search Queries

You can analyze any product or startup using queries such as:
* `"Analyze Notion's growth strategy"` (Loads specific pre-configured creator brief presets)
* `"Why did Google Plus fail?"` (Triggers Failure Analysis & SWOT framework)
* `"Compare Perplexity and ChatGPT"` (Triggers Competitor Comparison & Blue Ocean framework)
* `"Explain Cursor AI growth loop"` (Triggers Growth Strategy & Hook model framework)
* `"Analyze Sarvam AI"` (Triggers Company Analysis & Porter's Five Forces framework)

---

## 📋 Sample Teardown Output (Markdown)

Every successful report run generates a matching `.md` document stored under `reports/markdown/`. Below is a layout preview of the produced report:

```markdown
# ProductLens AI Teardown Report: Notion's growth strategy
- **Research Intent**: Growth Strategy
- **Generated At**: 2026-07-14T01:00:00Z
- **Sources Evaluated**: 10 refs

## Executive Summary
Notion won by replacing scattered productivity tools with a flexible workspace rather than competing as another note-taking app. [Source: 1] *(Confidence: High)*

### Key Lessons for Builders
- The real moat wasn't features—it was adaptability. [Source: 1] *(Confidence: High)*
- Modular databases empower non-technical users to build custom workspaces. [Source: 2] *(Confidence: High)*

...
```

---

## ⚠️ Known Limitations

- **Rate Limits**: Heavy parallel scraping may trigger rate limits on third-party search engines.
- **Python 3.8 Constraints**: Certain Pydantic v2 schemas evaluate slower on older Python runtimes.
- **Search Freshness**: Relies on public indexing; very early-stage stealth startups might return sparse search results.

---

## 🗺️ Roadmap & Future Plans

- [ ] **Stripe Integration & Auth**: Adding B2B payment gateways and login management.
- [ ] **PDF Custom Export**: Direct PDF template compilers with custom branding.
- [ ] **Browser Extensions**: Clippings tool to import links directly from chrome into the search pipeline.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
