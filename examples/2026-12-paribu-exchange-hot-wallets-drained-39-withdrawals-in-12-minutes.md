# Paribu — hot wallets drained by 39 unauthorized withdrawals in 12 minutes, entry undisclosed — Paribu (Turkish exchange) / Ethereum, Arbitrum and ~10 other chains — 2026-12-22

**Loss:** **~\$13.58M** from Paribu's hot wallets in 39 transactions (the exchange's CEO gives "about \$13.6M"; SlowMist's tracker records \$13.18M). The exchange states that user funds are safe and that it will bear the whole loss. About \$9.9M sat unmoved in 17 Ethereum wallets at the time of the CEO's update; Lookonchain reports that most of the proceeds were swapped to 6,719 ETH (\$10.18M). No recovery or freeze is reported.

**OAK Techniques observed:** **OAK-T11.014** (Operator Privileged-Key Compromise — *primary, inferred*). The exchange's hot wallets, which are operational treasury wallets held by the operator, sent out their balances to attacker-controlled addresses without the exchange's authorization. The operator has not said whether a signing key, a signing service or the withdrawal-approval path was compromised; the Technique page says that when the vector is unknown, T11.014 alone is the honest mapping. Nothing public establishes the entry step. See [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md). Not mapped, because no source states it: any entry Technique under T15, any key-storage defect (T11.011, T11.012).

**Attribution:** **unattributed.** Arkham labels a 42-address cluster "Paribu Hacker"; the exchange says its on-chain analytics partners have tagged the attacker addresses. No actor is named.

**Key teaching point:** **Enforce a per-window outflow cap and destination rules in the custody policy engine, outside the hot-wallet signing path, and set the cap far below the hot-wallet balance.** Paribu says its custody policy engine stopped the requests that came after the 39 that went through. That control worked after about \$13.6M had left; a tighter cap would have bounded the loss earlier.

## Summary

On 2026-12-22 Paribu's hot wallets sent assets to a spread of new addresses on many chains. The CEO says 39 transactions between 22:24 and 22:36 (Turkey time, UTC+3) removed about \$13.6M before Paribu Custody's policy engine stopped later requests. He posted that a small-scale security incident had hit a limited amount in hot wallets, that deposits and withdrawals were paused, and the next morning that withdrawals were reopening in stages and the loss would be covered in full. How the withdrawals were authorized is undisclosed; the CEO has promised a detailed findings report that is not yet published.

## Timeline (UTC)

**Entry** is undisclosed. **Execution** and **Response** times come from the CEO's posts, converted from Turkey time (UTC+3). **Money** comes from the CEO's post, Lookonchain and the images they carry.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-22 (undisclosed) | Entry: how the attacker obtained the ability to withdraw from the hot wallets is not public. | **T11.014** (inferred) |
| 2026-12-22 19:24–19:36 | 39 transactions take about \$13.6M out of the hot wallets across many chains. The CEO gives 22:24–22:36 local time; a relay of his post gives 03:24–03:36 Beijing time on 12-23, which is the same window. | **T11.014** |
| 2026-12-22 19:36 onward | The custody policy engine stops later requests that do not meet the operator's rules (CEO's statement). | response |
| 2026-12-22 21:17 | The CEO's first post: a small-scale incident affecting a limited amount in hot wallets; the source of the problem is understood; deposits and withdrawals are paused. | response |
| 2026-12-22 21:38 onward | 17 Ethereum wallets holding about \$9.9M do not move (CEO's update, as of 2026-12-23 10:28). | — |
| 2026-12-23 before 11:33 | Most of the proceeds are swapped to 6,719 ETH (\$10.18M), per Lookonchain, whose Arkham entity shows the cluster at 42 addresses. | — |
| 2026-12-23 10:28 | The CEO says withdrawals are reopening in stages, the whole loss will be covered by Paribu and the attacker addresses are tagged; SlowMist records that deposits had reopened. | response |

Key addresses: **undisclosed in full.** The CEO's flow image shows six recipient and consolidation addresses (\$1.69M on Arbitrum; \$1.55M, \$1.45M and \$1.17M across Ethereum, Chiliz and Dymension; 1,135.4 ETH and 777.7 ETH consolidations), but only in shortened form. OAK does not reproduce shortened addresses, because lookalike addresses are a live attack; add them in full when Paribu, Arkham or a tracer publishes them. Paribu's own hot-wallet addresses are undisclosed.

## Fund flow

OAK did not trace this flow. The only address material public is the shortened forms above, which cannot be resolved to full addresses by prefix on an explorer, so every edge is relayed from a source and no node carries an address.

```oak-flow
as_of: 2026-12-23T11:33Z
nodes:
  - {id: hot, chain: ethereum, role: victim-hot-wallet, label: "Paribu hot wallets (multi-chain; addresses undisclosed)"}
  - {id: rcv, chain: ethereum, role: attacker-receiver, label: "Recipient addresses, ~25 listed in the CEO's flow image (full addresses not published)"}
  - {id: eth, chain: ethereum, role: attacker-holding, label: "ETH consolidation addresses, 17 Ethereum wallets holding ~$9.9M (full addresses not published)"}
edges:
  - {from: hot, to: rcv, asset: "mixed tokens", amount: 13580000, time: 2026-12-22T19:30:00Z, technique: T11.014, verified: source, source: paribuceoflow2026}
  - {from: rcv, to: eth, asset: ETH, amount: 6719, time: 2026-12-23T11:33:00Z, verified: source, source: lookonchainparibu2026}
```

The first edge's amount is in USD and its time is the middle of the stated window. The second edge's time is the post time of Lookonchain's tweet, not a transaction time.

## Root-cause evidence

- **Technique:** OAK-T11.014
- **Source:** <https://x.com/yasinoral/status/2135683948722160051>; <https://hacked.slowmist.io/>; <https://x.com/lookonchain/status/2135700360576799028>
- **Source type:** operator
- **Confidence:** reported
- **Evidence:** The operator confirms the withdrawals, their size and the policy-engine stop; SlowMist's tracker (security-firm) records the method as "Unauthorized Hot Wallet Access". No source says how access was gained, so T11.014 is OAK's inference for an unknown vector, which is why this is not `confirmed`. SlowMist's entry reads: "unauthorized withdrawals from its hot wallets. On-chain analysis showed approximately $13.18 million transferred to multiple addresses." The CEO's follow-up (translated from Turkish) says about \$13.6M left the hot wallets in 39 transactions between 22:24 and 22:36 and that later requests breaking the set rules were stopped by the custody policy engine. Unknown: the entry step, whether a key or a signing or approval service was compromised, and the hot-wallet addresses. The CEO says a detailed findings report will follow.

## Public references

- `[paribuceo2026]` — Paribu CEO, first post, Turkish (2026-12-22): <https://x.com/yasinoral/status/2135484973595463911>
- `[paribuceoflow2026]` — Paribu CEO, update with flow image, Turkish (2026-12-23): <https://x.com/yasinoral/status/2135683948722160051>
- `[slowmistparibu2026]` — SlowMist Hacked, entry "Paribu" (2026-12-22): <https://hacked.slowmist.io/>
- `[lookonchainparibu2026]` — Lookonchain on X (2026-12-23): <https://x.com/lookonchain/status/2135700360576799028>
- `[bitcoinsistemiparibu2026]` — Bitcoin Sistemi, "Was Paribu Hacked? Alleged Transfer of \$12.8 Million in 11.5 Minutes" (read through a summarising fetch; relayed): <https://en.bitcoinsistemi.com/was-paribu-hacked-alleged-transfer-of-12-8-million-in-11-5-minutes/>
- `[kucoinparibu2026]` — KuCoin News flash relaying Odaily / ChainCatcher (read through a summarising fetch; relayed): <https://www.kucoin.com/news/flash/turkish-crypto-exchange-paribu-hot-wallet-hacked-13-6m-stolen>
