# CI/CD Chat — learn modern delivery by building it

A **curriculum + practice app** for mastering production CI/CD.  
Small FastAPI + React chat service. Large, careful docs. One phase at a time.

Aligned with [How Modern CI/CD Works in Production](https://www.youtube.com/watch?v=E3sJI0vLXyQ).

![Pipeline journey: laptop to production](docs/diagrams/images/pipeline-journey.jpg)

## Why this repo exists

Most “CI/CD repos” dump YAML. This one teaches the **problems** pipelines solve:

> Trust the change → build **one** artifact → know what’s inside → promote the same digest → release safely → observe → recover.

Tools will change. Those questions will not. Start with the [mental model](docs/01-mental-model.md).

## Who it’s for

- Engineers getting into CI/CD seriously (not just “green badge on PR”)
- Mentors who need a shared path for a team
- Anyone who wants a **go-to reference** while implementing delivery at work

## Curriculum map

| Phase | What you learn | Guide |
| --- | --- | --- |
| 0 | Practice app (API + UI + tests + Docker) | [Phase 0](docs/phases/phase-0-base-app.md) |
| 1 | Pre-commit orchestrator, ruff, GitLeaks | [Phase 1](docs/phases/phase-1-local-checks.md) |
| 2 | PR CI, required checks, runners | [Phase 2](docs/phases/phase-2-pr-ci.md) |
| 3 | Build once, registry, digests, OIDC | [Phase 3](docs/phases/phase-3-build-once.md) |
| 4 | Scan, SBOM, provenance | [Phase 4](docs/phases/phase-4-artifact-trust.md) |
| 5 | Staging GitOps, probes, promotion | [Phase 5](docs/phases/phase-5-staging-gitops.md) |
| 6 | Prod gates, rolling / blue-green / canary | [Phase 6](docs/phases/phase-6-production.md) |
| 7 | Observability, alerts, rollback | [Phase 7](docs/phases/phase-7-observe-recover.md) |
| 8 | IaC, policy, developer portal | [Phase 8](docs/phases/phase-8-platform.md) |

Progress checklist: **[LEARNING.md](LEARNING.md)**  
How to study: **[docs/00-how-to-use-this-repo.md](docs/00-how-to-use-this-repo.md)**

## Key ideas (visual)

**Pre-commit is an orchestrator** — you can attach N hooks (ruff, gitleaks, …):

![Pre-commit runs many hooks](docs/diagrams/images/precommit-orchestrator.jpg)

**Build once, deploy many** — promote the same digest; don’t rebuild for prod:

![Same digest promoted to staging and production](docs/diagrams/images/build-once-promote.jpg)

More diagrams (Mermaid, editable): [docs/diagrams/](docs/diagrams/).

## Quick start (the app)

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

### Frontend

```bash
cd frontend
npm install
npm run dev
```

UI: http://localhost:5173

### Hooks (Phase 1)

```bash
source backend/.venv/bin/activate
pip install pre-commit
brew install gitleaks
pre-commit install
pre-commit run --all-files
```

Hooks: backend `ruff` / `ruff-format`, frontend `typecheck`, `gitleaks`.  
CI (Phase 2): [`.github/workflows/ci.yml`](.github/workflows/ci.yml) on every PR.

### Docker Compose

```bash
docker compose up --build
```

- UI: http://localhost:8080  
- API: http://localhost:8000  

## Repo layout

```text
backend/           FastAPI practice service
frontend/          React + Vite UI
docs/              Curriculum, glossary, FAQ, diagrams
  diagrams/        Mermaid + hero images
  phases/          Phase 0–8 guides
LEARNING.md        Progress index
CONTRIBUTING.md    How to improve the resource
.pre-commit-config.yaml
docker-compose.yml
```

## Reference shelf

| Doc | Purpose |
| --- | --- |
| [Mental model](docs/01-mental-model.md) | Seven questions every pipeline answers |
| [Architecture](docs/02-architecture.md) | App + target delivery shape |
| [Glossary](docs/03-glossary.md) | Digest, SBOM, GitOps, … |
| [FAQ / gotchas](docs/04-faq-and-gotchas.md) | zsh `#`, disk space, allowlisted fake keys, … |
| [CONTRIBUTING](CONTRIBUTING.md) | Docs PRs welcome — especially “I got stuck here” |

## Design choices

- **Two services, two images** — realistic multi-artifact delivery
- **Docs-first curriculum** — scaffolds for later phases so the map is visible before you build them
- **Local hooks + future CI** — feel why `--no-verify` is not a security boundary

## License / credit

Practice curriculum built for learning in public. Concept narrative inspired by the video linked above — implement and extend it here with your own hands.
