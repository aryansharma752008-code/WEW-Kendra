# WEW Kendra — Be Ready. Stay Safe.

WEW Kendra is an educational flood-preparedness and citizen-assistance demo. Its local environmental readings, forecasts, resource listings, routes, and scenario alerts are synthetic and are **not real-time, official, or suitable for emergency decisions**. For immediate danger in India, call **112**.

## Run locally (Windows PowerShell)

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\setup.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\start.ps1
```

Open <http://127.0.0.1:8001>. FastAPI serves the static frontend and API on one origin; interactive API documentation is at <http://127.0.0.1:8001/docs>. To stop the server, close its process window or stop the printed process ID with `Stop-Process -Id <PID>`.

The current frontend is static HTML/CSS/JavaScript; it does not yet use React, Vite, Tailwind, or npm. Setup does not overwrite an existing `backend/.env`. No weather-service key or manual database installation is needed for the demo: setup defaults to local SQLite for authentication, profile, saved locations, and citizen reports unless a database is configured.

## Optional Gemini

Copy the environment template to `backend/.env` and set `GEMINI_API_KEY` there. This enables Gemini as the independent reasoning brain for each agent and for LangGraph specialist runs, as well as `POST /api/chat`. `GEMINI_MODEL` defaults to `gemini-3.5-flash-lite`; use a model available to your Google AI account if that model is unavailable. The key stays on the backend.

Each agent keeps its own validated input contract, specialty instruction, and deterministic tools. Gemini interprets that agent's tool result; it does not replace calculated risk values, synthetic weather, or graph routes. Without a key, text agents remain usable in clearly labelled local specialist mode. Vision requires an image and a configured Gemini key; choose an image in its dashboard card to analyze it. The image is sent to Gemini and is not saved by this app. A provider/model error is reported rather than silently falling back after a configured Gemini request fails.

## Google Maps

Set `GOOGLE_MAPS_API_KEY` in `backend/.env` to show Google Maps in the city map. Enable the Maps JavaScript API and restrict the browser key to your local/deployed HTTP referrers and that API in Google Cloud; the browser key is necessarily visible to visitors, so never use an unrestricted key. If it is unset or Google Maps fails to load, the map explicitly falls back to OpenStreetMap. The city map continues to identify unverified reports and illustrative environmental data as such.

## Demo functionality

- Search a bundled catalog of Indian cities and state/UT capitals without a geocoding service.
- Fetch reproducible scenario-driven weather at `GET /api/weather?latitude=...&longitude=...&scenario=heavy-rainfall`.
- Calculate a transparent demo risk assessment at `GET /api/risk/assessment`.
- Select one of 13 synthetic scenarios at `/api/scenarios`; run bounded numerical simulations at `POST /api/simulation/run` and compare two at `/api/simulation/compare`.
- Execute all 15 separately implemented agent modules at `POST /api/agents/{agent_id}/run`; execution metadata is persisted in a local SQLite log without storing submitted inputs or personal results.
- Open **AI Agents & Command Center** to configure each specialist's own JSON input, run only that agent, inspect its structured output, and retrieve that agent's redacted execution history. `GET /api/agents` returns the input schema for every module.
- Each card reports whether a Gemini key is configured; the returned `ai_brain` object identifies the provider/model used for that execution.
- Run a one-pass, bounded LangGraph supervisor workflow at `POST /api/workflows/run`. A workflow executes the selected specialist nodes, aggregates structured outputs, and records redacted metadata.
- View backend health at `/api/health` and system/provider status at `/api/system/status`.
- Load the restricted browser-map configuration at `/api/maps/config`; its key is only used to load Google Maps JavaScript and must be referrer-restricted.

Demo scores and category limits are illustrative engineering assumptions, not validated hydrological thresholds. Routes use a small synthetic local graph and must not be used to guide real travel. Demo resource availability is not a real facility listing.

## Existing database-backed functions

The repository includes SQLAlchemy models, Alembic migrations, password hashing, bearer-session authentication, password changes with active-session revocation, profile updates, saved locations, and citizen report endpoints. Local setup uses SQLite and initializes its schema automatically. PostgreSQL/PostGIS is also supported; configure a PostgreSQL `DATABASE_URL` in `backend/.env`, then run:

```powershell
Push-Location backend
.\venv\Scripts\alembic.exe upgrade head
Pop-Location
```

Database health is available at `/api/db/health`. Never commit `.env` or database credentials. The public nearby-report endpoint returns grouped approximate locations without descriptions or identities. Report image upload, report verification workflows, report status administration, notification persistence, and account deletion are not yet implemented.

## Tests and checks

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\test.ps1
```

This runs the backend pytest suite and a JavaScript syntax check. It does not claim browser-based end-to-end or mobile-layout verification. Optional demo catalog validation:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\seed_demo.ps1
```

That command validates the generated catalog; it does not seed a database.

## Deployment

`Dockerfile` builds the Python API and serves the bundled static frontend on the provider's `PORT`. `render.yaml` is a starter service configuration. The service uses synthetic data by default; Gemini and a PostgreSQL/PostGIS `DATABASE_URL` are optional environment settings. The Render configuration does not provision persistent database storage. Do not rely on local SQLite files for persistence on ephemeral hosting.

## Architecture

```mermaid
flowchart LR
  Browser[Static citizen dashboard] --> API[FastAPI]
  API --> Catalog[Local seeded location catalog]
  API --> Environment[Scenario and weather service]
  Environment --> Risk[Deterministic hazard, exposure, vulnerability scoring]
  API --> Sim[Scenario simulation]
  API --> Graph[Bounded LangGraph supervisor]
  Graph --> Agents[15 independent agent modules]
  Agents --> RunLog[(Redacted local SQLite execution log)]
  API -. optional configured provider .-> Gemini[Gemini API]
  API --> LocalDB[(SQLite auth, profile, saved locations and reports)]
  API -. optional production database .-> PG[(PostgreSQL/PostGIS)]
```

See [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) for verified scope, per-agent outcomes, and remaining work; [API_DOCUMENTATION.md](API_DOCUMENTATION.md) lists the implemented routes and limits.
