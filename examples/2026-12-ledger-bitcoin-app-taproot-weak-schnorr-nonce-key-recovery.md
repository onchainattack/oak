# Ledger Bitcoin app — Taproot signatures used a raw hardware-RNG nonce, so heavily reused bc1p addresses could have their private key recovered and were emptied — Ledger Bitcoin app (versions before 2.6.0) / Bitcoin — 2026-12-01

**Loss:** **~1.1 BTC** from **22 Taproot addresses** emptied between 2026-12-01 and 2026-12-10 (Galaxy Research on X: "22 Taproot addresses emptied Dec. 1-10 in a way that fits the reports." Total: "1.1 BTC, and it has not moved since taken."). Ledger has confirmed no loss figure and has not said whether it will compensate users (Cointelegraph, relayed by PiQ Markets). **Potential exposure, not loss:** Galaxy Research estimates about **1,211 BTC in about 52,000 Taproot addresses** that signed 55 or more inputs; this is an upper bound because public data cannot show which wallet signed.

**OAK Techniques observed:** **OAK-T11.004** (Insufficient-Entropy Key Generation — *primary, nearest fit, partial*). The weak randomness here was in the **per-signature nonce**, not in key generation: the seed phrase and the key were generated correctly, and Ledger says "Your secret recovery phrase is not affected". The OAK-T11.004 control still applies, because the defect is a signing-side randomness failure that lets an outsider compute a private key from public data with no compromise of the device, and the cure is likewise a migration to fresh keys. Per the fix itself, the old code called the Schnorr signer with `CX_RND_TRNG` (nonce from the hardware random-number generator alone); the fix switches to the BIP-340 default signing, which derives a synthetic nonce from the message and the key as well. See [`techniques/T11.004-insufficient-entropy-key-generation.md`](../techniques/T11.004-insufficient-entropy-key-generation.md). OAK has no separate Technique for signing-nonce weakness; [Lighter, 2026-11](2026-11-lighter-api-key-signing-nonce-reuse-public-pool-withdrawal.md) is filed under the same Technique as a partial fit.

**Attribution:** **unattributed** (Galaxy Research: "an unknown attacker"; no attacker address is published in the sources OAK read).

**Key teaching point:** **A signer that takes its Schnorr nonce from the hardware RNG alone makes every signature a data point toward the private key, so a Taproot address that has signed many times must be treated as burnt once the signer is known to be weak, and funds moved to a new seed.** The fix does not help coins already exposed, because the old signatures are on the public chain. Spreading spends over fresh addresses would have kept each key below the signature count the attack needs.

## Summary

Ledger's Bitcoin app signs Taproot (bc1p) spends with BIP-340 Schnorr signatures. In versions before 2.6.0 the nonce for each signature came straight from the device's hardware random-number generator. Galaxy Research is relayed (PiQ Markets, paraphrase) as saying the app drew nonces straight from the hardware random-number generator, skipping the BIP-340 safer method, and the fix in the app's public repository confirms the old call used `CX_RND_TRNG`. A weak nonce lets someone holding enough signatures from one key solve for that key. Reported thresholds: Alex Hanley reproduced the recovery on a Nano S+ running app 2.4.6 and is relayed (PiQ Markets, paraphrase) as showing that about 50 spends from one address can expose its key; SlowMist's Yu Xian is relayed (BlockBeats via KuCoin, paraphrase) as saying more than 50 signatures may suffice.

Robert Clarke (Satflow) wrote on 2026-12-10 that he had spent "the past several days" helping people whose Taproot addresses were emptied, that "only the Taproot address was taken" while other addresses from the same seed were untouched, and that he had sent Ledger's security team technical details and proof. Galaxy Research followed on 2026-12-11 with 22 emptied addresses and the 1,211 BTC exposure estimate. Ledger published its notice on 2026-12-11 at 09:40 UTC. The code change had been merged on 2026-10-19 and shipped in Bitcoin app 2.6.0 on 2026-11-12, so users who updated before the thefts began were already covered. Updating after having signed does not help, because the signatures that leak the key are already public.

## Timeline (UTC)

Stages: **Flaw** (weak nonce in the app), **Preparation** (undisclosed), **Take** (22 addresses emptied), **Money** (not moved), **Response** (fix, researcher warnings, vendor notice). Times are those of the cited posts and the GitHub record; the on-chain times and transactions of the thefts are undisclosed.

| When | What happened | OAK |
|---|---|---|
| Before 2026-10-08 (start undisclosed) | **The flaw.** Bitcoin app versions before 2.6.0 call the Schnorr signer with `CX_ECSCHNORR_BIP0340 \| CX_RND_TRNG`, so the nonce depends on the hardware RNG alone (diff of [PR 574](https://github.com/LedgerHQ/app-bitcoin/pull/574)). How long this had been the behaviour is undisclosed. Each spend from a reused Taproot address adds one signature on the public chain. | **T11.004** |
| 2026-10-08 → 10-19 | PR 574, "Improve BIP-340 conformance", is opened 2026-10-08 14:56 and merged 2026-10-19 07:06. It adds BIP-340 default signing ("a synthetic nonce from both the message and auxiliary randomness (instead of only relying on the TRNG)") and a verify-before-release step. | response |
| 2026-11-12 | Bitcoin app **2.6.0** is released. Ledger's changelog for 2.6.0 lists MuSig2, BIP-322 and locktime changes and does not mention the Taproot issue (Cointelegraph, relayed by PiQ Markets, paraphrase: the changelog makes no mention of the Taproot vulnerability). Whether Ledger knew of the exploitability when shipping is undisclosed. | response |
| Before 2026-12-01 (undisclosed) | **Signatures are collected and keys recovered.** Who, how many addresses scanned and with which tool are undisclosed. Addresses with many signed inputs (Galaxy: "Each had signed 61+ inputs") are the ones hit. | **T11.004** |
| 2026-12-01 → 12-10 | **Take.** 22 Taproot addresses are emptied, about 1.1 BTC in total (Galaxy Research). Attacker address, victim addresses and transaction ids are undisclosed. | **T11.004** |
| 12-10 22:32 | Robert Clarke warns on X: devices older than Ledger OS 2.6.0 "can potentially compromise the Taproot private key under certain conditions"; "Ledger has not yet publicly confirmed the issue". He says a write-up will follow "once people have had time to move". | response |
| 12-11 00:55 | Developer Alex Hanley: "Confirmed and reproduced on a Ledger Nano S+ (Bitcoin app 2.4.6).". | response |
| 12-11 05:14 | Galaxy Research posts the 22-address count, the 1.1 BTC total and a "~1,200 BTC" potential exposure, and offers free tracing to victims. | response |
| 12-11 | SlowMist's Yu Xian confirms the weak nonce in versions below 2.6.0 (relayed by BlockBeats via KuCoin). | response |
| 12-11 09:40 | **Ledger's notice** on X: update to 2.6.0, then move Taproot funds, preferably to a new seed; "The next address in the same Taproot account is not enough." Nano S users are told to move to a Native SegWit account. | response |
| As of 12-11 | The 1.1 BTC "has not moved since taken" (Galaxy Research). Further movement is undisclosed. | — |

Key addresses:

- Attacker — undisclosed (none published in the sources read).
- Victim Taproot addresses (22) — undisclosed; Galaxy Research asks victims to send addresses to its researchers, and has not published the list in the sources read.
- Fix — [`92d330c20f19185ca2f55970331516a19c9c43b5`](https://github.com/LedgerHQ/app-bitcoin/commit/92d330c20f19185ca2f55970331516a19c9c43b5), the merge commit of PR 574 (a git commit, not a Bitcoin address).

## Fund flow

Nothing on-chain is public: no victim or attacker address and no transaction id appear in any source OAK read, so OAK cannot trace the funds. The one hop below is relayed from Galaxy Research.

```oak-flow
as_of: 2026-12-11T12:00Z
nodes:
  - {id: vic, chain: bitcoin, role: victim, label: "22 Taproot (bc1p) addresses, addresses undisclosed"}
  - {id: atk, chain: bitcoin, role: attacker-holding, label: "Attacker address(es), undisclosed; funds unmoved per Galaxy Research"}
edges:
  - {from: vic, to: atk, asset: BTC, amount: 1.1, time: 2026-12-10T23:59:59Z, technique: T11.004, verified: source, source: galaxy22addr2026}
```

The edge time is the last day of the reported window (2026-12-01 to 2026-12-10), not a transaction time.

## Root-cause evidence

- **Technique:** OAK-T11.004
- **Source:** <https://x.com/Ledger/status/2131323321278943706>; <https://github.com/LedgerHQ/app-bitcoin/pull/574>; <https://x.com/robertjfclarke/status/2131155113192329631>; <https://x.com/glxyresearch/status/2131256214767984912>; <https://kucoin.com/news/flash/slowmist-confirms-ledger-s-old-bitcoin-app-has-taproot-signature-vulnerability>
- **Source type:** independent-researcher
- **Confidence:** corroborated
- **Evidence:** The operator confirms the scope ("If you use Bitcoin Taproot (bc1p) and have sent bitcoin from an address using a Ledger Bitcoin app older than 2.6.0, treat the whole account as potentially at risk") and that the seed is unaffected, but has published no technical post-mortem and has not said in its notice what the flaw is. The mechanism comes from independent sources: a researcher who traced the thefts and sent proof to Ledger (Clarke), a reproduction on app 2.4.6 (Hanley), SlowMist's confirmation of a weak nonce, Galaxy's on-chain count, and the vendor's own public code change, whose diff shows `CX_RND_TRNG` replaced by BIP-340 default signing. That diff establishes what changed but not what was exploited: no source shows an actual key-recovery run against a stolen address, and Clarke's write-up is not yet published. It is therefore `corroborated`, not `confirmed`. Sources disagree or are unclear on three points. The recovery threshold is "about 50" (Hanley), "possibly more than 50" (SlowMist) and a 55-input cut-off used for Galaxy's estimate; Galaxy's 22 emptied addresses each signed 61 or more inputs. The Crypto Times article says Ledger OS 2.6.0 was released in November 2025, which conflicts with Ledger's changelog (Bitcoin app 2.6.0 dated 12-11-2026, day-month-year); OAK uses the changelog. The 1,211 BTC figure depends on the cut-off: Galaxy's 30-input cut-off gives 1,764 BTC and its 70-input cut-off gives 1,103 BTC across about 45,000 addresses (relayed by PiQ Markets, an AI-aggregated site; Galaxy's full report was not reached). Not established: the attacker's tooling, how many addresses were scanned, the exact count of signatures needed, and when the flaw was introduced.

## Public references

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
