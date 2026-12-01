# How to use this repo

This is a **curriculum with a practice app**, not a throwaway demo.

## Who this is for

- Engineers learning modern CI/CD for the first time
- People who watched a pipeline overview video and want to **build** it
- Mentors who need a shared repo to walk a team through delivery

## Recommended path

1. Read [01-mental-model.md](./01-mental-model.md) (10 minutes).
2. Skim [02-architecture.md](./02-architecture.md) and the [diagrams](./diagrams/).
3. Run the app (Phase 0) — feel the product you will ship through the pipeline.
4. Follow [phases/](./phases/) **in order**. Finish each checkpoint before the next.
5. Keep [LEARNING.md](../LEARNING.md) checkboxes updated as you go.
6. Use [03-glossary.md](./03-glossary.md) and [04-faq-and-gotchas.md](./04-faq-and-gotchas.md) when stuck.

## How to learn (not just copy)

| Do | Don’t |
| --- | --- |
| Ask *why* a gate exists | Paste YAML without reading the phase guide |
| Break things on purpose (fail a test, fake a secret) | Skip checkpoints |
| One phase at a time | Jump to Kubernetes on day one |
| Note your own gotchas in FAQ PRs | Assume local hooks = enough |

## Repo map

```text
backend/     FastAPI practice service
frontend/    React practice UI
docs/        Curriculum (you are here)
LEARNING.md  Progress index
README.md    Landing page
```

## Companion video

Concepts align with [How Modern CI/CD Works in Production](https://www.youtube.com/watch?v=E3sJI0vLXyQ). This repo turns that narrative into a hands-on path.
