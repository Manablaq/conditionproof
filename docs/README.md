# ConditionProof contract documentation

ConditionProof is a reusable GenLayer Intelligent Contract primitive for comparing two public UTF-8 condition reports under a caller-supplied inspection standard. It records a consensus-accepted result and the exact byte identities of the submitted reports.

It is deliberately narrow: it compares the content of the two submitted reports. It is not an asset registry, identity system, legal decision-maker, custody product, or proof that a report describes reality.

## Recommended reading order

1. [API reference](API_REFERENCE.md) — method signatures, accepted inputs, result schema, and failures.
2. [Architecture](ARCHITECTURE.md) — how retrieval, analysis, validator checks, and storage fit together.
3. [Security and limits](SECURITY_AND_LIMITS.md) — what the contract can establish and what an integrator must establish separately.
4. [Integration guide](INTEGRATION_GUIDE.md) — evidence preparation and application-facing workflow.
5. [Studio deployment](STUDIO_DEPLOYMENT.md) — deploy and verify through GenLayer Studio on Bradbury.
6. [Bradbury finality evidence](BRADBURY_TEXT_REPORT_FINALITY_EVIDENCE.md) — finalized historical fixture executions.

## Contract at a glance

| Item | Value |
| --- | --- |
| Contract class | `ConditionProofReportProbe` |
| Write method | `compare(baseline_report_url, evidence_report_url, inspection_standard)` |
| View method | `get_last_result()` |
| Input transport | Public HTTPS UTF-8 text reports |
| Maximum report size | 32,000 bytes per report |
| Maximum inspection standard | 1,000 characters |
| Stored state | The latest consensus-accepted result only |
| Finalized Bradbury reference | [`0x6C7F…D564`](https://explorer-bradbury.genlayer.com/address/0x6C7F5F77FE481232877bcC14A98F75E02bC8D564) |

## Source integrity

The source included in `contracts/conditionproof_report_bradbury.py` has SHA-256:

```text
2a45d10e7cd3d2eedc67245171a026eea6f597e67b993b03871d8ef24032bbcf
```

Run `python3 scripts/verify_package.py` to verify the source, fixture, and historical-evidence checks included with this package.
