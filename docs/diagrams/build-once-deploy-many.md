# Diagram: Build once, deploy many

Never rebuild for production after staging validated a different binary.

```mermaid
flowchart LR
  main[MergeMain] --> build[SingleBuild]
  build --> img["Image_sha256_abc"]
  img --> stg[StagingUsesDigest]
  stg -->|"tests pass"| promo[PromoteSameDigest]
  promo --> prod[ProductionUsesDigest]

  badBuild[RebuildForProd] -.->|"wrong: new untested bytes"| badProd[UntrustedProd]
```

## Tag vs digest

| Reference | Meaning | Strength |
| --- | --- | --- |
| Tag e.g. `cicd-chat:a84f92c` | Convenient name, often git SHA | Traceability; may be mutable |
| Digest e.g. `sha256:93ab…` | Exact image content | Immutable identity |

**Promote digests.** Tags are for humans; digests are for deployment safety.

## Same image, different config

Staging and production should run the **same** image digest with **different**:

- env vars / config maps
- secrets (from a secret store — never baked into the image)
- replica counts and resources
