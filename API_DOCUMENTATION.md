# WEW Kendra API notes

FastAPI Swagger UI: `/docs`. The API serves the static frontend at `/` and is configured for local synthetic data by default. All scenario weather and risk results must be treated as hypothetical demo output.

## System and local catalog

| Method | Path | Purpose |
|---|---|---|
| GET | `/health`, `/api/health` | Health status |
| GET | `/api/system/status` | Data mode and provider configuration status |
| GET | `/api/maps/config` | Restricted browser Google Maps API key configuration; the key must be HTTP-referrer restricted |
| GET | `/api/locations/states` | 28 states and 8 union territories |
| GET | `/api/locations/cities` | Bundled synthetic city catalog |
| GET | `/api/locations/search?query=Agra&limit=10` | Local case-insensitive search |
| GET | `/api/locations/districts?state=Uttar%20Pradesh` | District names represented in the bundled demo catalog |

## Weather, risk, scenarios, and simulation

`GET /api/weather?latitude=28.6&longitude=77.2&scenario=heavy-rainfall` returns current, hourly, daily and synthetic environment data. Supported scenarios are returned by `GET /api/scenarios`; `GET /api/scenarios/{scenario_id}` returns one scenario. `POST /api/scenarios/select` accepts:

```json
{"location_id":"delhi","scenario":"heavy-rainfall"}
```

`GET /api/risk/assessment?latitude=28.6&longitude=77.2` returns the combined synthetic scores and the separate rainfall-only analysis. `POST /api/simulation/run` accepts a location/scenario plus optional bounded overrides such as `drainage_blockage` (0–1) and returns hypothetical calculated risk. `POST /api/simulation/compare` accepts a JSON array containing exactly two simulation inputs.

`POST /api/routes/plan` accepts a catalog `location_id`, `scenario`, `destination: "shelter"`, and `preference: "shortest" | "lower-risk"`. It runs Dijkstra over the small synthetic demonstration road graph and returns alternative routes when paths differ; it is not street navigation.

`GET /api/warnings/assessment?latitude=...&longitude=...&scenario=...` returns scenario-derived demo warnings and a rainfall-only analysis. These are not official alerts.

## Independent agents

- `GET /api/agents` — each specialist's description, input JSON Schema, tools, Gemini configuration status/model (never the key), status, and redacted local execution counts.
- `GET /api/agents/{agent_id}` — details.
- `GET /api/agents/{agent_id}/status` — status and counts.
- `GET /api/agents/{agent_id}/history?limit=20` — recent redacted execution metadata.
- `POST /api/agents/{agent_id}/run` — validates and executes only the selected module; no other specialist is invoked. When `GEMINI_API_KEY` is configured, that specialist adds its own schema-constrained Gemini interpretation to the deterministic tool result. Without a key, text agents explicitly report local-specialist mode. Configured provider failures return an error rather than a local success-shaped result.

The dashboard's **AI Agents & Command Center** exposes a separate editable JSON input, run button, result, and history for each agent. Inputs are validated against that module's own Pydantic contract. Each Gemini system instruction is specific to the agent; numeric weather, risk, and route tools remain authoritative. A failed or unavailable agent returns an explicit error and is not reported as successful.
When Gemini is configured, the workflow Assistant selects specialist IDs from a strict allow-list; explicit `requested_agents` supplied by the caller take precedence. Without a Gemini key, deterministic intent routing selects the specialists.

Use the per-agent schema in Swagger or the `input_schema` returned by `GET /api/agents`. Example:

```json
{"location_id":"delhi","scenario":"heavy-rainfall"}
```

for `weather`, `flood-prediction`, or `risk-assessment`. The `vision` agent accepts JPEG, PNG, or WebP up to 5 MiB from its dashboard image picker and uses Gemini multimodal analysis when configured. Images are processed for the request and are not written to the app database. Without Gemini configuration, Vision returns an explicit unavailable error.

## Multi-agent workflow

- `POST /api/workflows/run` — executes a one-pass LangGraph workflow; at most five requested specialists, each with its own Gemini instruction when configured; 80-second overall timeout.
- `GET /api/workflows?limit=50` — redacted workflow history.
- `GET /api/workflows/{workflow_id}` — one persisted metadata record.
- `POST /api/workflows/{workflow_id}/cancel` — returns `409` because the current workflow finishes synchronously and cannot be cancelled after completion.

Example:

```json
{
  "message":"Assess rainfall and flood risk",
  "location_id":"delhi",
  "scenario":"heavy-rainfall",
  "language":"en"
}
```

Workflows never dispatch responders, publish public alerts, or perform consequential citizen-data updates.

## Existing configured integrations

`POST /api/chat` uses the server-side Gemini integration and returns explicit provider errors if the key/model/service is unavailable. Configure `GEMINI_API_KEY` and `GEMINI_MODEL` in `backend/.env`; never send the key from the browser or commit it.

Local setup initializes SQLite for `/api/auth/*`, `/api/profile`, `/api/profile/locations`, and `/api/reports`; PostgreSQL/PostGIS remains an optional production backend. Password changes revoke all active sessions. `/api/reports/public/nearby` returns counts grouped into approximate coordinate cells and never includes report descriptions or identities. `/api/db/health` reports the configured database backend.

Report image upload, administrator report review/status changes, durable notifications, emergency request persistence/dispatch, and the remaining analytics API families from the larger product specification are not currently present.
