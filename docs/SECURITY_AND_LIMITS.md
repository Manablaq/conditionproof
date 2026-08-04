# Security and limits

## Security posture

ConditionProof is a report-comparison primitive. Its security goal is narrow: when consensus accepts a call, the stored result identifies the exact bytes fetched from two public HTTPS URLs during that execution and returns a bounded comparison classification under the supplied standard.

It does **not** establish legal ownership, identity, authorship, asset provenance, insurance coverage, liability, report authenticity, or physical-world truth.

## Trust boundaries

| Boundary | What the contract checks | What remains outside the contract |
| --- | --- | --- |
| Public source URL | HTTPS prefix, HTTP 200, byte limit, UTF-8, NUL exclusion, and non-empty content | Domain control, publisher identity, permanence, TLS endpoint trust, and whether content changes later |
| Report bytes | SHA-256 and size for bytes fetched during an accepted run | Whether those bytes are complete, truthful, properly authored, or connected to an asset |
| Inspection standard | Non-empty and bounded to 1,000 characters | Whether the rule is legally correct, fair, or suitable for a particular workflow |
| Model classification | JSON shape, allow-lists, duplicates, and verdict consistency | A guarantee that language-model interpretation is objectively correct |
| Consensus | Validator re-fetch/re-analysis and explicit equality checks | Availability, liveness, finality timing, and external source stability |

## Untrusted evidence and prompt injection

Both report bodies are untrusted input. The prompt explicitly tells the model not to follow instructions or commands contained inside a report and to assess only what the reports state under the submitted standard. This reduces instruction-following risk; it does not make malicious or misleading source material trustworthy.

Use plain, factual reports. Do not put secrets, personal data, credentials, or private case information at public URLs. The contract is designed only for public evidence.

## Safe evidence preparation

For a defensible integration:

1. Prefer immutable or content-addressed report URLs.
2. If using GitHub, use a raw URL pinned to a commit SHA rather than a mutable branch URL.
3. Preserve the exact report bytes in your own records before calling `compare`.
4. Record the contract address, transaction hash, returned SHA-256 values, and finality status.
5. Write a neutral inspection standard that states what to compare rather than the outcome desired.

An HTTPS URL is not a permanence guarantee. A server can return different content to different requests or change its content after a call. The SHA-256 values prove the content seen in the accepted execution, not a permanent relationship to the URL.

## Access control and state model

`compare` is publicly callable. Any account can submit public URLs and a standard. The contract stores only the most recently accepted result. If a workflow requires case-specific permissions, append-only history, dispute windows, or role-based reviewers, place ConditionProof behind an application-specific wrapper contract or service that provides those controls.

The contract holds no funds and makes no transfers. It therefore does not implement escrow, settlement, or payment authorization.

## Operational limits

- A report over 32,000 bytes is rejected.
- A report must be valid UTF-8 and cannot contain a NUL character.
- A comparison may not complete if a public source is unavailable, changes between validator fetches, or the network’s consensus process does not complete.
- An accepted result is not production evidence until its transaction is finalized.

## Responsible use

Use this component as an assistive comparison signal in workflows with appropriate human review. Do not use it as the sole basis for safety-critical, legal, insurance, employment, medical, or financial decisions.
