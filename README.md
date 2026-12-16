# AI Startup Idea Validator

An AI-assisted platform that evaluates a startup concept and turns the research into an actionable launch plan. Built for the **Infosys Springboard 7.0** project.

## Live demo

- **Application:** https://ai-startup-idea-validator-es9l.onrender.com/
- **Health endpoint:** https://ai-startup-idea-validator-es9l.onrender.com/health

> The hosted demo uses environment-managed API credentials. On Render's free tier, the first request after inactivity may take longer while the service wakes up. A successful homepage load alone does not prove that the AI validation pipeline is configured; use the health endpoint and run a sample validation.

## What it does

Submit a startup idea to run a multi-stage validation workflow:

1. **Market and web research** — searches current web information and market signals with Tavily.
2. **Competitor research** — retrieves and ranks competitor-related web findings using ChromaDB.
3. **SWOT and risk analysis** — identifies strengths, weaknesses, opportunities, threats, and key risks.
4. **MVP planning** — recommends a minimum viable product feature set using MoSCoW-style prioritisation.
5. **Go-to-market planning** — creates an initial positioning and launch strategy.
6. **Startup advisor chatbot** — answers follow-up questions using the generated validation context.
7. **PDF report** — creates a downloadable report from the validation result.
8. **Quality checks** — evaluates the returned result against deterministic output checks.

### Technology

- **Backend:** Python, FastAPI, Uvicorn, Pydantic
- **AI orchestration:** CrewAI
- **LLM provider:** OpenRouter (configured through CrewAI/LiteLLM)
- **Web research:** Tavily API (**Tavily is the sole web-search provider**)
- **Competitor retrieval:** ChromaDB
- **PDF reports:** ReportLab
- **Frontend:** HTML, CSS, JavaScript

## Repository structure

```text
.
├── backend/
│   ├── main.py                  # Application entry point
│   ├── web_search_agent.py      # FastAPI routes and application setup
│   ├── crew_orchestrator.py     # Market research and competitor workflow
│   ├── swot_risk_agent.py       # SWOT and risk analysis
│   ├── mvp_agent.py             # MVP feature prioritisation
│   ├── gtm_agent.py             # Go-to-market strategy
│   ├── chatbot_agent.py         # Follow-up advisor chatbot
│   ├── report_agent.py          # PDF report generation
│   ├── quality_checks.py        # Output quality checks
│   ├── search_optimization.py   # Search-query construction
│   ├── requirements.txt
│   ├── .env.example
│   └── tests/
├── frontend/
│   └── index.html
└── agile/
    └── Agile_Sheet_Team_Alpha.xlsx
```

## Run locally

### 1. Requirements

- Python 3.11 (the Render configuration currently specifies Python 3.11.9)
- A Tavily API key
- An OpenRouter API key

### 2. Install dependencies

From the repository root:

```bash
cd backend
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\\Scripts\\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file inside `backend/` (or set these variables in your shell/hosting provider):

```env
TAVILY_API_KEY=your_tavily_api_key
OPENROUTER_API_KEY=your_openrouter_api_key
CREWAI_MODEL=openrouter/openai/gpt-4o-mini
```

Never commit the real `.env` file or expose API keys in frontend code. The repository includes `backend/.env.example` as a template.

### 4. Start the server

From the `backend/` directory:

```bash
python main.py
```

Open http://127.0.0.1:8900 in your browser. The server uses the hosting provider's `PORT` environment variable when present.

## API endpoints

All request and response bodies use JSON unless noted.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Serves the frontend |
| GET | `/health` | Service health and component status |
| POST | `/api/validate` | Runs the full validation pipeline |
| POST | `/api/search-agent` | Runs market research (compatibility endpoint) |
| POST | `/api/chat` | Asks a follow-up question about a startup idea |
| POST | `/api/report` | Generates a PDF report |
| POST | `/api/quality-check` | Scores a validation result using deterministic checks |
| GET | `/api/knowledge-base` | Returns chatbot knowledge-base status |

### Example: validate a startup idea

```bash
curl -X POST http://127.0.0.1:8900/api/validate \\
  -H "Content-Type: application/json" \\
  -d '{"idea":"An AI tutor for engineering students"}'
```

The full validation response contains `startup_idea`, `market_validation`, `swot_analysis`, `mvp_features`, `gtm_strategy`, and chatbot readiness information.

### Example: health check

```bash
curl http://127.0.0.1:8900/health
```

## Tests

From `backend/` with dependencies and required environment variables configured:

```bash
python smoke_test.py
pytest -q
```

The smoke test checks that the FastAPI health endpoint responds. The full validation route makes live calls to external AI/search services, so it requires valid API credentials and may incur provider usage.

## Deployment on Render

The repository contains a Render service configuration at `backend/render.yaml`.

For a manual Render web-service setup, use:

- **Root directory:** `backend`
- **Runtime:** Python
- **Build command:** `pip install -r requirements.txt`
- **Start command:** `python main.py`
- **Environment variables:** `TAVILY_API_KEY`, `OPENROUTER_API_KEY`, and (optionally) `CREWAI_MODEL`

Add secrets in the Render dashboard; do not put actual credentials in source control. After deployment, check `/health` and submit a test idea through the application.

## Security and operational notes

- API keys belong only in environment variables or a hosting provider's secret manager.
- The current API enables permissive CORS; restrict allowed origins before using this service with a public production frontend.
- Add rate limiting, authentication, durable storage, and monitoring before handling sensitive or high-volume production workloads.
- AI-generated market estimates and recommendations should be checked against their cited sources; this tool is decision support, not a guarantee of commercial success.

## Project

**AI Startup Idea Validator — Infosys Springboard 7.0**

