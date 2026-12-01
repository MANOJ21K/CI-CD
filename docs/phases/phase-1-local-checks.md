# Phase 1 — Local developer checks

**Status:** Done (backend ruff + frontend typecheck + gitleaks)  
**Goal:** Catch formatting, lint, type, and secret mistakes **before** code leaves the laptop.

## Why this phase exists

From the production CI/CD story: stop obvious failures early — wrong format, bad lint, leaked keys — without waiting for a PR. Local checks are **helpful**, not sufficient. They can be misconfigured, missing, or skipped with `--no-verify`. CI remains the source of truth (Phase 2).

## Concepts

### Pre-commit = orchestrator

[pre-commit](https://pre-commit.com/) runs **N hooks** you declare in [`.pre-commit-config.yaml`](../../.pre-commit-config.yaml).

```mermaid
flowchart TB
  commit[git_commit] --> pc[pre-commit]
  pc --> ruff[ruff]
  pc --> fmt[ruff-format]
  pc --> gl[gitleaks-system]
  pc --> future[other_hooks]
```

| Hook | Job |
| --- | --- |
| `ruff` | Lint (+ `--fix`) on `backend/` |
| `ruff-format` | Format `backend/` |
| `frontend-typecheck` | `npm run typecheck` when `frontend/` TS changes |
| `gitleaks-system` | Scan staged diff for secrets |

Frontend hook requires `frontend/node_modules` (`cd frontend && npm install` once).

**GitLeaks is not pre-commit.** GitLeaks is a scanner; pre-commit is the runner that can invoke it.

Diagram: [../diagrams/pre-commit-vs-ci.md](../diagrams/pre-commit-vs-ci.md).

## Setup

```bash
cd backend
source .venv/bin/activate
pip install pre-commit
cd ..
brew install gitleaks    # once per machine — used by gitleaks-system
pre-commit install
pre-commit run --all-files
```

We use **`gitleaks-system`** (Homebrew binary) instead of compiling GitLeaks via Go inside pre-commit — avoids “no space left on device” on small disks.

## Prove it

### Formatting / lint

Edit a backend file with messy spacing, then:

```bash
git add backend/app/main.py
git commit -m "test: pre-commit should run"
```

Expect `ruff` / `ruff-format` Passed or Failed (auto-fix → re-stage → commit again).

### Secrets

Avoid AWS `*EXAMPLE*` keys (often allowlisted). Demo with a fake Slack-shaped token:

```bash
python3 - <<'PY'
open("leak-test.txt", "w").write(
    'slack_token = "xoxb-' + "1"*12 + "-" + "2"*13 + "-" + "AbCdEfGhIjKlMnOpQrStUvWx" + '"\n'
)
PY
git add leak-test.txt
git commit -m "test: gitleaks should block this"
```

Expect failure (`leaks found`). Clean up:

```bash
git restore --staged leak-test.txt
rm leak-test.txt
```

## Gotchas

- **zsh `#` comments** — see [../04-faq-and-gotchas.md](../04-faq-and-gotchas.md).
- **Hooks Skipped** — nothing staged matching the hook filter.
- **Bypass** — `--no-verify` exists; that’s a teaching moment for Phase 2.

## Checkpoint

- [x] `pre-commit install` wires `.git/hooks/pre-commit`
- [x] `pre-commit run --all-files` passes for configured hooks
- [x] GitLeaks blocks a staged fake secret
- [x] Frontend typecheck hook on `frontend/` TS changes

## Next

[Phase 2 — Pull request CI](./phase-2-pr-ci.md)
