# CI/CD Chat

Full-stack practice app for mastering modern CI/CD — FastAPI backend + React (Vite) frontend — following the delivery path in [this walkthrough](https://www.youtube.com/watch?v=E3sJI0vLXyQ).

The product is intentionally small so the focus stays on the pipeline: local checks → PR CI → container artifacts → registry/security → GitOps → staged promotion → rollout strategies → observability → rollback.

## Stack (Phase 0)

| Layer | Tech | Why |
| --- | --- | --- |
| Backend | FastAPI + Uvicorn | Clear API surface, easy health/metrics, great test story |
| Frontend | React + Vite + TypeScript | Separate deployable UI for multi-service CI/CD |
| Data | In-memory store | Zero infra to start; Postgres arrives in a later phase |
| Containers | Multi-stage Dockerfiles + Compose | Build once, run locally like production-ish |

## Quick start (local dev)

### 1. Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API docs: [http://localhost:8000/docs](http://localhost:8000/docs)

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

UI: [http://localhost:5173](http://localhost:5173)  
Vite proxies `/api`, `/healthz`, `/readyz`, and `/metrics` to the backend.

### Useful commands

```bash
# backend
cd backend && pytest
cd backend && ruff check .

# frontend
cd frontend && npm run typecheck
cd frontend && npm run build
```

Copy env defaults if useful: `cp .env.example .env`


### Docker Compose

```bash
docker compose up --build
```

- Frontend: [http://localhost:8080](http://localhost:8080)
- Backend: [http://localhost:8000](http://localhost:8000)

## Repo layout

```text
backend/           # FastAPI service
  app/             # application code
  tests/           # pytest suites
  Dockerfile
frontend/          # React + Vite UI
  src/
  Dockerfile
  nginx.conf       # serves UI + proxies API in Compose
docker-compose.yml
LEARNING.md        # step-by-step CI/CD roadmap (video-aligned)
```

## Endpoints worth knowing later

| Path | Use |
| --- | --- |
| `GET /healthz` | Kubernetes liveness |
| `GET /readyz` | Kubernetes readiness |
| `GET /metrics` | Prometheus scrape |
| `GET/POST /api/messages` | Chat API |
| `GET /api/info` | Environment / version badge |

## Learning path

Work through [LEARNING.md](./LEARNING.md) in order. Each phase adds one production concern on top of this same app.

## Phase 1 — Pre-commit (local checks)

Install once per clone:

```bash
source backend/.venv/bin/activate
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

Hooks (see [`.pre-commit-config.yaml`](./.pre-commit-config.yaml)):

- `ruff` (lint + `--fix`) on `backend/`
- `ruff-format` on `backend/`
- `gitleaks-system` — scans staged changes for secrets (`brew install gitleaks` once)

Full Phase 1 notes (including the zsh `#` gotcha): [LEARNING.md](./LEARNING.md#phase-1--local-developer-checks-in-progress).

## Design choices

- **Two services, two images** — mirrors real multi-artifact delivery
- **No database yet** — expand/contract migrations come when you practice safe production deploys
- **CI workflows next** — GitHub Actions land in Phase 2 so you feel the gap local hooks alone leave
