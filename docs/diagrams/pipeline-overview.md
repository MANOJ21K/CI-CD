# Diagram: Pipeline overview

The full journey of one change — from a laptop to real users.

```mermaid
flowchart LR
  laptop[DeveloperLaptop] --> precommit[PreCommitHooks]
  precommit --> pr[PullRequest]
  pr --> ci[GitHubActionsCI]
  ci --> merge[MergeToMain]
  merge --> build[BuildImagesOnce]
  build --> registry[RegistryDigest]
  registry --> staging[StagingGitOps]
  staging --> prod[ProductionPromote]
  prod --> observe[ObserveAndRollback]
```

## How to read this

| Stage | Question it answers |
| --- | --- |
| Pre-commit | Did I catch obvious mistakes before leaving my machine? |
| PR + CI | Did every developer’s change pass the same gates? |
| Build once | What exact artifact will we deploy? |
| Registry + digest | Can we point at that exact bytes forever? |
| Staging | Did *this* artifact work in a production-like env? |
| Production | Can we release it without unnecessary blast radius? |
| Observe / rollback | If wrong, can we see it and recover? |

Tools (GitHub Actions, Argo CD, Trivy, …) can change. This flow is the durable mental model.

See also: [local-to-production](./local-to-production.md), [pre-commit-vs-ci](./pre-commit-vs-ci.md), [build-once-deploy-many](./build-once-deploy-many.md).
