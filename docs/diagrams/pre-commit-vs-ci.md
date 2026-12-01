# Diagram: Pre-commit vs CI

Pre-commit is fast feedback on your laptop. CI is the shared source of truth.

```mermaid
flowchart TB
  subgraph laptop [DeveloperLaptop]
    orch[PreCommit_orchestrator]
    ruff[Ruff_lint_format]
    gl[GitLeaks_secrets]
    more[MoreHooks_N]
    orch --> ruff
    orch --> gl
    orch --> more
  end

  subgraph shared [SharedGate]
    pr[PullRequest]
    gha[GitHubActions]
    bp[RequiredChecks]
    pr --> gha --> bp
  end

  orch -->|"commit succeeds"| pr
  orch -.->|"can be bypassed with --no-verify"| pr
  gha -->|"cannot be skipped by one developer"| bp
```

## Mental model

| | Pre-commit | CI (Phase 2+) |
| --- | --- | --- |
| Where | Laptop | Shared runners |
| Who controls config | Repo + local install | Repo workflow files |
| Bypassable? | Yes (`--no-verify`, missing install) | No (if branch protection requires checks) |
| Role | Fast feedback | Policy enforcement |

**Rule of thumb:** run important checks in both places. Local = speed. CI = trust.
