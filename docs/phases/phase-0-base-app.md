# Phase 0 — Base application

**Status:** Done in this repo  
**Goal:** A small full-stack app you can run, test, and containerize — the constant for every later phase.

## Why this phase exists

You cannot learn “build once, deploy many” without something to build. The chat app is deliberately boring as a product so your attention stays on the pipeline.

## What you have

| Piece | Path | Why it matters later |
| --- | --- | --- |
| FastAPI API | `backend/app/` | Image #1; health + metrics for K8s / Prometheus |
| React UI | `frontend/src/` | Image #2; e2e target later |
| Pytest | `backend/tests/` | Required CI check |
| Dockerfiles | `backend/Dockerfile`, `frontend/Dockerfile` | Multi-stage “build once” practice |
| Compose | `docker-compose.yml` | Local multi-service run |

Architecture diagram: [../diagrams/app-architecture.md](../diagrams/app-architecture.md).

## Run locally

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

- API docs: http://127.0.0.1:8000/docs  
- Health: http://127.0.0.1:8000/healthz  

### Frontend

```bash
cd frontend
npm install
npm run dev
```

UI: http://127.0.0.1:5173  

### Tests

```bash
cd backend && source .venv/bin/activate && pytest
```

### Compose

```bash
docker compose up --build
```

- UI: http://localhost:8080  
- API: http://localhost:8000  

## Checkpoint

- [ ] `pytest` passes
- [ ] UI can send/list messages against the API
- [ ] `docker compose up --build` serves the stack

## Next

[Phase 1 — Local developer checks](./phase-1-local-checks.md)
