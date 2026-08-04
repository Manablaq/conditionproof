# ConditionProof Report Probe

[![License: MIT](https://img.shields.io/badge/license-MIT-0f766e.svg)](LICENSE)
[![Network: Bradbury](https://img.shields.io/badge/GenLayer-Bradbury%20Testnet-6d5dfc.svg)](https://explorer-bradbury.genlayer.com/address/0x6C7F5F77FE481232877bcC14A98F75E02bC8D564)

**A reusable GenLayer Intelligent Contract primitive for consensus-backed comparison of two public UTF-8 condition reports.**

ConditionProof independently fetches a baseline report and a later report, records each source's exact SHA-256 byte identity and size, performs a bounded analysis under a caller-provided inspection standard, and asks validators to reproduce the consensus-critical result. It is designed for inspection, maintenance, claims-review, and compliance workflows that need a transparent comparison signal—not an assertion that a report is universally true.

## Why this repository exists

This is the **standalone contract package** for an Intelligent Contract submission. It deliberately contains only the reusable contract, public test fixtures, offline integrity tests, examples, deployment instructions, and finality evidence. It contains no frontend, wallet integration, betting flow, or unrelated contracts.

## Contract interface

| Method | Access | Purpose |
| --- | --- | --- |
| `compare(baseline_report_url, evidence_report_url, inspection_standard)` | Public write | Runs the consensus-backed report comparison. |
| `get_last_result()` | Public view | Returns the most recent accepted comparison result. |

Input reports must be public HTTPS UTF-8 text, non-empty, no larger than 32 KB, and free of NUL bytes. The inspection standard is limited to 1,000 characters.

## Design guarantees

- **Independent evidence retrieval:** validators re-fetch both reports.
- **Byte identity:** SHA-256 hashes and byte sizes are part of the consensus comparison.
- **Bounded outputs:** four verdicts, five severities, seven issue codes, and three evidence flags are allow-listed.
- **Consistency rules:** impossible verdict/detail combinations are rejected.
- **Safe state changes:** state is written only after consensus returns.
- **No misleading claim:** the result compares submitted reports only. It does not prove legal liability, ownership, authenticity, or physical-world facts.

## Finalized Bradbury evidence

The contract was deployed on Bradbury Testnet and finalized at [`0x6C7F5F77FE481232877bcC14A98F75E02bC8D564`](https://explorer-bradbury.genlayer.com/address/0x6C7F5F77FE481232877bcC14A98F75E02bC8D564).

Two public-fixture comparisons finalized with accepted consensus:

- [`NO_MATERIAL_CHANGE` transaction](https://explorer-bradbury.genlayer.com/tx/0x1c757ab369be9e2514094a997bc90e4a6f77eb299c45ae60cad06eaf8142f141)
- [`DAMAGE_DETECTED` transaction](https://explorer-bradbury.genlayer.com/tx/0x9f3ad68329c83a82e54885f9a937751f9c9643d64eb751b2cf370e8380c1a187)

See [full finality evidence](docs/BRADBURY_TEXT_REPORT_FINALITY_EVIDENCE.md).

## Repository layout

```text
contracts/   Deployed Bradbury-compatible contract source
fixtures/    Immutable public text-report fixtures
examples/    Example comparison payload
tests/       Offline source, fixture, and finality-evidence tests
docs/        Architecture and Studio deployment guide
scripts/     Local verification command
```

## Verify locally

```bash
python3 scripts/verify_package.py
```

## Documentation

This package is documented as a reusable contract component, not as an application.

| Document | What it covers |
| --- | --- |
| [Documentation index](docs/README.md) | Recommended reading order and package map. |
| [API reference](docs/API_REFERENCE.md) | Public methods, inputs, result schema, validation, and error codes. |
| [Architecture](docs/ARCHITECTURE.md) | Consensus lifecycle, source-identity checks, and state model. |
| [Integration guide](docs/INTEGRATION_GUIDE.md) | How an application or workflow should prepare evidence and consume results. |
| [Studio deployment and operations](docs/STUDIO_DEPLOYMENT.md) | Bradbury deployment, smoke checks, finality, and troubleshooting. |
| [Security and limits](docs/SECURITY_AND_LIMITS.md) | Threat model, trust boundaries, and safe integration requirements. |
| [Finality evidence](docs/BRADBURY_TEXT_REPORT_FINALITY_EVIDENCE.md) | Historical finalized Bradbury deployment and fixture-run evidence. |

The contract source is intentionally unchanged from the finalized evidence package. Its SHA-256 is `2a45d10e7cd3d2eedc67245171a026eea6f597e67b993b03871d8ef24032bbcf`.

## License

MIT. See [LICENSE](LICENSE).
