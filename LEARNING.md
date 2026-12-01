# CI/CD Learning Roadmap

Curriculum index for this repo. Deep guides live under [`docs/`](./docs/). Prefer **understanding why** before copying YAML.

Companion narrative: [How Modern CI/CD Works in Production](https://www.youtube.com/watch?v=E3sJI0vLXyQ).

---

## Start here

1. [How to use this repo](./docs/00-how-to-use-this-repo.md)
2. [Mental model (7 questions)](./docs/01-mental-model.md)
3. [Architecture](./docs/02-architecture.md)
4. [Diagrams](./docs/diagrams/pipeline-overview.md)

---

## Progress

| Phase | Guide | Status |
| --- | --- | --- |
| 0 Base app | [phase-0-base-app.md](./docs/phases/phase-0-base-app.md) | Done |
| 1 Local checks | [phase-1-local-checks.md](./docs/phases/phase-1-local-checks.md) | Done |
| 2 PR CI | [phase-2-pr-ci.md](./docs/phases/phase-2-pr-ci.md) | Workflow done — enable branch protection |
| 3 Build once | [phase-3-build-once.md](./docs/phases/phase-3-build-once.md) | Scaffold |
| 4 Artifact trust | [phase-4-artifact-trust.md](./docs/phases/phase-4-artifact-trust.md) | Scaffold |
| 5 Staging GitOps | [phase-5-staging-gitops.md](./docs/phases/phase-5-staging-gitops.md) | Scaffold |
| 6 Production | [phase-6-production.md](./docs/phases/phase-6-production.md) | Scaffold |
| 7 Observe / recover | [phase-7-observe-recover.md](./docs/phases/phase-7-observe-recover.md) | Scaffold |
| 8 Platform | [phase-8-platform.md](./docs/phases/phase-8-platform.md) | Scaffold |

---

## Phase 0 — Base application

- [x] FastAPI + React chat app
- [x] Health / readiness / metrics
- [x] Pytest + Dockerfiles + Compose

---

## Phase 1 — Local developer checks

- [x] pre-commit orchestrator
- [x] ruff + ruff-format (`backend/`)
- [x] frontend-typecheck (`frontend/`)
- [x] gitleaks-system

---

## Phase 2 — Pull request CI

- [x] `.github/workflows/ci.yml` (backend + frontend + gitleaks)
- [ ] Branch protection requires those checks
- [ ] Practice: red PR → fix → green PR

---

## Reference

| Doc | Use when |
| --- | --- |
| [Glossary](./docs/03-glossary.md) | Term looks unfamiliar |
| [FAQ / gotchas](./docs/04-faq-and-gotchas.md) | Something weird happened |
| [CONTRIBUTING](./CONTRIBUTING.md) | Improve the curriculum |

## Core questions

1. Can we trust the change?
2. Did we build the exact artifact once?
3. Do we know what is inside it and where it came from?
4. Can we move that same artifact through environments without rebuilding?
5. Can we release without exposing everyone to unnecessary risk?
6. Can we see what production is doing?
7. If wrong, can we recover safely?
