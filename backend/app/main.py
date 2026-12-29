allow_origins=[
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
],from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.locations import router as locations_router
from app.api.chat import router as chat_router
from app.api.database import router as database_router
from app.api.auth import router as auth_router
from app.api.profile import router as profile_router
from app.api.risk import router as risk_router
from app.api.weather import router as weather_router
from app.api.warnings import router as warnings_router
from app.api.reports import router as reports_router

app = FastAPI(
    title="WEW Kendra API",
    description="AI-powered Flood and Waterlogging Early Warning Platform",
    version="1.0.0"
)

# Frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://wew-kendra.onrender.com",
    ],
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


@app.get("/")
def home():
    return {
        "message": "Welcome to WEW Kendra!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "WEW Kendra"
    }
