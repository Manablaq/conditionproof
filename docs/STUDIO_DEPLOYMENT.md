# GenLayer Studio deployment and operations

This package is intentionally contract-only. Deploy it through [GenLayer Studio](https://studio.genlayer.com/contracts) on **Bradbury Testnet**. This guide is for deploying a new instance; it does not alter the finalized historical reference deployment.

## Pre-deployment checks

1. Use the exact source file: `contracts/conditionproof_report_bradbury.py`.
2. Confirm its SHA-256 is `2a45d10e7cd3d2eedc67245171a026eea6f597e67b993b03871d8ef24032bbcf`.
3. Run the offline package check:

   ```bash
   python3 scripts/verify_package.py
   ```

4. Review [Security and limits](SECURITY_AND_LIMITS.md). This contract fetches public URLs; do not deploy it for private reports or an unsupported high-stakes decision flow.

## Deploy in Studio

1. Open [GenLayer Studio Contracts](https://studio.genlayer.com/contracts) and select **GenLayer Bradbury Testnet**.
2. Create a new Python contract file and paste the source **without modification**.
3. Choose **Deploy**. There are no constructor arguments.
4. Approve the wallet request and retain the deployment transaction hash.
5. Wait until the explorer reports the deployment as **FINALIZED**. `Accepted` is a consensus outcome; it is not the same as finalization.
6. Save the finalized contract address, deployment transaction URL, source SHA-256, and deployment time in your integration records.

## First read and smoke test

After the deployed instance is readable in Studio:

1. Call `get_last_result()`. A new instance must return `{}`.
2. Open `examples/compare_reports.json` and use its three fields in `compare(...)`.
3. Send the write transaction and track it to a terminal network status. Do not assume success merely because the wallet has submitted it.
4. Once the call is accepted and readable, call `get_last_result()` and verify that it includes both SHA-256 fields, both sizes, a verdict, severity, and summary.
5. For any public demonstration or Portal evidence, wait for the write transaction to become **FINALIZED**.

The included fixture is reproducible public text only. It is not a claim about a real asset or a real-world incident.

## Operational handling

| Situation | Recommended response |
| --- | --- |
| Transaction is pending or in consensus | Keep the transaction hash visible in the app and continue polling; do not clear the user’s inputs prematurely. |
| Explorer says accepted but not finalized | Present it as accepted/pending finality and continue polling. |
| `REPORT_FETCH_STATUS` | Confirm both public URLs serve HTTP 200 to independent requests and do not require login, cookies, or a browser challenge. |
| `REPORT_TOO_LARGE`, UTF-8, or text error | Publish a smaller, plain UTF-8 text report with no NUL bytes. |
| `INCONCLUSIVE` | Show the returned evidence flags. Correct the public report or inspection standard and submit a new comparison; do not reinterpret it as an approval. |
| Source changes between requests | Use immutable, pinned source URLs and begin a new comparison. |

## Historical reference deployment

The finalized deployment documented in this repository is at [`0x6C7F5F77FE481232877bcC14A98F75E02bC8D564`](https://explorer-bradbury.genlayer.com/address/0x6C7F5F77FE481232877bcC14A98F75E02bC8D564). Its finalized fixture executions are recorded in [Bradbury finality evidence](BRADBURY_TEXT_REPORT_FINALITY_EVIDENCE.md).
