# FAQ and gotchas

Real issues from building this curriculum — so the next learner spends less time stuck.

## Pre-commit / Git

### Why did hooks say “no files to check” / Skipped?

Nothing was staged, or the hook’s `files:` regex didn’t match. Confirm with `git status` and `git diff --cached`.

### `pathspec '#' did not match any files` (zsh)

In interactive **zsh**, `#` is often **not** a comment. This:

```bash
git add backend/app/main.py   # note
```

can pass `#` to git as a path. Write comments on their own lines, or enable `setopt interactivecomments`.

### Pre-commit Failed but “only” reformatted files

Expected. Formatters modify files → hook fails once → `git add` the fixes → commit again.

### Can someone skip hooks?

Yes: `git commit --no-verify`. That is why Phase 2 CI + branch protection matter.

## GitLeaks

### Fake AWS `EXAMPLE` keys didn’t fail

GitLeaks allowlists many documentation examples. Use a non-allowlisted shape (e.g. Slack bot token pattern) for demos — never a real secret.

### `gitleaks-system` vs `gitleaks`

- Default `gitleaks` hook compiles via Go (needs disk + time).
- `gitleaks-system` uses a binary on your `PATH` (`brew install gitleaks`). Prefer this on laptops with limited disk.

### Disk full while installing the Go hook

Compiling GitLeaks from source fills `/tmp` and caches. Install the brew binary and use `gitleaks-system`.

## Frontend pre-commit

### `frontend typecheck` fails with missing `tsc` / modules

Run `cd frontend && npm install` once. The local hook shells into `frontend/` and needs `node_modules`.

## CI

### Actions are green but I can still merge with failures

CI alone does not block merge. Turn on **branch protection / rulesets** and require the job names from [phase-2-pr-ci.md](./phases/phase-2-pr-ci.md).

## App / Docker

### Frontend can’t reach API in dev

Run backend on `:8000`. Vite proxies `/api`, `/healthz`, `/readyz`, `/metrics` — see `frontend/vite.config.ts`.

### Why two Dockerfiles?

Two deployable units → two images → realistic multi-artifact CI/CD later.

## Learning process

### Should I finish every phase before using this at work?

No. Phases 1–2 already improve day-to-day quality. Later phases deepen production practice.

### Where do I ask questions / fix docs?

Open an issue or PR — see [CONTRIBUTING.md](../CONTRIBUTING.md).
