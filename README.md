# WEW Kendra

A responsive citizen-assistance website prototype for flood preparedness. It runs without a frontend build step or package installation.

## Access locally

### Frontend

1. Open a terminal in `frontend`.
2. Run `python -m http.server 8000`.
3. Visit **http://localhost:8000**.

### Backend health API

The FastAPI source now lives in `backend/app/`; the existing virtual environment is preserved in `backend/venv`:

```powershell
cd backend
& .\venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

Check **http://localhost:8001/health** for the service status.

The backend dependencies for this phase are pinned in `backend/requirements.txt`. The safe configuration template is `backend/.env.example`; it contains no real credentials. Phase 1 only organizes the backend and keeps the existing `/` and `/health` endpoints. External environmental APIs, Gemini, database storage, and frontend API wiring are intentionally deferred.

## Phase 2 weather API

Install the backend dependencies into the existing virtual environment:

```powershell
cd backend
& .\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the backend on port 8001:

```powershell
& .\venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

Test the health endpoint:

```powershell
Invoke-WebRequest http://127.0.0.1:8001/health -UseBasicParsing
```

Test the Open-Meteo weather endpoint with Agra coordinates:

```powershell
Invoke-WebRequest "http://127.0.0.1:8001/api/weather?latitude=27.1767&longitude=78.0081" -UseBasicParsing
```

Invalid coordinates are rejected with HTTP 422. Open-Meteo timeouts, external failures, and invalid responses are returned as HTTP 504 or 502 errors; the service does not fabricate weather readings. Weather data is supplied by Open-Meteo and is not claimed to be official IMD observation data.

## Phase 6 rainfall risk baseline

The backend exposes a transparent, rainfall-only prototype assessment:

```text
GET /api/risk/assessment?latitude=27.1767&longitude=78.0081
```

The endpoint reuses the existing Open-Meteo weather service and calculates available 1-hour, 3-hour, 6-hour, and 24-hour rainfall accumulation, maximum hourly rainfall, consecutive rainy hours, and a first-half versus second-half rainfall trend. It returns `risk_category`, `risk_score`, contributing factors, citizen precautions, freshness, source metadata, and limitations.

Risk categories are provisional prototype classifications, not CWC or IMD warning thresholds:

- `Low`: score 0–24
- `Moderate`: score 25–49
- `High`: score 50–74
- `Very High`: score 75–100

The score is based on provisional thresholds for rainfall rate, accumulation, and consecutive rainy hours, with a small increasing-trend adjustment. Stale, malformed, missing, or insufficient weather data returns `risk_category: insufficient_data`; the engine never substitutes demo readings. This is not a flood prediction and does not include drainage capacity, terrain, river levels, soil conditions, or local vulnerability.

## Phase 7 Gemini assistant

The backend exposes a Gemini-powered assistant at:

```text
POST /api/chat
```

Install backend dependencies with:

```powershell
cd backend
& .\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create `backend/.env` locally from [backend/.env.example](./backend/.env.example), then set:

```text
GEMINI_API_KEY=your_real_google_ai_studio_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

The API key is server-side only and is excluded by `.gitignore`. The assistant uses Google's official `google-genai` SDK and the Interactions API with backend-controlled system instructions. Weather questions retrieve the existing weather service response and rainfall questions also retrieve the existing Phase 6 risk assessment; no weather or risk values are fabricated. Conversation history is limited to ten validated user/assistant turns and is treated as untrusted content.

If `GEMINI_API_KEY` is missing, the endpoint returns HTTP 503. Provider authentication errors, rate limits, timeouts, unavailable services, and empty responses return explicit errors without fake fallback replies. The live Gemini call must be verified separately after a real key is configured; unit tests use mocked Gemini responses and do not consume API quota.

## Phase 3 India location search

Search Indian cities, towns, districts, and other locations through the Open-Meteo Geocoding API:

```powershell
Invoke-WebRequest "http://127.0.0.1:8001/api/locations/search?query=Agra&language=en&limit=10" -UseBasicParsing
```

The response contains the normalized location name, state/admin1, district/admin2 when available, country, country code, latitude, longitude, timezone, location ID when provided, the search query, and Open-Meteo data-source metadata. Only upstream results with country code `IN` and valid finite coordinates are returned. If there are no matching Indian locations, `results` is an empty array.

Hindi results can be requested with `language=hi`. The supported limit is 1 through 20; the default is 10. Empty or one-character queries return HTTP 422. Upstream timeout, network, HTTP, or malformed-response failures return HTTP 504 or 502 and do not create fallback locations.

List the official India state and Union Territory catalog:

```powershell
Invoke-WebRequest "http://127.0.0.1:8001/api/locations/states" -UseBasicParsing
```

The states endpoint returns exactly 28 entries under `states` and exactly 8 entries under `union_territories`, with each group explicitly typed. Location data is attributed to the [Open-Meteo Geocoding API](https://geocoding-api.open-meteo.com/v1/search). This endpoint provides geographic search results; it does not claim that every location has live weather or flood observations.

The interface uses real OpenStreetMap geography for its basemap. Weather values, risk indicators, agent responses, reports, notifications, and operational statistics are illustrative demo data. Demo interactions (profile preferences, city locations, reports, notification history, search routing, and admin updates) are stored in the browser's local storage; the frontend does not yet call the backend, and no live sensor feed, AI model, or emergency-service integration is connected. Photo/video input only records filenames in the local demo report and does not upload media. Do not rely on this prototype for emergency decisions; check official local advisories and contact emergency services when needed.

## Phase 9 PostgreSQL/PostGIS database

Phase 9 adds SQLAlchemy 2.x, GeoAlchemy2, Alembic, and psycopg database infrastructure. Configure the local backend environment without sharing credentials in chat:

```text
DATABASE_URL=postgresql+psycopg://wew_kendra:YOUR_PASSWORD@127.0.0.1:5432/wew_kendra
```

Or set `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, and `DB_PASSWORD` in `backend/.env`. The application never returns the database URL or password. Run migrations from the backend directory:

```powershell
& .\venv\Scripts\alembic.exe upgrade head
```

The database health endpoint is `GET /api/db/health`. It verifies PostgreSQL connectivity and `PostGIS_Version()` without exposing credentials. The initial migration creates `users`, `locations`, `citizen_reports`, and `monitoring_stations`, including geographic `POINT` columns with SRID 4326 and GiST spatial indexes.
