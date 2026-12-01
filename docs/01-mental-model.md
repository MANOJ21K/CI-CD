# Mental model: what CI/CD is really solving

Tools change. These questions do not.

If you remember only one page from this repo, remember this.

## The seven questions

1. **Can we trust the change?**  
   Lint, tests, reviews, secret scans, dependency checks.

2. **Did we build the exact artifact once?**  
   One build per release candidate — not “works on my machine,” not rebuild-per-env.

3. **Do we know what is inside it and where it came from?**  
   Digest identity, SBOM (ingredients), provenance (who built it, from which commit).

4. **Can we move that same artifact through environments without rebuilding?**  
   Promote digests: staging validates what production will run.

5. **Can we release without exposing everyone to unnecessary risk?**  
   Rolling, blue-green, canary, feature flags, approvals where needed.

6. **Can we see what production is doing?**  
   Metrics, logs, traces, actionable alerts.

7. **If wrong, can we recover safely?**  
   Rollback to a known-good digest; abort an in-flight canary; compatible migrations.

## CI vs CD (short)

| Term | Meaning |
| --- | --- |
| Continuous Integration | Every change is validated the same way (often on every PR). |
| Continuous Delivery | Always able to release; production may need a human gate. |
| Continuous Deployment | Passing automation can go to production without a person clicking go. |

Neither delivery nor deployment is “always better.” Risk and regulation decide.

## Where this repo is on the map

```mermaid
flowchart LR
  q1[TrustChange] --> q2[BuildOnce]
  q2 --> q3[KnowArtifact]
  q3 --> q4[PromoteSame]
  q4 --> q5[SafeRelease]
  q5 --> q6[Observe]
  q6 --> q7[Recover]
```

| Phase | Primary questions |
| --- | --- |
| 0 Base app | Practice vehicle exists |
| 1 Local checks | Q1 (partial, bypassable) |
| 2 PR CI | Q1 (shared) |
| 3 Build / registry | Q2 |
| 4 Scan / SBOM / provenance | Q3 |
| 5 Staging GitOps | Q4 |
| 6 Production strategies | Q5 |
| 7 Observe / rollback | Q6, Q7 |
| 8 Platform | Scale the above for many teams |

## Anti-patterns this curriculum fights

- Rebuilding for production after staging “passed”
- Trusting only local hooks
- Deploying by mutable `latest` tags
- Baking secrets into images
- Equating “pod is Ready” with “product works”
- Rollback that rebuilds yesterday’s source instead of restoring a known digest
