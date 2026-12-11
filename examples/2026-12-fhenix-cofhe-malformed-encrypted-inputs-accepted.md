# Fhenix CoFHE — malformed encrypted inputs were accepted because a third-party ZK verification function was integrated from an incomplete documentation version, letting an attacker extract funds from Fhenix contracts — Fhenix CoFHE / chain undisclosed — 2026-12-09

**Loss:** **~\$66,000** ("approximately \$66,000 from Fhenix contracts", per Fhenix's incident report). Assets, chain and transactions are undisclosed. Fhenix says it "will fully cover all losses incurred by affected users once all the necessary upgrades are finished" and plans to do so "in the next 24-48 hours". OAK found no later source confirming the reimbursement.

**OAK Techniques observed:** **OAK-T9.015** (Degenerate-Input Signature-Verification Bypass — *primary, provisional*, per the operator's own statement). Fhenix says CoFHE accepted malformed encrypted inputs, and that its fix validates the format of every encrypted input "rather than relying solely on ZK proof verification". That is the T9.015 shape: a proof verifier returns true for an input whose form was never checked. It is not an exact fit. T9.015 describes zero, identity and off-subgroup points handed to a signature or pairing check, and Fhenix has not said which malformed property was involved or what the third-party function was. Confirm or replace the mapping when the technical report is out. See [`techniques/T9.015-degenerate-input-signature-verification-bypass.md`](../techniques/T9.015-degenerate-input-signature-verification-bypass.md). T10.002 was considered and not used: no bridge or cross-chain message is described.

**Attribution:** **unattributed** (Fhenix says only "the attacker"; no address or identity is published).

**Key teaching point:** **Validate the format of every user-supplied encrypted input in your own code before it reaches the coprocessor, and do not let a third-party proof verifier be the only gate.** Fhenix's own fix adds full format validation "rather than relying solely on ZK proof verification". The gap came from the documentation version used for the integration, so pin and review the exact version of any third-party verifier you call.

## Summary

On 2026-12-10 at 20:55 UTC Fhenix posted a "CoFHE Security Incident Report" on X. It dates the incident to the day before the post, taken here as 2026-12-09, and gives the cause as "the acceptance of malformed encrypted inputs, due to a gap in the documentation version used in our integration of a third-party ZK verification function". Per the report, the attacker submitted malicious ciphertexts to CoFHE and took about \$66,000 from Fhenix contracts before the team stopped the attack. Fhenix stopped the CoFHE TaskManager, which took the platform offline for "a couple of hours", and deployed a fix. It promised "a detailed technical incident report" within 48 hours. As of 2026-12-11 OAK found no such report. The chain, the contracts, the attacker address and every transaction are undisclosed.

## Timeline (UTC)

Stages: **Flaw** (the integration), **Take** (malicious ciphertexts), **Money** (undisclosed), **Response**. Only the post time is stated by a source. "Yesterday" is the operator's wording and the 2026-12-09 date is derived from it.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-09 (undisclosed since when) | Fhenix integrates a third-party ZK verification function using a documentation version with a gap. CoFHE then accepts encrypted inputs whose format is not fully validated. Which function, which version and which property of the input was missing are undisclosed. | **T9.015** |
| Undisclosed (2026-12-09 per "yesterday") | The attacker submits "malicious ciphertexts" to CoFHE. Chain, contracts and transactions are undisclosed. | **T9.015** |
| Undisclosed (same day) | About \$66,000 is extracted from Fhenix contracts. Assets, destination addresses and any laundering route are undisclosed. | — |
| Undisclosed (2026-12-09) | Fhenix identifies the attack and stops the CoFHE TaskManager. The platform is offline "for a couple of hours". | response |
| 2026-12-10 20:55 | Fhenix publishes the incident report on X: fix being deployed, status page, loss cover promised in 24-48 hours, hardening list, and a technical report within 48 hours. | response |
| Not yet (promised within 48 hours of 2026-12-10 20:55) | Detailed technical incident report. Not found as of 2026-12-11. | response |

Key addresses:

- Attacker address, attack transactions, affected Fhenix contracts, CoFHE TaskManager address, and the third-party verification function — undisclosed (none published in the source OAK read).

## Fund flow

No address or transaction is public, so nothing was traced. The one edge is relayed from the operator's report.

```oak-flow
as_of: 2026-12-11T00:00Z
nodes:
  - {id: vic, chain: undisclosed, role: victim, label: "Fhenix contracts (addresses undisclosed)"}
  - {id: atk, chain: undisclosed, role: unknown, label: "Attacker (address undisclosed)"}
edges:
  - {from: vic, to: atk, asset: undisclosed, amount: 66000, verified: source, source: fhenixreport2026}
```

The amount is in US dollars as stated by Fhenix ("approximately \$66,000"), not a token amount.

## Root-cause evidence

- **Technique:** OAK-T9.015
- **Source:** <https://x.com/fhenix/status/2131130716293595528> (the post and its attached article "CoFHE Security Incident Report")
- **Source type:** operator
- **Confidence:** reported
- **Evidence:** The operator states the cause in one sentence: acceptance of malformed encrypted inputs, due to a gap in the documentation version used to integrate a third-party ZK verification function. Its remediation ("Every encrypted input now undergoes complete format validation, rather than relying solely on ZK proof verification") is consistent with that. The statement is a short summary published before the promised technical report, so OAK holds it at `reported`, not `confirmed`. Not public: the third-party function, which input property was malformed, the contracts and chain, the attack transactions, the attacker address, and what the \$66,000 was paid in. The mapping to T9.015 is provisional for the same reason.

## Public references

- `[fhenixreport2026]` — Fhenix on X, "CoFHE Security Incident Report" (2026-12-10), read through api.fxtwitter.com: <https://x.com/fhenix/status/2131130716293595528>
