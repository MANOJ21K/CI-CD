# Phase 3 — Build once, deploy many

**Status:** Scaffold  
**Goal:** On merge to `main`, build **one** backend image and **one** frontend image; push to a registry; identify by digest.

## Learning objectives

- Release workflow on `main`
- Multi-stage Docker (already started) + BuildKit / dependency caching
- Tag with git SHA; **promote by digest**
- OIDC → Amazon ECR (short-lived creds, least privilege)

## Key diagram

[../diagrams/build-once-deploy-many.md](../diagrams/build-once-deploy-many.md)

## Checkpoint (when implemented)

- [ ] Two digests exist in a registry for a given commit
- [ ] You can explain tag vs digest without notes

## Next

[Phase 4 — Artifact trust](./phase-4-artifact-trust.md)
