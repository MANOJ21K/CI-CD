# Phase 2 — Pull request CI

**Status:** Scaffold (not implemented yet)  
**Goal:** Every PR runs the **same** validation on shared runners; required checks block merge.

## Learning objectives

- Write `.github/workflows/ci.yml` for backend + frontend
- Run ruff, pytest, frontend typecheck/build in CI
- Re-run GitLeaks in CI (cannot skip with `--no-verify`)
- Enable branch protection / rulesets with required checks
- Know hosted vs self-hosted runners

## Why it matters

Local hooks are bypassable. CI answers: “Did this change pass the team’s bar?”

## Planned checks

| Job | Commands (intent) |
| --- | --- |
| Backend | `ruff check`, `ruff format --check`, `pytest` |
| Frontend | `npm ci`, `npm run typecheck`, `npm run build` |
| Secrets | GitLeaks on the PR diff |

## Checkpoint (when implemented)

- [ ] Opening a PR runs CI
- [ ] A failing test blocks merge to `main`
- [ ] Branch protection requires those checks

## Next

[Phase 3 — Build once, deploy many](./phase-3-build-once.md)
