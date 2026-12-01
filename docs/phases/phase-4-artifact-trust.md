# Phase 4 — Artifact trust

**Status:** Scaffold  
**Goal:** Know **which** image, **what’s inside**, and **where it came from**.

## Learning objectives

- Scan images (e.g. Trivy)
- Produce an SBOM
- Generate and verify build provenance / attestations

## Questions this phase answers

1. Which exact image? → digest  
2. What is inside? → SBOM  
3. Where did it come from? → provenance  

## Checkpoint (when implemented)

- [ ] Scan runs in the release pipeline
- [ ] SBOM attached or published for both images
- [ ] You can verify an attestation for a digest

## Next

[Phase 5 — Staging via GitOps](./phase-5-staging-gitops.md)
