from fastapi import FastAPI
import os
from pathlib import Path

from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.locations import router as locations_router
from app.api.chat import router as chat_router
from app.api.database import router as database_router
from app.api.auth import router as auth_router
from app.api.profile import router as profile_router
from app.api.risk import router as risk_router
from app.api.weather import router as weather_router
from app.api.warnings import router as warnings_router
from app.api.reports import router as reports_router
from app.api.scenarios import router as scenarios_router
from app.api.agents import router as agents_router
from app.api.workflows import router as workflows_router

app = FastAPI(
    title="WEW Kendra API",
    description="AI-powered Flood and Waterlogging Early Warning Platform",
    version="1.0.0"
)
FRONTEND_DIR = Path(__file__).resolve().parents[2] / "frontend"

# Frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:8000,http://127.0.0.1:8000,http://localhost:5173,http://127.0.0.1:5173",
    ).split(",") if origin.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(weather_router)
app.include_router(locations_router)
app.include_router(risk_router)
app.include_router(chat_router)
app.include_router(database_router)
app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(warnings_router)
app.include_router(reports_router)
app.include_router(scenarios_router)
app.include_router(agents_router)
app.include_router(workflows_router)


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "WEW Kendra"
    }


@app.get("/api/health")
def api_health_check():
    return {"status": "healthy", "data_mode": os.getenv("DATA_MODE", "demo"), "demo_data": True}


@app.get("/api/system/status")
def system_status():
    return {
        "status": "operational",
        "data_mode": os.getenv("DATA_MODE", "demo"),
        "weather_source": "local seeded synthetic dataset",
        "gemini_configured": bool(os.getenv("GEMINI_API_KEY")),
        "limitations": ["Environmental readings are synthetic demo data.", "No emergency service is connected."],
    }


@app.get("/api/maps/config")
def maps_config():
    api_key = os.getenv("GOOGLE_MAPS_API_KEY", "").strip()
    return {"configured": bool(api_key), "api_key": api_key or None}


if FRONTEND_DIR.is_dir():
    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")