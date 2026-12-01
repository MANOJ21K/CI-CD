# Phase 7 — Observe, alert, recover

**Status:** Scaffold  
**Goal:** See production clearly; recover to a known-good digest.

## Learning objectives

- Metrics, logs, traces (OpenTelemetry concepts)
- Actionable alerting (not noise)
- Rollback = restore known digest in Git / abort canary — not “rebuild yesterday”
- Trace incident → digest → commit

## Checkpoint (when implemented)

- [ ] `/metrics` (or OTel) scraped and visible
- [ ] Alert includes release identity (digest / SHA)
- [ ] Documented rollback path practiced once

## Next

[Phase 8 — Platform controls](./phase-8-platform.md)
