# Phase 2 — Pull request CI

**Status:** Implemented (workflow live; enable branch protection in GitHub settings)  
**Goal:** Every PR runs the **same** validation on shared runners. Required checks should block merge.

## Why this phase exists

Local pre-commit is fast but **bypassable** (`--no-verify`, missing install). CI answers: “Did this change pass the team’s bar on a clean machine?”

Diagram: [../diagrams/pre-commit-vs-ci.md](../diagrams/pre-commit-vs-ci.md).

## What we added

Workflow: [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml)

| Job | Runs |
| --- | --- |
| `backend` | `ruff check`, `ruff format --check`, `pytest` |
| `frontend` | `npm ci`, `npm run typecheck`, `npm run build` |
| `gitleaks` | Secret scan via `gitleaks/gitleaks-action` |

Triggers: `pull_request` and `push` to `main`.

## How to practice

1. Create a branch and open a PR to `main`.
2. Watch the Actions tab — all three jobs should run.
3. Break something on purpose (e.g. fail a pytest assertion), push, see CI red.
4. Fix it; CI green again.

### Enable branch protection (manual, once)

On GitHub: **Settings → Rules → Rulesets** (or **Branches → Branch protection**):

1. Target `main`
2. Require a pull request before merging
3. Require status checks to pass — add:
   - `Backend (ruff + pytest)`
   - `Frontend (typecheck + build)`
   - `Secrets (gitleaks)`
4. Do **not** allow bypassing for admins while you are learning (optional later)

Until this is on, CI is advisory only.

## Runners (concept)

| Type | Meaning |
| --- | --- |
| GitHub-hosted | Fresh VM per job (what this workflow uses) |
| Self-hosted | Your machines; more control, more ops burden |

## Checkpoint

- [x] `.github/workflows/ci.yml` exists
- [ ] A PR shows green checks on Actions
- [ ] A deliberately failing test turns CI red
- [ ] Branch protection requires the CI jobs

## Next

[Phase 3 — Build once, deploy many](./phase-3-build-once.md)
