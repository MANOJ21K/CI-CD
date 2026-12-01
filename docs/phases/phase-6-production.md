# Phase 6 — Production gate and safe deploys

**Status:** Scaffold  
**Goal:** Control how a validated release reaches users.

## Learning objectives

- Continuous delivery vs continuous deployment
- Expand/contract DB migrations (when Postgres is introduced)
- Rolling, blue-green, and canary strategies
- Feature flags: deploy ≠ release

## Checkpoint (when implemented)

- [ ] Production gate is explicit (human or policy)
- [ ] You can describe blast radius for rolling vs canary
- [ ] Migrations remain backward compatible during rollout

## Next

[Phase 7 — Observe, alert, recover](./phase-7-observe-recover.md)
