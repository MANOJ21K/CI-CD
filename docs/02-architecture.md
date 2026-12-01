# Architecture

## Application (today)

See [diagrams/app-architecture.md](./diagrams/app-architecture.md).

| Service | Stack | Port (dev) |
| --- | --- | --- |
| Backend | FastAPI + Uvicorn | `8000` |
| Frontend | React + Vite | `5173` (Compose UI via nginx `:8080`) |

Data is **in-memory** on purpose. Persistence arrives when the curriculum needs safe migrations.

## Delivery architecture (target end state)

```mermaid
flowchart TB
  dev[Developer] --> hooks[PreCommit]
  hooks --> pr[PR]
  pr --> ci[CI_Actions]
  ci --> main[Main]
  main --> build[BuildPushECR]
  build --> scan[Scan_SBOM_Provenance]
  scan --> gitops[GitDesiredState]
  gitops --> argo[ArgoCD]
  argo --> stg[Staging]
  stg --> gate[ProdGate]
  gate --> prod[ProductionRollout]
  prod --> obs[Metrics_Logs_Traces]
```

You will not stand all of this up on day one. Each [phase guide](./phases/) adds one slice.

## Why monorepo

One repo keeps:

- the app
- the curriculum
- future workflows and deploy manifests

together so learners never lose the thread between “code” and “pipeline.”
