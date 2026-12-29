# Implementation status

This status distinguishes implemented/locally tested behavior from requested but unfinished product scope. The repository is **not a complete implementation of the full acceptance brief**.

## Verified in this workspace

- Installed the declared backend requirements in `backend/venv` using Python 3.13.14.
- `backend/tests`: **58 passed** in the latest full run.
- `node --check frontend/app.js` passed.
- TestClient checks and a real Uvicorn HTTP smoke test returned HTTP 200 for the frontend, `/api/health`, local location search, synthetic weather, the 15-agent catalog, and a completed LangGraph workflow.
- Added SQLite-compatible local persistence for registration, login/logout, profile updates, saved locations, citizen reports, and privacy-grouped nearby aggregates; targeted persistence and ORM tests pass.
- A desktop browser flow against temporary SQLite verified account registration/login, saved-location creation, and report submission. Each agent now exposes its own JSON input schema and standalone run/history controls; the catalog returns all 15 schemas. The frontend uses same-origin API requests on arbitrary ports. No full product E2E or mobile visual test was run.
- A desktop browser verified the city-map OpenStreetMap fallback and report-marker disclaimer when no Google Maps key is configured. Google Maps itself was not tested because this workspace has no Google Maps key.
- All 15 individual agent APIs and LangGraph specialist nodes now invoke independent, role-specific Gemini reasoning when configured; without a key, text agents explicitly use local specialist mode. The Vision card accepts image bytes and uses Gemini multimodal analysis. Provider behavior is covered with mocked tests; a successful live Gemini response has not been verified.

## Feature status

| Area | Status |
|---|---|
| Offline location search | Implemented for a bundled list of 46 synthetic-profile Indian cities/towns and capitals, including the requested major cities. The separate state/UT endpoint has the full 28+8 name catalog. It is not a broad district gazetteer. |
| Demo weather and scenarios | Implemented, deterministic by location/scenario, clearly labeled synthetic, and default without a weather API. All 13 named scenarios are exposed. |
| Risk engine | Implemented as a deterministic, explainable hazard/exposure/vulnerability score with bounded feature inputs. Not scientifically calibrated. |
| Simulation API | Implemented for one run and two-scenario comparison. Simulation history, scenario saving, report downloads, and progression charts are not implemented. |
| Individual agents | 15 distinct Python modules, independent Pydantic contracts, schema discovery, editable per-agent dashboard inputs, direct run buttons, per-agent outputs/history, tool/source summaries, role-specific Gemini brains, and redacted SQLite execution metadata are implemented. Their limits are detailed below. |
| LangGraph | Bounded supervisor, conditional fan-out to specialist nodes, role-specific Gemini reasoning when configured, result aggregation, an 80-second timeout, and redacted API-run workflow history are implemented. No durable queue, retry/cancel lifecycle, approval UI, or automatic scheduler is implemented. |
| Route planning | Implemented with NetworkX Dijkstra on a small synthetic local graph and scenario closures. It is not city street routing and is unsafe for real travel. |
| Frontend | Existing static responsive dashboard is served by FastAPI; local catalog/weather/scenario and agent/workflow endpoints are connected. This is not the requested React/Vite application, and there is no full browser E2E suite. |
| City map | Uses Google Maps JavaScript when `GOOGLE_MAPS_API_KEY` is configured; otherwise clearly reports and falls back to OpenStreetMap. The browser key must be restricted by HTTP referrer. |
| Gemini | Shared backend Gemini configuration drives all 15 independent specialist brains and the citizen chat. Without a key, text agents use labelled local mode; a configured provider failure is explicit. No successful live provider response has been verified. |
| Authentication, reports, profile | SQLite initializes automatically for local auth, password changes with session revocation, profile updates, saved locations, and citizen reports. A desktop browser flow verified registration/login, location save, and report submission. PostgreSQL/PostGIS support remains optional. Report image upload and administrator review/status workflows remain unfinished. |
| Vision | JPEG/PNG/WebP input is validated and sent to Gemini for multimodal analysis when configured; uploaded bytes are not stored by the app. No real-key provider call was tested. |
| Knowledge retrieval | Citizen chatbot has a small local keyword-based educational passage set. A sourced, ingested RAG corpus, source dates, embeddings, and retrieval evaluation are not implemented. |
| Notifications/resources/emergency | Independent agents produce synthetic drafts/resources/checklists. Durable notification management, real admin resource changes, persisted rescue requests, or actual dispatch are not implemented. |
| Deployment | Docker and Render starter configuration added. No hosted deployment, persistent Render database, migrations-on-deploy, or external integration is verified. |
| Translations | Existing dashboard English/Hindi strings remain partial. The additional requested regional language dictionaries and complete RTL behavior are not implemented. |

## Agent-by-agent execution status

Every listed agent has an independent module and can be called at `POST /api/agents/{id}/run`. “Implemented” here means the deterministic demonstration function is present, not that every requested production responsibility is complete.

| Agent ID | Executable behavior | Explicit limitation |
|---|---|---|
| `citizen-profile` | Validates profile/preferences and gates sensitive requested changes on confirmation | Does not retrieve or persist an authenticated profile |
| `user-guide` | Searches application guidance and returns internal view identifiers | Small in-code keyword guide, not documentation RAG |
| `assistant` | Gemini selects up to five allow-listed specialists for workflows; local mode uses deterministic intent routing | An individual assistant run plans/delegates but does not execute selected specialists itself |
| `weather` | Returns local scenario-based current/hourly/daily synthetic data | No live or observed weather |
| `flood-prediction` | Runs the deterministic score with factors and limitations | Not a calibrated hydrology/ML model |
| `analytics-recovery` | Aggregates supplied reports and returns recovery checklist | No Pandas/DB time-series or infrastructure analysis |
| `medical-help` | Returns general flood health and safety guidance | No diagnosis, prescription, or sourced medical retrieval |
| `report-verification` | Checks fields, timestamps, coordinates, duplicates; flags for review | No image analysis or administrator review workflow |
| `safe-route-planning` | Dijkstra on synthetic graph; marks scenario closures and emits LineString | No real road network, travel-time estimate, or safe-travel assurance |
| `risk-assessment` | Separates hazard, exposure, and vulnerability scores | Synthetic assumptions only |
| `notification` | Creates a threshold-based notification draft | Does not persist, deliver, or publish alerts |
| `resources` | Returns synthetic nearby demo resource records | Not real facilities or availability |
| `vision` | Validates uploaded image bytes and invokes Gemini multimodal analysis when configured | Requires a supported image and configured key; provider call not externally verified |
| `citizen-chatbot` | Retrieves local general safety passages and adds specialist Gemini interpretation when configured | No durable conversations or sourced/embedded RAG |
| `emergency-rescue` | Provides checklist and requires confirmation for a simulated request | Does not persist a request or contact responders |

## Required setup and limitations

- Optional Gemini: configure `GEMINI_API_KEY` and a supported `GEMINI_MODEL` in `backend/.env`; this workspace did not verify a real provider call.
- Local setup initializes the default SQLite database. PostgreSQL deployments require a configured PostgreSQL/PostGIS `DATABASE_URL` and Alembic migrations.
- Optional Google Maps: configure a Maps JavaScript API key restricted to the site's HTTP referrers in `GOOGLE_MAPS_API_KEY` in `backend/.env`; OpenStreetMap remains the explicit fallback.
- Do not use any scenario score, route, notification, resource, or generated report for actual emergency decisions. For immediate danger in India, call **112** and follow local authorities.

## Local commands

```powershell
.\scripts\setup.ps1
.\scripts\start.ps1
.\scripts\test.ps1
.\scripts\seed_demo.ps1
```
