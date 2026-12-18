# Ledger OS — biased random-number function (six fixed low bits) used directly as the Schnorr signature nonce, so keys of heavily reused Taproot addresses could be recovered — Ledger OS and apps (Bitcoin Taproot, Kaspa, Qtum, Acre, Babylon Vault, Core, Hashi, Solar) / Bitcoin, Kaspa — 2026-12-01

**Loss:** **~1.1 BTC** from **22 Taproot addresses** emptied between 2026-12-01 and 2026-12-10 (Galaxy Research on X: "22 Taproot addresses emptied Dec. 1-10 in a way that fits the reports." Total: "1.1 BTC, and it has not moved since taken."). Ledger's technical report states no loss figure and no compensation decision. **Potential exposure, not loss:** Galaxy Research estimates about **1,211 BTC in about 52,000 Taproot addresses** that signed 55 or more inputs; this is an upper bound because public data cannot show which wallet signed. Kaspa, Qtum, Acre, Babylon Vault, Core, Hashi and Solar apps were also affected; no theft from them is reported in the sources OAK read.

**Correction (2026-12-18):** An earlier version of this file said the Bitcoin app took the nonce from the hardware RNG alone (`CX_RND_TRNG`) and that this was the cause. That was wrong. Ledger's technical report of 2026-12-15 puts the flaw in Ledger OS: a random-number function whose output was biased, and the true random number generator was not affected. App 2.6.0 (November) closed the hole for Bitcoin only as a side effect of an unrelated hardening change. Scope is wider than the Bitcoin app. This file now follows the report.

**OAK Techniques observed:** **OAK-T11.004** (Insufficient-Entropy Key Generation — *primary, nearest fit, partial*). The defective randomness was in the **per-signature nonce**, not in key generation: Ledger says the Secret Recovery Phrases were not affected. Per Ledger: "The cx_bn_rng() API returned values whose 6 lowest bits were always 000001, and some apps used those values directly as signature nonces." Every signature therefore leaked a few bits of the key, and someone holding enough signatures from one key could recover it from public chain data, with no compromise of the device. T11.004 is the nearest fit because the failure is a randomness defect that lets an outsider compute a private key offline and the cure is migration to fresh keys; it is partial because the nonce, not key generation, was weak. See [`techniques/T11.004-insufficient-entropy-key-generation.md`](../techniques/T11.004-insufficient-entropy-key-generation.md). OAK has no separate Technique for signing-nonce weakness; [Lighter, 2026-11](2026-11-lighter-api-key-signing-nonce-reuse-public-pool-withdrawal.md) is filed under the same Technique as a partial fit.

**Attribution:** **unattributed** (Galaxy Research: "an unknown attacker"; no attacker address is published in the sources OAK read).

**Key teaching point:** **Never let a signer use a bare random-number-generator output as the signature nonce: derive it from the key and the message as well (BIP-340 synthetic nonce) and run statistical bias tests on every OS randomness function, because a few fixed bits per signature are enough to recover a key once the same key has signed many times.** Updating the signer does not help coins already exposed, because the old signatures are on the public chain; the exposed key must be retired and funds moved to a new seed.

## Summary

Ledger OS has a function, `cx_bn_rng()`, that returns a random number between 1 and n-1. Per Ledger's technical report it asks for 40 random bytes, but the big-number interface rounds that up to a 64-byte number; the function "loaded its 40 random bytes as the most significant bytes of that number and never filled the remaining 24", which stayed zero. It then reduced modulo n-1 and added 1. For secp256k1, n-1 is divisible by 64, so the result always had its six lowest bits equal to `000001`. Most uses inside the OS were unaffected because the value cancels out; "Only apps that used Schnorr signatures in random-nonce mode were affected", where it was used directly as the nonce. Ledger lists as affected Bitcoin Taproot (app 2.5.1 and earlier on all products except Nano S, and 2.2.9 on Nano S), Kaspa, Qtum, Acre, Babylon Vault, Core, Hashi and Solar, and as not affected "Secret Recovery Phrases and the hardware true random number generator (TRNG)".

Robert Clarke (Satflow) wrote on 2026-12-10 that he had spent "the past several days" helping people whose Taproot addresses were emptied, that "only the Taproot address was taken" while other addresses from the same seed were untouched, and that he had sent Ledger's security team technical details and proof. Galaxy Research followed on 2026-12-11 with 22 emptied addresses and the 1,211 BTC exposure estimate. Reported recovery thresholds: Alex Hanley reproduced the recovery on a Nano S+ running app 2.4.6 and is relayed (PiQ Markets, paraphrase) as showing that about 50 spends from one address can expose its key; SlowMist's Yu Xian is relayed (BlockBeats via KuCoin, paraphrase) as saying more than 50 signatures may suffice. Ledger fixed the OS on 2026-12-11 so that the function fills the whole working number with random bytes.

The Bitcoin app change of 2026-11-12 (PR 574, app 2.6.0, synthetic nonces and signature checking) was, per Ledger, "not a response to this issue"; it was general hardening "made before we knew about the bias". It happened to stop Bitcoin signatures depending on the biased function: "For Bitcoin, app 2.6.0 and later already used synthetic nonces and did not depend on this function for signatures." Updating after having signed does not help, because "Addresses that signed transactions before the update are still exposed".

On 2026-12-11 and after, a third party, unlost.money, moved funds from exposed addresses into custody addresses it publishes (see Fund flow). OAK records this as a fund disposition, not as an attack step.

## Timeline (UTC)

Stages: **Flaw** (biased OS function), **Preparation** (undisclosed), **Take** (22 addresses emptied), **Money** (not moved; third-party custody sweep of exposed funds), **Response** (hardening, report, fix, advisories). Times from Ledger's report are given there in CET and converted here to UTC (CET minus one hour); other times are those of the cited posts and the GitHub record. The on-chain times and transactions of the thefts are undisclosed.

| When | What happened | OAK |
|---|---|---|
| Before 2026-10-08 (start undisclosed) | **The flaw.** `cx_bn_rng()` in Ledger OS returns values whose six lowest bits are always `000001` (40 random bytes in a 64-byte number, reduction modulo n-1, then +1). Apps that use it directly as the Schnorr nonce (Bitcoin Taproot app 2.5.1 and earlier, Kaspa, Qtum, Acre, Babylon Vault, Core, Hashi, Solar) leak key bits with each signature. When the OS defect was introduced is undisclosed. | **T11.004** |
| 2026-10-08 → 10-19 | PR 574, "Improve BIP-340 conformance", is opened 2026-10-08 14:56 and merged 2026-10-19 07:06. It adds BIP-340 default signing ("a synthetic nonce from both the message and auxiliary randomness (instead of only relying on the TRNG)") and a verify-before-release step. Ledger says this was made before it knew about the bias. | response |
| 2026-11-12 | Bitcoin app **2.6.0** is released: "The Bitcoin app switches to synthetic nonces and checks produced signatures before sending them", as "a general security hardening update". It closes the Bitcoin Taproot case incidentally; other affected apps stay exposed. The changelog does not mention the Taproot issue (Cointelegraph, relayed by PiQ Markets, paraphrase). | response |
| Before 2026-12-01 (undisclosed) | **Signatures are collected and keys recovered.** Who, how many addresses scanned and with which tool are undisclosed. Addresses with many signed inputs (Galaxy: "Each had signed 61+ inputs") are the ones hit. | **T11.004** |
| 2026-12-01 → 12-10 | **Take.** 22 Taproot addresses are emptied, about 1.1 BTC in total (Galaxy Research). Attacker address, victim addresses and transaction ids are undisclosed. | **T11.004** |
| 12-10 19:00 | Robert Clarke contacts Ledger through its Bug Bounty Program (20:00 CET in Ledger's report). | response |
| 12-10 22:32 | Clarke warns on X (23:32 CET in Ledger's report; Ledger's internal investigation starts): devices older than Ledger OS 2.6.0 "can potentially compromise the Taproot private key under certain conditions"; "Ledger has not yet publicly confirmed the issue". | response |
| 12-11 00:55 | Developer Alex Hanley: "Confirmed and reproduced on a Ledger Nano S+ (Bitcoin app 2.4.6).". | response |
| 12-11 05:14 | Galaxy Research posts the 22-address count, the 1.1 BTC total and a "~1,200 BTC" potential exposure, and offers free tracing to victims. | response |
| 12-11 | SlowMist's Yu Xian confirms the weak nonce in versions below 2.6.0 (relayed by BlockBeats via KuCoin). | response |
| 12-11 09:40 | **Ledger's first advisory** on X (10:40 CET): update to 2.6.0, then move Taproot funds, preferably to a new seed; "The next address in the same Taproot account is not enough." Nano S users are told to move to a Native SegWit account. | response |
| 12-11 10:00 | Bitcoin app with synthetic nonces also released for Ledger Nano S (11:00 CET). | response |
| 12-11 12:47 | Root cause found and fixed; OS update tested internally (13:47 CET). | response |
| 12-11 15:54 | Other affected apps identified (16:54 CET). | response |
| 12-11 16:55 | Ledger OS released with updated apps on all devices; second advisory (17:55 CET). | response |
| 12-11 16:39 → 12-15 02:31 | **Third-party custody sweep, traced by OAK.** 41 transactions send 111,956,443 satoshi (1.11956443 BTC) into [`bc1q73epnz7qwq644v6vpk47u46dpwke7l24fexu70`](https://mempool.space/address/bc1q73epnz7qwq644v6vpk47u46dpwke7l24fexu70), an address published by unlost.money. 33 of the transactions spend only Taproot (bc1p) inputs (107,085,175 satoshi); the first receipt is 2026-12-11 16:39:32. Nothing has been spent from it (spent outputs: 0). | — |
| 12-15 | Ledger publishes its technical report: root cause, fix, statistical RNG tests with a report per OS release; it says it is working with on-chain investigation companies to track and, where feasible, freeze affected funds. | response |
| As of 12-11 | The 1.1 BTC "has not moved since taken" (Galaxy Research). Later movement was not checked by OAK because no attacker address is published. | — |

Key addresses:

- Attacker — undisclosed (none published in the sources read).
- Victim Taproot addresses (22) — undisclosed; Galaxy Research asks victims to send addresses to its researchers, and has not published the list in the sources read.
- unlost.money Bitcoin custody (third party, 31 Taproot owners per unlost.money) — [`bc1q73epnz7qwq644v6vpk47u46dpwke7l24fexu70`](https://mempool.space/address/bc1q73epnz7qwq644v6vpk47u46dpwke7l24fexu70)
- unlost.money Kaspa hot/memo custody — `kaspa:qze4ntamjhpsy4lw7esu0yja63g2dcq97sr8dkzf7fezld9lyuuu6uqr2347p` (OAK did not trace Kaspa; no explorer link configured)
- unlost.money Kaspa cold custody (71 owners per unlost.money) — `kaspa:qr760ctc2ygmpart0lae90v9hwhzu0klf7dp9x4tgp78mvd89k4c2gsxlf5fj`
- Fix — [`92d330c20f19185ca2f55970331516a19c9c43b5`](https://github.com/LedgerHQ/app-bitcoin/commit/92d330c20f19185ca2f55970331516a19c9c43b5), the merge commit of PR 574 (the November Bitcoin app hardening; a git commit, not a Bitcoin address).

**On-chain check of the custody address against Galaxy's 22 addresses.** OAK checked whether the funds in the unlost.money custody address are the funds Galaxy counts as emptied. The data shows: the address received nothing before 2026-12-11 16:39:32 UTC, which is after the 2026-12-01 → 12-10 window; the Taproot inputs come from 33 distinct bc1p addresses, mostly one source address per transaction; the Taproot total is 1.07085175 BTC, close to unlost.money's "1.07 BTC" while the whole address holds 1.11956443 BTC because it also took 0.034913 BTC from one P2PKH address and 0.01379968 BTC from seven P2WPKH addresses on 12-14 and 12-15. Whether any of these inputs are among Galaxy's 22 victim addresses cannot be checked because Galaxy has not published them. So the custody balance is not shown to be the stolen 1.1 BTC; the near match in amount is not evidence of identity.

## Fund flow

The thefts are not traceable from public sources (no victim or attacker address or transaction id). The custody edges are traced by OAK on Bitcoin; the Kaspa edge is relayed from unlost.money.

```oak-flow
as_of: 2026-12-18T12:00Z
nodes:
  - {id: vic, chain: bitcoin, role: victim, label: "22 Taproot (bc1p) addresses, addresses undisclosed"}
  - {id: atk, chain: bitcoin, role: attacker-holding, label: "Attacker address(es), undisclosed; funds unmoved per Galaxy Research"}
  - {id: exp, chain: bitcoin, role: victim, label: "Exposed bc1p addresses of 31 owners (33 input addresses seen), moved by owners via unlost.money"}
  - {id: exp2, chain: bitcoin, role: victim, label: "Exposed P2PKH and P2WPKH addresses, moved via unlost.money"}
  - {id: cust, chain: bitcoin, address: bc1q73epnz7qwq644v6vpk47u46dpwke7l24fexu70, role: intermediary, label: "unlost.money Bitcoin custody (third party)"}
  - {id: kas, chain: kaspa, role: victim, label: "Kaspa addresses of 71 owners exposed by legacy Ledger apps"}
  - {id: kcold, chain: kaspa, address: kaspa:qr760ctc2ygmpart0lae90v9hwhzu0klf7dp9x4tgp78mvd89k4c2gsxlf5fj, role: intermediary, label: "unlost.money Kaspa cold custody (third party)"}
edges:
  - {from: vic, to: atk, asset: BTC, amount: 1.1, time: 2026-12-10T23:59:59Z, technique: T11.004, verified: source, source: galaxy22addr2026}
  - {from: exp, to: cust, asset: BTC, amount: 1.07085175, tx: 0c22d849214ecf80e5e95bf3213c21eca03143eed930f0f23ff010d95bf6fc36, tx_count: 33, time: 2026-12-11T16:39:32Z, time_last: 2026-12-14T14:03:25Z, verified: oak}
  - {from: exp2, to: cust, asset: BTC, amount: 0.04871268, tx: 88ee87b3b98547408b089592a9aea999437af00a5c78a1684a68edc1db4bd44d, tx_count: 8, time: 2026-12-14T02:50:18Z, time_last: 2026-12-15T02:31:27Z, verified: oak}
  - {from: kas, to: kcold, asset: KAS, amount: 1590000000, verified: source, source: unlost2026}
```

The first edge's time is the last day of the reported window, not a transaction time. The second edge sums the 33 transactions whose inputs are all Taproot; `tx` is the first listed by the explorer. The third sums 1 P2PKH transaction (3,491,300 satoshi) and 7 P2WPKH transactions (1,379,968 satoshi); `tx` is one of the 7 P2WPKH transactions, and the P2PKH transaction is [`826b87067ddd9df230482a7bd5cd684346b921a7df8772e359570cca4d41a897`](https://mempool.space/tx/826b87067ddd9df230482a7bd5cd684346b921a7df8772e359570cca4d41a897). The Kaspa amount is unlost.money's "1.59B KAS" rounded as published; the 1.07 BTC and 1.59 billion KAS figures are unlost.money's own claims.

## Root-cause evidence

- **Technique:** OAK-T11.004
- **Source:** <https://www.ledger.com/blog-os-randomness-signatures-technical-report>; <https://github.com/LedgerHQ/app-bitcoin/pull/574>; <https://x.com/robertjfclarke/status/2131155113192329631>; <https://x.com/glxyresearch/status/2131256214767984912>; <https://unlost.money>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** Ledger, the operator, published a technical report on 2026-12-15 that names the code-level cause (the `cx_bn_rng()` output's six lowest bits were always `000001` because the 40 random bytes were loaded as the most significant bytes of a 64-byte number and the other 24 bytes stayed zero, then reduction modulo n-1 with +1), says which apps used the output as a Schnorr nonce, says which parts were not affected (Secret Recovery Phrases and the TRNG), and describes the fix ("The change fills the entire working number with random bytes"). Independent researchers had reproduced the key recovery before the report (Hanley on app 2.4.6) and Galaxy Research counted the emptied addresses; Ledger thanks Clarke, Galaxy and others for the analysis. That is why the confidence is `confirmed` and not `corroborated` as in the earlier version: the operator now documents the mechanism and the fix, and independent reproductions agree with it. Still open: how many signatures an attacker needs (about 50 per Hanley, "possibly more than 50" per SlowMist, a 55-input cut-off for Galaxy's estimate; Galaxy's emptied addresses each signed 61 or more inputs), the attacker's tooling, when the OS defect was introduced, and any compensation (undisclosed). The 1,211 BTC figure depends on the cut-off: Galaxy's 30-input cut-off gives 1,764 BTC and its 70-input cut-off gives 1,103 BTC across about 45,000 addresses (relayed by PiQ Markets, an AI-aggregated site; Galaxy's full report was not reached). The unlost.money figures are the custodian's own and were checked on-chain for Bitcoin only.

## Public references

- `[ledgertechreport2026]` — Ledger, "Ledger OS randomness and signatures: technical report" (2026-12-15): <https://www.ledger.com/blog-os-randomness-signatures-technical-report>
- `[unlost2026]` — unlost.money, Bitcoin and Kaspa rescue page (December 2026): <https://unlost.money>

- `[ledgernotice2026]` — Ledger (X), "Ledger security update: Bitcoin Taproot" (2026-12-11 09:40 UTC): <https://x.com/Ledger/status/2131323321278943706>
- `[ledgerpr574]` — LedgerHQ/app-bitcoin, pull request 574 "Improve BIP-340 conformance", opened 2026-10-08, merged 2026-10-19: <https://github.com/LedgerHQ/app-bitcoin/pull/574>
- `[ledgerchangelog2026]` — LedgerHQ/app-bitcoin-new, CHANGELOG, entry "[2.6.0] - 12-11-2026": <https://github.com/LedgerHQ/app-bitcoin-new/blob/master/CHANGELOG.md>
- `[clarkewarn2026]` — Robert Clarke (X), urgent warning (2026-12-10 22:32 UTC): <https://x.com/robertjfclarke/status/2131155113192329631>
- `[hanley2026]` — Alex Hanley (X), reproduction on Nano S+ app 2.4.6 (2026-12-11 00:55 UTC): <https://x.com/ap_hanley/status/2131191114774524308>
- `[galaxyexposure2026]` — Galaxy Research (X), potential exposure about 1,200 BTC (2026-12-11 05:14 UTC): <https://x.com/glxyresearch/status/2131256199534280881>
- `[galaxy22addr2026]` — Galaxy Research (X), 22 emptied addresses, 1.1 BTC (2026-12-11 05:14 UTC): <https://x.com/glxyresearch/status/2131256214767984912>
- `[slowmistkucoin2026]` — KuCoin News relaying BlockBeats, "SlowMist Confirms Ledger's Old Bitcoin App Has a Taproot Signature Vulnerability" (2026-12-11); Yu Xian's own post was not reached: <https://kucoin.com/news/flash/slowmist-confirms-ledger-s-old-bitcoin-app-has-taproot-signature-vulnerability>
- `[cryptotimes2026]` — The Crypto Times, "Ledger Taproot Flaw: Weak Bitcoin App Nonces Drain 22 Addresses, Leave 52,000 Exposed" (2026-12-11): <https://www.cryptotimes.io/2026/12/11/ledger-taproot-flaw-weak-bitcoin-app-nonces-drain-22-addresses-leave-52000-exposed/>
- `[piqgalaxy2026]` — PiQ Markets (AI-aggregated), "Galaxy Research flags Ledger app flaw that may expose 1,211 BTC" (2026-12-11), relayed figures only: <https://piqmarkets.com/story/galaxy-research-flags-ledger-app-flaw-that-may-expose-1-211-btc>
- `[piqledgerpatch2026]` — PiQ Markets (AI-aggregated), "Ledger says Bitcoin Taproot flaw was patched in November" (2026-12-11), relaying Cointelegraph: <https://piqmarkets.com/story/ledger-says-bitcoin-taproot-flaw-was-patched-in-november>
