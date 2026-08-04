# API reference

## Contract

`ConditionProofReportProbe` exposes one public state-changing method and one public read method. There are no constructor arguments and no token, balance, or custody operations.

## `compare`

```python
compare(
    baseline_report_url: str,
    evidence_report_url: str,
    inspection_standard: str,
) -> dict
```

Public write method. It fetches two public reports, hashes their exact bytes, performs a bounded text comparison, and records the result only after the GenLayer consensus execution returns successfully.

### Parameters

| Parameter | Requirements |
| --- | --- |
| `baseline_report_url` | A public URL beginning with `https://`. The response must be HTTP 200, non-empty, UTF-8, contain no NUL byte, and be at most 32,000 bytes. |
| `evidence_report_url` | Same requirements as `baseline_report_url`; normally the later report being compared with the baseline. |
| `inspection_standard` | A non-empty, trimmed description of the comparison rule, at most 1,000 characters. It should state the objective comparison criterion, not request a conclusion. |

### Accepted result schema

```json
{
  "verdict": "DAMAGE_DETECTED",
  "issue_codes": ["CRACK"],
  "evidence_flags": [],
  "severity": "MODERATE",
  "baseline_sha256": "<64-character lowercase SHA-256>",
  "evidence_sha256": "<64-character lowercase SHA-256>",
  "baseline_size": 123,
  "evidence_size": 456,
  "summary": "Concise explanation grounded only in the submitted reports."
}
```

The byte hashes and sizes identify the exact report bodies retrieved during the accepted run. They are not a statement of who authored a report, whether its claims are true, or whether an external URL will continue to serve the same bytes later.

### Verdict and consistency rules

| Verdict | Required severity | `issue_codes` | `evidence_flags` |
| --- | --- | --- | --- |
| `NO_MATERIAL_CHANGE` | `NONE` | Empty | Empty |
| `MATERIAL_CHANGE_NON_DAMAGE` | `MINOR`, `MODERATE`, or `SEVERE` | Empty | Empty |
| `DAMAGE_DETECTED` | `MINOR`, `MODERATE`, or `SEVERE` | At least one | Empty |
| `INCONCLUSIVE` | `UNKNOWN` | Empty | At least one |

Allowed issue codes are `CRACK`, `DENT`, `BREAKAGE`, `MISSING_COMPONENT`, `SURFACE_DAMAGE`, `WATER_DAMAGE`, `MISALIGNMENT`, and `CONTAMINATION`.

Allowed evidence flags are `BASELINE_REPORT_INSUFFICIENT`, `EVIDENCE_REPORT_INSUFFICIENT`, and `REPORTS_INCOMPARABLE`.

Duplicate codes and flags are rejected. The human-readable `summary` is limited to 500 characters.

### Consensus acceptance rule

The validator callback re-fetches and re-analyzes both reports. The accepted leader result must match the validator’s independently derived values for:

- `verdict`
- `baseline_sha256`
- `evidence_sha256`
- `baseline_size`
- `evidence_size`

Semantic fields such as `summary`, severity, and issue-code detail are bounded and normalized before consensus but are not among the explicit equality fields in the validator callback. Integrators should rely on the entire stored result as the contract output and retain the referenced report bytes when auditability matters.

### Failure conditions

The contract raises a user error for invalid inputs or invalid normalized model output. Common contract-level codes include:

| Condition | Error code or message |
| --- | --- |
| URL is not HTTPS | `Baseline report URL must use HTTPS` or `Evidence report URL must use HTTPS` |
| Inspection standard missing/too long | `Inspection standard is required` or `Inspection standard is too long` |
| Fetch is not HTTP 200 | `REPORT_FETCH_STATUS` |
| Empty response | `REPORT_BODY_EMPTY` or `REPORT_TEXT_EMPTY` |
| Body exceeds limit | `REPORT_TOO_LARGE` |
| Non-UTF-8 or NUL-containing text | `REPORT_NOT_UTF8` or `REPORT_CONTAINS_NUL` |
| Output is malformed or outside the allow-list | `MODEL_RESULT_*` |
| Output violates verdict consistency | `MODEL_RESULT_INCONSISTENT_*` |

Network, VM, consensus, or wallet errors can be surfaced by GenLayer separately from these contract errors. A caller should treat a transaction as final only when the network reports it as finalized.

## `get_last_result`

```python
get_last_result() -> dict
```

Public view method. It returns `{}` before any accepted comparison is stored. After a successful `compare`, it returns the latest stored result in the schema above.

This is a latest-result register, not an immutable history. Applications that need an audit trail should index their own transaction receipts and persist the exact source content or content-addressed references alongside the transaction hash.
