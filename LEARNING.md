# CI/CD Learning Roadmap

Aligned with [How Modern CI/CD Works in Production](https://www.youtube.com/watch?v=E3sJI0vLXyQ).

Use this repo as the constant. Each phase adds pipeline capability around the same FastAPI + React chat app. Prefer **understanding why** before copying YAML.

---

## Phase 0 — Base application (done)

- [x] FastAPI backend with messages API
- [x] React (Vite) frontend
- [x] Health / readiness / metrics endpoints
- [x] Backend tests (`pytest`) + frontend typecheck/build
- [x] Multi-stage Dockerfiles + Compose

**Checkpoint:** `pytest` passes; UI talks to API locally; `docker compose up --build` works.

---

## Phase 1 — Local developer checks (in progress)

Catch mistakes before code leaves the laptop.

| Topic | Status |
| --- | --- |
| `pre-commit` + git hook install | Done |
| Backend lint/format on commit (`ruff`, `ruff-format`) | Done |
| Secret scanning (GitLeaks) via pre-commit | Done |
| Frontend lint/typecheck hook | Not yet |

**Remember:** local hooks help, but they can be bypassed — CI remains the source of truth.

**Pre-commit vs GitLeaks:** pre-commit is the runner; GitLeaks is one check it can run (alongside ruff). Same scanner should also run later in CI so `--no-verify` cannot skip it.

### What we set up

Config file: [`.pre-commit-config.yaml`](./.pre-commit-config.yaml)

- `ruff` with `--fix` on `backend/`
- `ruff-format` on `backend/`
- `gitleaks-system` on staged changes (uses Homebrew `gitleaks` binary)

Install the scanner once on your machine:

```bash
brew install gitleaks
```

We use the `gitleaks-system` hook (not the default Go-built one) so pre-commit does not compile GitLeaks from source.

### Steps (reproduce / teach someone else)

1. Activate the backend venv and install the tool:

```bash
cd backend
source .venv/bin/activate
pip install pre-commit
cd ..
```

2. Install the git hook (once per clone):

```bash
pre-commit install
```

3. Run against the whole repo (first run downloads hook envs):

```bash
pre-commit run --all-files
```

If formatters rewrite files, the run **Fails** once. That is expected. Stage the fixes and run again.

4. Prove commits are gated (no `#` comments in the shell commands):

```bash
git add backend/app/some_file.py
git commit -m "test: pre-commit should run"
```

You should see `ruff` / `ruff-format` / `gitleaks` **Passed** or **Failed**.

5. Prove GitLeaks blocks a fake secret, then delete the file.

Avoid AWS `*EXAMPLE*` sample keys — GitLeaks often allowlists those. Create a Slack-bot-shaped token in a temp file (do not paste real secrets):

```bash
python3 - <<'PY'
open("leak-test.txt", "w").write(
    'slack_token = "xoxb-' + "1"*12 + "-" + "2"*13 + "-" + "AbCdEfGhIjKlMnOpQrStUvWx" + '"\n'
)
PY
git add leak-test.txt
git commit -m "test: gitleaks should block this"
```

Expect the commit to **fail** with a gitleaks finding (`leaks found`, rule like `slack-bot-token`). Clean up:

```bash
git restore --staged leak-test.txt
rm leak-test.txt
```

### zsh gotcha

In interactive zsh, `#` is often **not** a comment. Do not paste:

```bash
git add backend/app/main.py   # or whichever file
```

Git may treat `#` as a path (`pathspec '#' did not match`) → nothing staged → hooks **Skipped** → you see no useful output.

### Checkpoint

- [x] `pre-commit install` creates `.git/hooks/pre-commit`
- [x] `pre-commit run --all-files` passes for backend ruff hooks
- [x] GitLeaks blocks a staged fake secret
- [ ] Frontend hooks added

---

## Phase 2 — Pull request CI

Same validation for every developer.

| Topic | Practice here |
| --- | --- |
| GitHub Actions on PR | `.github/workflows/ci.yml` |
| Backend jobs | ruff + pytest |
| Frontend jobs | lint + typecheck + build |
| Dependency / secret checks | pip/npm audit, GitLeaks in CI |
| Branch protection | Required checks + reviewer approval |
| Runners | Understand hosted vs self-hosted |

**Checkpoint:** a failing test blocks merge on `main`.

---

## Phase 3 — Build once, deploy many

After merge to `main`, produce **one artifact per service**.

| Topic | Practice here |
| --- | --- |
| Release workflow | Build `backend` + `frontend` images on `main` |
| Multi-stage Docker | Already started in both Dockerfiles |
| Caching | Actions cache + BuildKit cache |
| Image tags vs digests | Tag with git SHA; promote by digest |
| OIDC → Amazon ECR | Temporary credentials, least privilege |

**Checkpoint:** digests exist in a registry; staging points at those digests.

---

## Phase 4 — Artifact trust

| Topic | Practice here |
| --- | --- |
| Vulnerability scan | Trivy on both images |
| SBOM | Syft / Trivy SBOM attach |
| Provenance / attestations | GitHub artifact attestations + verify on consume |

**Questions this phase answers:** Which exact image? What is inside it? Where did it come from?

---

## Phase 5 — Staging via GitOps

| Topic | Practice here |
| --- | --- |
| Environments | Same images, different config/secrets |
| Desired state in Git | `deploy/staging` manifests |
| Argo CD reconcile | Sync staging to digests |
| Probes | Wire `/healthz` + `/readyz` |
| Post-deploy verification | Smoke tests; later Playwright e2e |

**Principle:** do not rebuild for production — **promote** the staging-tested digests.

---

## Phase 6 — Production gate + safe deploys

| Topic | Practice here |
| --- | --- |
| Continuous delivery vs deployment | Manual approval vs auto-promote |
| Expand/contract DB changes | Introduce Postgres + migrations |
| Rolling updates | Default Kubernetes Deployment |
| Blue-green | Parallel environments + traffic switch |
| Canary | Argo Rollouts + weighted traffic |
| Feature flags | Deploy code ≠ release behavior |

---

## Phase 7 — Observe, alert, recover

| Topic | Practice here |
| --- | --- |
| Metrics / logs / traces | Prometheus + OpenTelemetry |
| Alerting | Actionable rules |
| Rollback | Revert desired digests in Git; abort canary |
| Incident → commit | Trace alert → digest → SHA |

---

## Phase 8 — Platform controls (optional stretch)

| Topic | Practice here |
| --- | --- |
| Infrastructure as Code | Terraform / OpenTofu |
| Policy as code | Kyverno |
| Developer portal | Backstage catalog entry |

---

## How to work with this mentor session

1. Finish the current phase checkpoint.
2. Ask to implement the **next phase only**.
3. Break things on purpose (fail a test, inject a fake secret, bad image tag) and watch the gate catch it.
4. Keep notes in this file — check boxes as you complete them.

## Core questions

1. Can we trust the change?
2. Did we build the exact artifact once?
3. Do we know what is inside it and where it came from?
4. Can we move that same artifact through environments without rebuilding?
5. Can we release without exposing everyone to unnecessary risk?
6. Can we see what production is doing?
7. If wrong, can we recover safely?
