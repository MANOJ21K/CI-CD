# Glossary

Short definitions used throughout this curriculum.

| Term | Meaning |
| --- | --- |
| **Artifact** | Build output you deploy (here: container images), not the source tree. |
| **Attestation / provenance** | Signed metadata about *how* an artifact was built (repo, commit, workflow). |
| **Blue-green** | Two environments; switch traffic when green is healthy. |
| **Branch protection** | Rules that block merge until required checks / reviews pass. |
| **Build once, deploy many** | One artifact validated in staging is promoted to prod — not rebuilt. |
| **Canary** | Send a small % of traffic to the new version; expand if healthy. |
| **CI** | Continuous Integration — shared automated validation of changes. |
| **CD** | Continuous Delivery or Deployment — path to release (with or without a human gate). |
| **Digest** | Content-addressed image id (`sha256:…`); stronger than a tag. |
| **Environment** | Complete runtime setup for a purpose (local, staging, production). |
| **GitLeaks** | Tool that detects secrets in git history / diffs. |
| **GitOps** | Desired state in Git; a controller reconciles the cluster to match. |
| **Hook (pre-commit)** | A single check run by the pre-commit orchestrator. |
| **OIDC** | Federation so CI gets short-lived cloud credentials without long-lived keys. |
| **Pre-commit** | Framework that runs configured hooks before a commit is created. |
| **Promotion** | Allowing the same artifact to move to the next environment. |
| **Readiness / liveness** | K8s probes: ready for traffic vs process should be restarted. |
| **Rolling update** | Gradually replace old pods with new ones. |
| **Runner** | Machine that executes CI jobs (hosted or self-hosted). |
| **Ruff** | Fast Python linter / formatter. |
| **SBOM** | Software Bill of Materials — inventory of what’s inside an artifact. |
| **Tag** | Human-friendly image name; may be mutable depending on registry policy. |
| **Trivy** | Vulnerability scanner (filesystem / image / etc.). |

For deeper context, start at [01-mental-model.md](./01-mental-model.md).
