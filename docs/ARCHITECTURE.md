# Architecture

`ConditionProofReportProbe` is a reusable GenLayer primitive for comparing two public UTF-8 condition reports under an explicitly supplied inspection standard. It is not a football betting application, an asset registry, a wallet product, or a general-purpose frontend.

## Consensus path

1. The caller supplies two HTTPS report URLs and a bounded inspection standard.
2. Each participant independently fetches both reports and rejects missing, non-200, non-UTF-8, empty, NUL-containing, or oversized content.
3. Each report's exact bytes are SHA-256 hashed before text analysis.
4. The model returns a strict JSON schema with allow-listed verdicts, severities, issue codes, and evidence flags.
5. The contract rejects internally inconsistent output. For example, `DAMAGE_DETECTED` must include at least one approved issue code.
6. Validators independently repeat the fetch and analysis. The validator callback explicitly compares the verdict and both source byte identities/sizes before the result can be accepted.
7. Only the accepted result is serialized into contract storage.

## Bounded output

The contract returns exactly one of `NO_MATERIAL_CHANGE`, `MATERIAL_CHANGE_NON_DAMAGE`, `DAMAGE_DETECTED`, or `INCONCLUSIVE`.

This is a report-comparison signal. It does not establish that either report is truthful, authentic, legally sufficient, owned by a party, or connected to a specific physical asset. See [Security and limits](SECURITY_AND_LIMITS.md) for the full trust-boundary model.

## State model

The instance initializes with no stored result. `get_last_result()` therefore returns `{}` until an accepted `compare(...)` call writes state. The contract stores a canonical JSON serialization of the **latest** accepted result; it does not maintain an append-only case history. An integrator that needs a durable case-by-case history should index transactions externally or wrap this primitive with case-keyed storage.

## Consensus versus determinism

The contract makes the evidence identity portion explicit and reproducible: participants hash the fetched bytes and the validator callback compares hashes, sizes, and verdict. The model-facing output is constrained by a strict JSON schema, allow-lists, duplicate checks, and verdict-consistency rules. The contract does not promise that open-ended language interpretation is universally objective or that all external URLs remain stable. It promises a bounded, consensus-mediated comparison of the submitted public reports during the accepted execution.

## Reuse

Integrators can call `compare(...)` from their own user interface or workflow and retrieve the last finalized result through `get_last_result()`. The contract does not require an included frontend and does not custody funds.
