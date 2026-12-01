# Diagram: Local → production

Same chat app, increasing trust and control as the change moves right.

```mermaid
flowchart TB
  subgraph local [Local]
    code[EditCode]
    hooks[PreCommit_ruff_gitleaks]
    code --> hooks
  end

  subgraph github [GitHub]
    pr[OpenPR]
    actions[CI_lint_test_scan]
    protect[BranchProtection]
    pr --> actions --> protect
  end

  subgraph artifacts [Artifacts]
    images[DockerImages]
    digest[ImmutableDigest]
    images --> digest
  end

  subgraph runtime [Runtime]
    stg[Staging_K8s]
    prod[Production_K8s]
    stg --> prod
  end

  hooks --> pr
  protect --> images
  digest --> stg
```

## Practice vehicle in this repo

| Piece | Role |
| --- | --- |
| `backend/` | FastAPI API — one container image |
| `frontend/` | React UI — second container image |
| `/healthz`, `/readyz` | Later: Kubernetes probes |
| `/metrics` | Later: Prometheus / canary analysis |

You learn CI/CD **on** this app; you do not rebuild a new demo for every phase.
