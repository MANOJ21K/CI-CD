# Contributing

This repository is a **shared learning resource**. Improvements that help the next learner are as valuable as code.

## Ways to contribute

| Type | Examples |
| --- | --- |
| Docs | Clarify a phase, add a gotcha to `docs/04-faq-and-gotchas.md`, fix a broken link |
| Diagrams | Improve Mermaid in `docs/diagrams/`, suggest a missing mental model |
| App | Small fixes that keep Phase 0 easy to run |
| Curriculum | Fill a scaffolded phase guide when that phase is implemented |
| Issues | “I got stuck here” with command + output (redact secrets) |

## Learning contributions welcome

If you are new to CI/CD and something was confusing:

1. Note where you got lost.
2. Open an issue titled `docs: …` or a PR that adds 3–10 lines to the FAQ or phase guide.

That feedback is gold.

## Dev setup

Follow the Quick start in [README.md](./README.md). For hooks:

```bash
source backend/.venv/bin/activate
pip install pre-commit
brew install gitleaks   # once per machine
pre-commit install
pre-commit run --all-files
```

## PR checklist

- [ ] Ran relevant tests (`cd backend && pytest`) if you touched the API
- [ ] Docs build in your head: links work, Mermaid still valid
- [ ] No secrets committed
- [ ] Prefer one concern per PR (docs-only PRs are great)

## Code of learning

Be kind. Assume the reader is smart and new. Prefer precise language over hype.
