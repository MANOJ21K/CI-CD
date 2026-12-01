# Phase 5 — Staging via GitOps

**Status:** Scaffold  
**Goal:** Deploy the **same digests** to staging from desired state in Git; verify with probes and tests.

## Learning objectives

- Record desired image digests in Git
- Argo CD (or similar) reconciles the cluster
- Wire `/healthz` and `/readyz`
- Smoke / later e2e tests against staging

## Principle

Do not rebuild for production. **Promote** the staging-tested digests.

## Checkpoint (when implemented)

- [ ] Staging runs digests produced in Phase 3
- [ ] Out-of-sync desired state is visible and reconcilable
- [ ] Post-deploy verification exists beyond “pod Running”

## Next

[Phase 6 — Production gate and safe deploys](./phase-6-production.md)
