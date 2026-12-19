# GalaChain — signature verifier trusted a caller-supplied type set and failed-transaction signatures stayed replayable, draining nine wallets — GalaChain / GALA + bridge — 2026-08-18

**Loss:** **~\$3M** (about 2.0 billion GALA plus roughly 37 other tokens from 9 wallets; the largest single transfer was 1,639,810,337.11548495 GALA), per [Gala's incident post](https://news.gala.com/gala/galachain-security-incident-18-august-2026/): "approximately 2.0 billion GALA and quantities of roughly 37 other tokens left nine wallets". The ~\$3M figure is from the press reports ([KuCoin News](https://www.kucoin.com/news/flash/galachain-hacker-exploited-failed-transactions-to-steal-3m-in-55-days)); Gala gives the loss in tokens only. Proceeds were bridged out and traced across four chains; recovery is not reported.

**OAK Techniques observed:** **OAK-T9.004** (Access-Control Misconfiguration — *primary*, nearest fit, operator-stated mechanism). Gala says the signed payload declared a signature type set for one operation while invoking another, so the signature covered different fields than the ones that directed execution. A second weakness let a failed transaction publish its signed payload without consuming its unique key, so old signatures stayed reusable. The check ran and the signatures were valid; the authorisation predicate was evaluated against the wrong scope. OAK has no Technique for signature scope not bound to the operation, or replay keys rolled back on failure; T10.003 (cross-chain replay) and T9.015 (degenerate-input verification bypass) do not describe it, and T10.002 is bridge-specific while the drain happened on GalaChain itself. See [`techniques/T9.004-access-control-misconfiguration.md`](../techniques/T9.004-access-control-misconfiguration.md). **OAK-T7.003** (Cross-Chain Bridge Laundering — secondary; Gala says proceeds were bridged out between 02:27 and 04:24 UTC and traced across four chains).

**Attribution:** **unattributed** (no address or identity is published in the sources read). Gala describes the attack as AI-driven, with reconnaissance and execution showing signs of AI-assisted tooling; Gala marks this as attested on internal records it has not published, and an independent write-up ([eGamers](https://egamers.io/galachains-3m-breach-how-55-days-of-failed-transactions-became-an-attackers-skeleton-key/)) is sceptical of it.

**Key teaching point:** **Derive the signed type set and scope from the operation actually being invoked, bind each signature to channel, contract and method with an expiry, and persist the replay key even when the operation fails.** A valid signature proves who signed, not what they agreed to; here a signature over one structure authorised a different call, and failures re-armed the signatures.

## Summary

On 2026-08-18 an attacker submitted 1,066 transactions over more than three hours, using 74 signatures harvested from failed transactions on the public ledger over the prior eight weeks, and emptied nine wallets. Gala's post (published 2026-09-14, current as of 2026-09-10) says the verifier accepted the type definitions sent with each request instead of deriving them from the invoked operation, and that a failing transaction published its signature but did not consume its unique key. Gala paused the bridge at 05:09:19 UTC and deployed a permanent fix at 06:27. Gala reports no evidence of key, seed-phrase or password compromise (attested, not published). Press coverage followed on 2026-09-18.

## Timeline (UTC)

Stages: **Flaw** (verifier scope and replay keys), **Take** (harvest and replay), **Money** (bridge-outs), **Response**. Times are from Gala's post, which labels each claim as ledger-, source- or attested-verifiable.

| When | What happened | OAK |
|---|---|---|
| Before 2026-08-18 (CertiK 2024 report flagged replay keys; defect still present at the Nov-Dec 2025 and Jan 2026 reviews, per Gala) | Verification took the type set from the caller's payload; a failed transaction published its signed payload without consuming its unique key. Gala's post says CertiK's Jan-Feb 2024 review included the finding "Potential for Replay Attacks due to Lack of Enforced Unique Transaction Keys", and that neither the Nov-Dec 2025 CertiK review nor the Jan 2026 Hashlock review identified the defective logic. | **T9.004** |
| Prior eight weeks to 2026-08-18 (oldest signature 55 days and 432,190 blocks before the attack) | Attacker harvested 74 signatures from failed transactions; Gala located 60 source transactions on chain, 57 with at least one failed inner operation. Gala says no phishing, social engineering or access to Gala systems was found (attested). | **T9.004** |
| 2026-08-18 02:21:54.694, block 10404040 | Largest account emptied in one transaction (1,639,810,337.11548495 GALA); 56 of 59 targeted account-token pairs were drained with the correct amount on the first attempt; 689 replay attempts overall. Gala gives the block, not the transaction hashes. | **T9.004** |
| 2026-08-18 02:27 to 04:24 | Bridge-outs executed; proceeds traced across four chains (addresses undisclosed by Gala). | T7.003 |
| 2026-08-18 05:09:19 | Bridge paused; later exit attempts rejected. | response |
| 2026-08-18 05:22:17 to 06:18:52 | Operator account roles revoked, then affected account roles; account lockdown completed 06:18:52. | response |
| 2026-08-18 06:27 | Permanent fix deployed to production: the type set for verification is no longer accepted from the caller; later added operation binding (`dtoOperation`), expiry (`dtoExpiresAt`), per-identity rate limits, balance-change alerts, manual review of large bridge-outs. | response |
| 2026-09-14 | Gala publishes its incident post; FBI IC3 complaint filed and preservation/freeze requests sent. | response |

Key addresses: **undisclosed.** Neither Gala's post nor the press articles read give an attacker, victim, or recipient address or a transaction hash; the ledger is at [explorer.galachain.com](https://explorer.galachain.com). OAK did not trace GalaChain (explorer.py does not cover it).

## Root-cause evidence

- **Technique:** OAK-T9.004
- **Source:** <https://news.gala.com/gala/galachain-security-incident-18-august-2026/>; <https://egamers.io/galachains-3m-breach-how-55-days-of-failed-transactions-became-an-attackers-skeleton-key/>; <https://www.kucoin.com/news/flash/galachain-hacker-exploited-failed-transactions-to-steal-3m-in-55-days>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** The operator itself states the mechanism: verification established authenticity rather than scope, the payload declared a signature type set for one operation while invoking another, and a failed transaction published its signed payload without consuming its unique key. Gala marks the verification weakness and the signature-harvest figures as ledger-verifiable and the no-key-compromise and AI-tooling statements as attested on unpublished records. Gala: "The payload declared a signature type set for one operation while invoking another, so the fields that directed the transfer were never covered by the signature the account holder had produced." and "A transaction that fails publishes its signed payload but does not consume its unique key — so it remains submittable." The fix: "The type set used for verification is no longer accepted from the caller." Gala tags the mechanism `source` (checkable in github.com/GalaChain/sdk) and the transfers `ledger`. OAK read the post directly on 2026-12-19; OAK has not checked the SDK commit history or the GalaChain ledger. The `TransferToken`-while-`AddLiquidity` example (about 1.64 billion GALA) comes from the eGamers write-up of the postmortem. Unknown: attacker identity, addresses, transaction hashes, and fund disposition.

## Public references

- `[gala2026]` — Gala, "GalaChain Security Incident (18 August 2026)" (2026-09-14): <https://news.gala.com/gala/galachain-security-incident-18-august-2026/>
- `[egamers2026]` — eGamers, "GalaChain's \$3M breach: how 55 days of failed transactions became an attacker's skeleton key" (2026-09-18): <https://egamers.io/galachains-3m-breach-how-55-days-of-failed-transactions-became-an-attackers-skeleton-key/>
- `[kucoin2026]` — KuCoin News flash, "GalaChain hacker exploited failed transactions to steal \$3M in 55 days": <https://www.kucoin.com/news/flash/galachain-hacker-exploited-failed-transactions-to-steal-3m-in-55-days>
- `[kucoin2026b]` — KuCoin News flash, "GalaChain hacker drains \$3M using 55-day-old failed transaction signatures": <https://www.kucoin.com/news/flash/galachain-hacker-drains-3m-using-55-day-old-failed-transaction-signatures>
