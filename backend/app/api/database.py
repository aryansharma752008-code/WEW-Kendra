"""Database connectivity and PostGIS health checks."""

from fastapi import APIRouter, HTTPException
from sqlalchemy import text

from app.db.config import DatabaseConfigurationError
from app.db.database import get_engine


router = APIRouter(prefix="/api/db", tags=["database"])


@router.get("/health")
def database_health():
    try:
        engine = get_engine()
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            if engine.dialect.name == "sqlite":
                return {"status": "healthy", "database": "sqlite", "spatial_extension": "not used"}
            postgis_version = connection.execute(text("SELECT PostGIS_Version()")).scalar_one()
        return {"status": "healthy", "database": "postgresql", "postgis_version": postgis_version}
    except DatabaseConfigurationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception:
        raise HTTPException(status_code=503, detail="Database connection failed.")
