# Bradbury text-report finality evidence

This document records the reproducible Bradbury deployment and two finalized
full-consensus executions for `ConditionProofReportProbe`.

## Source boundary

- Canonical repository commit:
  `9cb4dd0390528ec0b0018dce0d46e65538257f95`
- Canonical implementation:
  `contracts/conditionproof_report_probe.py`
- Bradbury compatibility source:
  `contracts/conditionproof_report_bradbury_compat.py`
- Bradbury compatibility source SHA-256:
  `2a45d10e7cd3d2eedc67245171a026eea6f597e67b993b03871d8ef24032bbcf`
- Hosted Bradbury runner:
  `py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6`

The Bradbury compatibility source is the exact source deployed through Hosted
Studio. It preserves the canonical contract logic while applying the Hosted
runtime compatibility transformation used for this deployment.

## Network deployment

- Network: GenLayer Bradbury Testnet
- Contract:
  `0x6C7F5F77FE481232877bcC14A98F75E02bC8D564`
- Deployment transaction:
  `0xa4c7302e547bd5758cc6b5de30cfe16948c77dc6df1f2a7b820b8077d143895f`
- Terminal state: `FINALIZED`
- Consensus result: `AGREE`
- Execution result: `FINISHED_WITH_RETURN`
- Final round votes: five `AGREE`

The decoded deployment receipt identifies the transaction as `type: deploy`,
returns the contract address above, and contains the
`ConditionProofReportProbe` source.

## Immutable report fixtures

All public report URLs are pinned to the canonical repository commit.

Baseline:

`https://raw.githubusercontent.com/Manablaq/conditionproof/9cb4dd0390528ec0b0018dce0d46e65538257f95/fixtures/reports/baseline_clean.txt`

- Size: `337` bytes
- SHA-256:
  `ea626ab87bbbdf0b8f2bbd5221bcdbdeaab50422262a1bd0882ff04a3e41a479`

No-material-change evidence:

`https://raw.githubusercontent.com/Manablaq/conditionproof/9cb4dd0390528ec0b0018dce0d46e65538257f95/fixtures/reports/evidence_no_material_change.txt`

- Size: `354` bytes
- SHA-256:
  `cde71d7da82c19d65a82e77930145381d1883059b7b02d20cab5608e40aa0489`

Damage evidence:

`https://raw.githubusercontent.com/Manablaq/conditionproof/9cb4dd0390528ec0b0018dce0d46e65538257f95/fixtures/reports/evidence_damage_crack.txt`

- Size: `406` bytes
- SHA-256:
  `3b113be54e17809db171334153dd2b890ded24d2949c9fe5e5f081198176df6e`

Inspection standard used for both calls:

```text
Compare the reported physical condition of the crate. Treat cracks, dents, breakage, missing components, surface damage, water damage, misalignment, or contamination as material issues. Ignore wording differences that do not change the reported physical condition.
```

## Finalized no-material-change execution

- Transaction:
  `0x1c757ab369be9e2514094a997bc90e4a6f77eb299c45ae60cad06eaf8142f141`
- Terminal state: `FINALIZED`
- Consensus result: `AGREE`
- Execution result: `FINISHED_WITH_RETURN`
- Final round votes: five `AGREE`

Consensus-critical output:

```json
{
  "verdict": "NO_MATERIAL_CHANGE",
  "baseline_sha256": "ea626ab87bbbdf0b8f2bbd5221bcdbdeaab50422262a1bd0882ff04a3e41a479",
  "baseline_size": 337,
  "evidence_sha256": "cde71d7da82c19d65a82e77930145381d1883059b7b02d20cab5608e40aa0489",
  "evidence_size": 354
}
```

The persisted result also contained empty issue and evidence-flag arrays with
severity `NONE`.

## Finalized damage execution

- Transaction:
  `0x9f3ad68329c83a82e54885f9a937751f9c9643d64eb751b2cf370e8380c1a187`
- Terminal state: `FINALIZED`
- Consensus result: `AGREE`
- Execution result: `FINISHED_WITH_RETURN`
- Final round votes: four `AGREE`, one `TIMEOUT`

Consensus-critical output:

```json
{
  "verdict": "DAMAGE_DETECTED",
  "baseline_sha256": "ea626ab87bbbdf0b8f2bbd5221bcdbdeaab50422262a1bd0882ff04a3e41a479",
  "baseline_size": 337,
  "evidence_sha256": "3b113be54e17809db171334153dd2b890ded24d2949c9fe5e5f081198176df6e",
  "evidence_size": 406
}
```

The persisted bounded detail was:

```json
{
  "issue_codes": ["CRACK"],
  "evidence_flags": [],
  "severity": "MODERATE"
}
```

## Reproduction procedure

1. Check out commit
   `9cb4dd0390528ec0b0018dce0d46e65538257f95`.
2. Verify the adapter and fixture SHA-256 values recorded above.
3. In Hosted Studio, select GenLayer Bradbury Testnet.
4. Load `contracts/conditionproof_report_bradbury_compat.py`.
5. Keep the pinned Hosted runner and deploy with no constructor arguments.
6. Use normal full consensus with simulation disabled.
7. Confirm the initial `get_last_result()` response is `{}`.
8. Submit the no-material-change comparison with the baseline and no-change
   URLs above.
9. Wait for terminal `FINALIZED / AGREE`, then verify the persisted result.
10. Submit the damage comparison with the baseline and damage URLs above.
11. Wait for terminal `FINALIZED / AGREE`, then verify the persisted result.

Validator identities, leader selection, timing, rotations, and individual
timeouts can differ on another run. Reproduction requires the exact evidence
identity fields, the expected verdict for each fixture pair, accepted consensus,
and terminal finality; it does not require an identical validator set or prose
summary.

## Claim boundary

This proof establishes that validators independently fetched the referenced
report bytes, derived the recorded byte identities, independently evaluated the
two reports under the supplied inspection standard, and reached consensus on
the stored verdict.

It does not establish that either report is truthful, authentic, complete,
created at a particular time, owned by a particular party, or tied to a
specific physical asset.
