# Architecture notes

## Request and workflow overview

```mermaid
flowchart TD
  UI[Static dashboard] --> HTTP[FastAPI routes]
  HTTP --> Catalog[Local synthetic location catalog]
  HTTP --> Weather[Scenario weather generator]
  Weather --> Risk[Deterministic hazard/exposure/vulnerability engine]
  HTTP --> Simulation[Simulation API]
  HTTP --> Supervisor[LangGraph supervisor]
  Supervisor --> WeatherAgent[Weather Agent]
  Supervisor --> FloodAgent[Flood Prediction Agent]
  Supervisor --> RouteAgent[Safe Route Agent]
  Supervisor --> MedicalAgent[Medical Help Agent]
  Supervisor --> OtherAgents[Other independent agents]
  WeatherAgent --> Aggregate[Validated structured aggregation]
  FloodAgent --> Aggregate
  RouteAgent --> Aggregate
  MedicalAgent --> Aggregate
  OtherAgents --> Aggregate
  Aggregate --> Log[(SQLite redacted execution metadata)]
```

Agent outputs are structured demonstration results; no model chain-of-thought is exposed. Sensitive inputs/results are not written into the local execution log.

## Database snapshot (partial)

The current SQLAlchemy/PostGIS models cover users, auth sessions, saved locations, citizen reports, and monitoring stations only. Other product tables such as notifications, simulations, rescue requests, approvals, and knowledge chunks are not present. Existing migrations require PostgreSQL/PostGIS.

```mermaid
erDiagram
  USERS ||--o{ AUTH_SESSIONS : owns
  USERS ||--o{ LOCATIONS : saves
  USERS ||--o{ CITIZEN_REPORTS : submits
  LOCATIONS o|--o{ CITIZEN_REPORTS : associates
  USERS {
    int id PK
    string email UK
    string password_hash
    string account_status
  }
  AUTH_SESSIONS {
    int id PK
    int user_id FK
    string token_hash UK
    datetime expires_at
    datetime revoked_at
  }
  LOCATIONS {
    int id PK
    int user_id FK
    string name
    decimal latitude
    decimal longitude
  }
  CITIZEN_REPORTS {
    int id PK
    int user_id FK
    int location_id FK
    string category
    string status
    decimal latitude
    decimal longitude
  }
```
