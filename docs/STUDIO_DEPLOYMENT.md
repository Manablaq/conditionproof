# GenLayer Studio deployment

This package is intentionally contract-only. Deploy it through [GenLayer Studio](https://studio.genlayer.com/contracts) on **Bradbury Testnet**.

1. Create a new contract file in Studio.
2. Paste `contracts/conditionproof_report_bradbury.py` exactly as supplied.
3. Select Bradbury Testnet and deploy with no constructor arguments.
4. Wait for the deployment transaction to reach `FINALIZED` before describing it as deployed evidence.
5. Call `get_last_result()` first; a new contract returns `{}`.
6. Use the payload in `examples/compare_reports.json` only as a reproducible public fixture. It is not a real-world asset claim.

The finalized deployment documented in this repository is at [`0x6C7F5F77FE481232877bcC14A98F75E02bC8D564`](https://explorer-bradbury.genlayer.com/address/0x6C7F5F77FE481232877bcC14A98F75E02bC8D564).
