import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.database import Base, get_db
from app.db.config import get_database_url
from app.main import app


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite+pysqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, _record):
        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(engine)
    test_sessions = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

    def override_get_db():
        session = test_sessions()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_get_db
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def test_local_sqlite_registration_report_and_private_aggregate(client):
    registration = client.post(
        "/api/auth/register",
        json={
            "full_name": "Asha Rao",
            "email": "asha@example.com",
            "password": "RainReady-2026!",
            "phone": None,
            "preferred_language": "en",
        },
    )
    assert registration.status_code == 201

    login = client.post(
        "/api/auth/login",
        json={"email": "ASHA@example.com", "password": "RainReady-2026!"},
    )
    assert login.status_code == 200
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    updated_profile = client.patch(
        "/api/profile",
        headers=headers,
        json={"preferred_language": "hi", "phone": "+91 9876543210"},
    )
    assert updated_profile.status_code == 200
    assert updated_profile.json()["preferred_language"] == "hi"
    location = client.post(
        "/api/profile/locations",
        headers=headers,
        json={
            "name": "Pune home",
            "state": "Demo State",
            "district": "Demo District",
            "latitude": 18.5204,
            "longitude": 73.8567,
        },
    )
    assert location.status_code == 201
    assert client.get("/api/profile/locations", headers=headers).json()[0]["id"] == location.json()["id"]
    duplicate = client.post(
        "/api/profile/locations",
        headers=headers,
        json={
            "name": "Pune home",
            "state": "Demo State",
            "district": "Demo District",
            "latitude": 18.5204,
            "longitude": 73.8567,
        },
    )
    assert duplicate.status_code == 409
    assert client.post(
        "/api/auth/register",
        json={
            "full_name": "Dev Patel",
            "email": "dev@example.com",
            "password": "RainReady-2027!",
            "preferred_language": "en",
        },
    ).status_code == 201
    second_login = client.post(
        "/api/auth/login",
        json={"email": "dev@example.com", "password": "RainReady-2027!"},
    )
    second_headers = {"Authorization": f"Bearer {second_login.json()['access_token']}"}
    assert client.get("/api/profile/locations", headers=second_headers).json() == []
    assert client.delete(
        f"/api/profile/locations/{location.json()['id']}",
        headers=second_headers,
    ).status_code == 404

    submitted = client.post(
        "/api/reports",
        headers=headers,
        json={
            "category": "urban_waterlogging",
            "description": "Water is accumulating outside the community clinic.",
            "state": "Demo State",
            "district": "Demo District",
            "city": "Pune",
            "latitude": 18.5204,
            "longitude": 73.8567,
            "severity": "moderate",
            "location_id": location.json()["id"],
        },
    )
    assert submitted.status_code == 201
    assert submitted.json()["status"] == "submitted"
    assert client.get("/api/reports", headers=headers).json()[0]["id"] == submitted.json()["id"]

    nearby = client.get(
        "/api/reports/public/nearby",
        params={"latitude": 18.52, "longitude": 73.856, "radius_km": 5},
    )
    assert nearby.status_code == 200
    assert nearby.json()["groups"][0]["report_count"] == 1
    assert "description" not in nearby.json()["groups"][0]

    assert client.delete(
        f"/api/profile/locations/{location.json()['id']}",
        headers=headers,
    ).status_code == 204
    changed = client.post(
        "/api/auth/change-password",
        headers=headers,
        json={
            "current_password": "RainReady-2026!",
            "new_password": "CloudReady-2028!",
        },
    )
    assert changed.status_code == 204
    assert client.get("/api/reports", headers=headers).status_code == 401
    assert client.post(
        "/api/auth/login",
        json={"email": "asha@example.com", "password": "RainReady-2026!"},
    ).status_code == 401
    new_login = client.post(
        "/api/auth/login",
        json={"email": "asha@example.com", "password": "CloudReady-2028!"},
    )
    assert new_login.status_code == 200
    assert client.post(
        "/api/auth/logout",
        headers={"Authorization": f"Bearer {new_login.json()['access_token']}"},
    ).status_code == 204


def test_database_defaults_to_sqlite_without_credentials(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "")
    monkeypatch.setenv("DB_USER", "")
    monkeypatch.setenv("DB_PASSWORD", "")
    assert get_database_url().get_backend_name() == "sqlite"


def test_database_health_reports_sqlite_without_postgis(monkeypatch):
    from app.api import database as database_api

    engine = create_engine("sqlite+pysqlite://")
    monkeypatch.setattr(database_api, "get_engine", lambda: engine)
    try:
        with TestClient(app) as test_client:
            response = test_client.get("/api/db/health")
        assert response.status_code == 200
        assert response.json() == {
            "status": "healthy",
            "database": "sqlite",
            "spatial_extension": "not used",
        }
    finally:
        engine.dispose()
