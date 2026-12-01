# Diagram: App architecture (Phase 0)

The practice app is intentionally small: two deployable units, clear health surfaces.

```mermaid
flowchart LR
  browser[Browser] --> ui[ReactViteFrontend]
  ui -->|"REST /api/messages"| api[FastAPIBackend]
  ui -->|"dev proxy"| api
  api --> mem[InMemoryMessageStore]
  probe[K8sOrCompose] -->|"/healthz /readyz"| api
  prom[PrometheusLater] -->|"/metrics"| api
```

## Why this shape for learning CI/CD

- **Two images** → practice multi-artifact pipelines (backend + frontend).
- **Health + metrics endpoints** → probes, smoke tests, canary analysis later.
- **No database yet** → add Postgres when you practice expand/contract migrations (Phase 6).
- **Compose** → local “almost production” before Kubernetes.

## Key paths

| Path | Purpose |
| --- | --- |
| `GET /healthz` | Liveness |
| `GET /readyz` | Readiness |
| `GET /metrics` | Prometheus text format |
| `GET/POST /api/messages` | Chat API |
| `GET /api/info` | Version / environment badge |
