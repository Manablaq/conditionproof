# Integration guide

This guide describes how an application should integrate ConditionProof without overstating what the contract can verify.

## Intended workflow

1. A workflow owner prepares a baseline report and a later evidence report as public, stable UTF-8 text.
2. The application validates the URLs and shows the exact inspection standard to the caller before they sign.
3. The application calls `compare(...)`.
4. It displays the submitted transaction immediately, polls the network state, and does not call the result final until finalization.
5. It reads `get_last_result()` after the accepted call is available and records the returned hashes, sizes, transaction hash, and finality status.
6. A human or a downstream policy engine decides what to do with the bounded report-comparison signal.

## Request payload

The public write call requires these three strings:

```json
{
  "baseline_report_url": "https://example.org/reports/baseline.txt",
  "evidence_report_url": "https://example.org/reports/later.txt",
  "inspection_standard": "Compare only reported physical condition. Treat a newly reported crack, breakage, dent, water damage, or missing component as damage; use INCONCLUSIVE when a report is insufficient."
}
```

Before the wallet request, the application should validate the same basic limits locally: both URLs start with `https://`, the standard is non-empty, and the standard is at most 1,000 characters. Local validation improves user feedback but does not replace the on-chain contract checks.

## Application UX requirements

- Show that report URLs are public and will be fetched by validators.
- Warn users not to include private or personal information.
- Use an explicit transaction state model: `awaiting signature` → `submitted` → `consensus in progress` → `accepted` or `failed` → `finalized`.
- After a successful write submission, retain the transaction hash in browser/application state and poll the contract/view or transaction explorer automatically. Do not require a page refresh to reflect the new state.
- Present the raw verdict, hashes, sizes, and summary without translating them into claims of legal fault, authenticity, or ownership.
- For an `INCONCLUSIVE` result, present the evidence flags and offer a correction flow; do not silently coerce it into an approval or rejection.

## Reading results

Call `get_last_result()` as a view. A new instance returns `{}`. A populated result is the latest accepted record only; it is not case-scoped history.

When more than one user or case may use the same contract instance, an integrator should create an application-level case index mapping the case identifier to the write transaction hash and a snapshot of the result. For strict per-case isolation, deploy or wrap with a contract that has case-keyed storage.

## Example fixture

`examples/compare_reports.json` uses only public hosted text fixtures. It demonstrates the interface and finality path; it is not evidence about a real asset or a real-world claim.

## Evidence wording

Good: “The contract compared the submitted report bytes and returned `DAMAGE_DETECTED` under the stated inspection standard.”

Not supported: “The contract proved the asset was damaged,” “the report is authentic,” or “the submitter owns the asset.”
