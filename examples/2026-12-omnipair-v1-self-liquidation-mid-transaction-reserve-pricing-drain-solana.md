# Omnipair V1 — the attacker liquidated their own borrow positions inside one transaction, which changed the reserves that price swaps, then traded at distorted prices across 26 pools — Omnipair V1 / Solana — 2026-12-14

**Loss:** **~\$165,000** from 26 pools by the operator's figure ("about $165k was taken from 26 pools"). CertiK's alert gives a different figure and pool count: "an estimated $155K across 27 Solana pools". The gap is unexplained in the sources read; RektRadar says only that the figures differ "by pool count and valuation method" (relayed, not a quote from either party). Recovery: undisclosed as of 2026-12-18. RektRadar relays a white-hat offer (return 90 percent by 2026-12-18 12:00 UTC, keep 10 percent); the offer post itself was not found and no outcome has been published in anything OAK could reach. Omnipair says "an LP recovery path" is "coming soon".

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *primary, provisional*. CertiK's account is that self-liquidation of the attacker's own borrow positions changed "the reserves used to price swaps", and that trades then ran at prices that differed by 16.8× inside one transaction. Which reserve variable the liquidation touched, and which check was missing, is undisclosed; OAK files the class with the MORE Markets self-liquidation case because the caller was entitled to every call and the pool mis-stated its own internal price. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md)). **OAK-T9.001** (Oracle Price Manipulation — *adjacent, not claimed*: Omnipair's own documentation describes pricing derived from on-chain pool state with EMA smoothing instead of an external oracle, so the price that was distorted is the pool's own. If the post-mortem shows an oracle or EMA input was moved, T9.001 may become primary.) No flash loan, bridge or key compromise is stated by any source.

**Attribution:** **unattributed** (CertiK names the attacker address [`FMQP49PYahLMyMmRKzLuJ3tM6KddWZ1JDhjTgUZLYc5X`](https://solscan.io/account/FMQP49PYahLMyMmRKzLuJ3tM6KddWZ1JDhjTgUZLYc5X); no identity or link to a known actor is published).

**Key teaching point:** **A swap must not be priced from reserves that a liquidation, run by the same account in the same transaction, can rewrite.** Either snapshot the pricing reserves before any liquidation in the transaction, or revert a swap whose effective price departs from the pool's smoothed price by more than a set bound. Both are inferred controls: the operator's root cause is not yet published.

## Summary

On 2026-12-14 an attacker drained Omnipair V1, a Solana protocol for borrowing against long-tail assets, from 26 pools (operator figure). The first on-chain transaction CertiK cites is dated 2026-12-14 21:34:17 UTC (read by OAK). Omnipair first posted that it was "actively investigating" and had set all V1 pools to reduce-only at 22:46 UTC, and on 2026-12-15 reported the loss, the reduce-only status and a report to SEAL 911. CertiK's analysis says the attacker liquidated their own V1 borrow positions, which changed the reserves used to price swaps, and extracted assets through trades at distorted prices. Omnipair has said a post-mortem is coming; none had been published when OAK looked on 2026-12-18.

## Timeline (UTC)

**Flaw** (undisclosed) → **Preparation** (undisclosed) → **Take** (self-liquidation, then swaps) → **Money** (USDC out to five counterparties) → **Response**. On-chain times are read by OAK from Solana RPC; response times are from the posts.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-14 (release date and flawed code path undisclosed) | V1 pool pricing read reserves that a liquidation could change within the same transaction (CertiK's account; the operator has not confirmed it). | **T9.016** |
| Before 2026-12-14 21:34 (undisclosed) | The attacker opened borrow positions in V1 pools that they later liquidated themselves. Funding and set-up transactions are undisclosed. | — |
| 2026-12-14 21:34:17, tx [`UeJjxPWWsjoqCdeXpCK8AfErdt5w2vJ55HRSE8Lnemd4PttfwY4a7CSuvY8qAo4AcxtgugJQmuY2dyuxFYE37p7`](https://solscan.io/tx/UeJjxPWWsjoqCdeXpCK8AfErdt5w2vJ55HRSE8Lnemd4PttfwY4a7CSuvY8qAo4AcxtgugJQmuY2dyuxFYE37p7) | The transaction CertiK cites for TRCH1, in which "effective swap prices differed by 16.8×". OAK read three inflows to the attacker address: 11,093.963074 USDC and 26,264.963771 USDC, plus 58,226.6975562 of token `DeatoN4UYU2B658Lh4ZV1VXy1u2ros32UEwnAtCRv4nB`, all from account `CsGD9kfDEAeo49PNK8UuJ83kjEfFY4YVwAcKCAV3bJe7` (role unlabelled). That the account is an Omnipair pool is not confirmed. | **T9.016** |
| 2026-12-14 22:32 to 23:38 | Repeated transactions: pool accounts send SOL and long-tail tokens to the attacker address (about 728 SOL received in the window OAK read; the listing is a page of the most recent 166 transfers and starts at 22:32, so earlier ones are not counted). | **T9.016** |
| 2026-12-14 22:36:15, tx [`4ANzt5KakXd3LWjX6FQpzpQfDPP9qjvpNFGWTSfCvKxor5gMoubWhiL7hUjnwfr2Dn2t6rzJN46zsnZ3EVfgFtqU`](https://solscan.io/tx/4ANzt5KakXd3LWjX6FQpzpQfDPP9qjvpNFGWTSfCvKxor5gMoubWhiL7hUjnwfr2Dn2t6rzJN46zsnZ3EVfgFtqU) | The attacker address sent 36,288.675 USDC, 8,096.895 USDC and 5,564.43 USDC to three addresses and 50 USDC to a fourth (see Fund flow). | — |
| 2026-12-14 22:46:56 | Omnipair: it was "actively investigating" and had enabled reduce-only mode "across all Omnipair V1 pools". | response |
| 2026-12-14 23:03:28, tx [`5GVryqMyCiXzMk13kyEd5bcZGbVYw9JS5NXZ3rrhLPHm16Aqs9wQ8nRvR4hTLjaD1vGSdChVVq8cSquqphkhqChG`](https://solscan.io/tx/5GVryqMyCiXzMk13kyEd5bcZGbVYw9JS5NXZ3rrhLPHm16Aqs9wQ8nRvR4hTLjaD1vGSdChVVq8cSquqphkhqChG) | 37,007.955 USDC and 12,942.045 USDC out, plus 50 USDC. | — |
| 2026-12-14 23:27:42, tx [`2VqzTB8EYXvf6Sx7YPiDKoiNmUNQhFfUGDcYEi7qC3SxjjRa7YDzk2YaL5whCK1rAje6jbQemmu1e5X7JLNEU8jS`](https://solscan.io/tx/2VqzTB8EYXvf6Sx7YPiDKoiNmUNQhFfUGDcYEi7qC3SxjjRa7YDzk2YaL5whCK1rAje6jbQemmu1e5X7JLNEU8jS) | 81,444.859828 USDC to one address. | — |
| 2026-12-15 00:23 to 00:27 | About 37,616 USDC came back to the attacker address from pool-side accounts in many small and a few larger transfers, apparently the take from further pools. | **T9.016** |
| 2026-12-15 00:29:04, tx [`5ULJvWvSkup6ytpgLyWkdtKC5PyKsSTyq6nRjGxuUsEQhz8UMhqerf3gmsHjuuBCsBQU2X6pGRpmTxHU4E5SpqvW`](https://solscan.io/tx/5ULJvWvSkup6ytpgLyWkdtKC5PyKsSTyq6nRjGxuUsEQhz8UMhqerf3gmsHjuuBCsBQU2X6pGRpmTxHU4E5SpqvW) | 37,575.657331 USDC out to one address. The listing shows nothing further except a 0.000001 SOL dust receipt at 04:43. | — |
| 2026-12-15 04:54 and 04:57 | CertiK posts its analysis; Omnipair confirms "about $165k was taken from 26 pools", reduce-only for V1, a SEAL 911 report, and that a post-mortem and an LP recovery path are "coming soon". | response |
| 2026-12-18 12:00 (relayed) | White-hat deadline, as RektRadar relays it. Outcome undisclosed. | response |

Key addresses:

- Attacker (per CertiK) — [`FMQP49PYahLMyMmRKzLuJ3tM6KddWZ1JDhjTgUZLYc5X`](https://solscan.io/account/FMQP49PYahLMyMmRKzLuJ3tM6KddWZ1JDhjTgUZLYc5X)
- Source of the three inflows in the cited transaction — [`CsGD9kfDEAeo49PNK8UuJ83kjEfFY4YVwAcKCAV3bJe7`](https://solscan.io/account/CsGD9kfDEAeo49PNK8UuJ83kjEfFY4YVwAcKCAV3bJe7)
- USDC recipient, 81,444.859828 — [`FSq9JMnCHZWLustsyXM7s8BLyHsPqjH7HRVzir9eqh2b`](https://solscan.io/account/FSq9JMnCHZWLustsyXM7s8BLyHsPqjH7HRVzir9eqh2b)
- USDC recipient, 37,575.657331 — [`5Pg7sfWsseqqC98TafmsXLUykQs6rzEUf4XDwRcMfCjW`](https://solscan.io/account/5Pg7sfWsseqqC98TafmsXLUykQs6rzEUf4XDwRcMfCjW)
- USDC recipient, 37,007.955 — [`EHcege7dok1iYs7SxL2XzDPvhg6XzMVcx2V5SkMUurJP`](https://solscan.io/account/EHcege7dok1iYs7SxL2XzDPvhg6XzMVcx2V5SkMUurJP)
- USDC recipient, 36,288.675 — [`FkEB6uvyzuoaGpgs4yRtFtxC4WJxhejNFbUkj5R6wR32`](https://solscan.io/account/FkEB6uvyzuoaGpgs4yRtFtxC4WJxhejNFbUkj5R6wR32)
- USDC recipient, 21,038.94 across two transactions — [`HBDaV4ndLuVe6qK1vGCXReon4B1DJKa9UrbqP8cVqywx`](https://solscan.io/account/HBDaV4ndLuVe6qK1vGCXReon4B1DJKa9UrbqP8cVqywx)
- USDC recipient, 5,564.43 — [`8WFduUYU7iX94E3ZMejpTXi5TadKh9j5qp5ez5uSBJwa`](https://solscan.io/account/8WFduUYU7iX94E3ZMejpTXi5TadKh9j5qp5ez5uSBJwa)
- Omnipair program and pool accounts — undisclosed in the sources read (the docs page lists the program only in shortened form)

## Fund flow

Traced by OAK from Solana RPC on 2026-12-18 over the 166 transfers the explorer returned for the attacker address (2026-12-14 22:32 to 2026-12-15 04:43 UTC). The cited transaction at 21:34 is outside that page, so it is shown from its own read. About 219,025 USDC left the attacker address in the page; this is more than the loss both parties state because USDC also moved in and out in swaps, and OAK did not net it per pool. Onward movement from the six recipients is not traced by OAK. RektRadar relays that the operator traced funds "across Solana, Ethereum, BSC and Zcash" including deposits to exchanges; OAK has not seen that trace.

```oak-flow
as_of: 2026-12-18T00:00Z
nodes:
  - {id: src, chain: solana, address: CsGD9kfDEAeo49PNK8UuJ83kjEfFY4YVwAcKCAV3bJe7, role: unknown, label: "Source account of the three inflows in the cited transaction"}
  - {id: atk, chain: solana, address: FMQP49PYahLMyMmRKzLuJ3tM6KddWZ1JDhjTgUZLYc5X, role: attacker-eoa, label: "Attacker address (per CertiK)"}
  - {id: r1, chain: solana, address: FSq9JMnCHZWLustsyXM7s8BLyHsPqjH7HRVzir9eqh2b, role: unknown, label: "USDC recipient 81,444.86"}
  - {id: r2, chain: solana, address: 5Pg7sfWsseqqC98TafmsXLUykQs6rzEUf4XDwRcMfCjW, role: unknown, label: "USDC recipient 37,575.66"}
  - {id: r3, chain: solana, address: EHcege7dok1iYs7SxL2XzDPvhg6XzMVcx2V5SkMUurJP, role: unknown, label: "USDC recipient 37,007.96"}
  - {id: r4, chain: solana, address: FkEB6uvyzuoaGpgs4yRtFtxC4WJxhejNFbUkj5R6wR32, role: unknown, label: "USDC recipient 36,288.68"}
  - {id: r5, chain: solana, address: HBDaV4ndLuVe6qK1vGCXReon4B1DJKa9UrbqP8cVqywx, role: unknown, label: "USDC recipient 21,038.94"}
  - {id: r6, chain: solana, address: 8WFduUYU7iX94E3ZMejpTXi5TadKh9j5qp5ez5uSBJwa, role: unknown, label: "USDC recipient 5,564.43"}
edges:
  - {from: src, to: atk, asset: USDC, amount: 37358.926845, tx: UeJjxPWWsjoqCdeXpCK8AfErdt5w2vJ55HRSE8Lnemd4PttfwY4a7CSuvY8qAo4AcxtgugJQmuY2dyuxFYE37p7, time: 2026-12-14T21:34:17Z, technique: T9.016, verified: oak}
  - {from: atk, to: r4, asset: USDC, amount: 36288.675, tx: 4ANzt5KakXd3LWjX6FQpzpQfDPP9qjvpNFGWTSfCvKxor5gMoubWhiL7hUjnwfr2Dn2t6rzJN46zsnZ3EVfgFtqU, time: 2026-12-14T22:36:15Z, verified: oak}
  - {from: atk, to: r5, asset: USDC, amount: 8096.895, tx: 4ANzt5KakXd3LWjX6FQpzpQfDPP9qjvpNFGWTSfCvKxor5gMoubWhiL7hUjnwfr2Dn2t6rzJN46zsnZ3EVfgFtqU, time: 2026-12-14T22:36:15Z, verified: oak}
  - {from: atk, to: r6, asset: USDC, amount: 5564.43, tx: 4ANzt5KakXd3LWjX6FQpzpQfDPP9qjvpNFGWTSfCvKxor5gMoubWhiL7hUjnwfr2Dn2t6rzJN46zsnZ3EVfgFtqU, time: 2026-12-14T22:36:15Z, verified: oak}
  - {from: atk, to: r3, asset: USDC, amount: 37007.955, tx: 5GVryqMyCiXzMk13kyEd5bcZGbVYw9JS5NXZ3rrhLPHm16Aqs9wQ8nRvR4hTLjaD1vGSdChVVq8cSquqphkhqChG, time: 2026-12-14T23:03:28Z, verified: oak}
  - {from: atk, to: r5, asset: USDC, amount: 12942.045, tx: 5GVryqMyCiXzMk13kyEd5bcZGbVYw9JS5NXZ3rrhLPHm16Aqs9wQ8nRvR4hTLjaD1vGSdChVVq8cSquqphkhqChG, time: 2026-12-14T23:03:28Z, verified: oak}
  - {from: atk, to: r1, asset: USDC, amount: 81444.859828, tx: 2VqzTB8EYXvf6Sx7YPiDKoiNmUNQhFfUGDcYEi7qC3SxjjRa7YDzk2YaL5whCK1rAje6jbQemmu1e5X7JLNEU8jS, time: 2026-12-14T23:27:42Z, verified: oak}
  - {from: atk, to: r2, asset: USDC, amount: 37575.657331, tx: 5ULJvWvSkup6ytpgLyWkdtKC5PyKsSTyq6nRjGxuUsEQhz8UMhqerf3gmsHjuuBCsBQU2X6pGRpmTxHU4E5SpqvW, time: 2026-12-15T00:29:04Z, verified: oak}
```

The 58,226.6975562 `DeatoN4U…` tokens in the cited transaction are an unverified token and are not in the flow. About 728 SOL reached the attacker address in the page OAK read and only 0.5065 SOL left it (fees and dust), so the SOL position is unaccounted for here: balance not checked because the explorer tool does not support Solana balances.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/CertiKAlert/status/2132700925043347774>; <https://x.com/omnipair/status/2132701573134630996>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** One non-operator source states the mechanism: CertiK, in a same-day post. RektRadar repeats it and adds nothing independent. The operator confirms the exploit, the loss and the 26 pools but gives no mechanism and says a post-mortem is "coming soon"; none was found on X, the Omnipair docs or the Omnipair GitHub organisation (its program repository's last push is 2026-08-16) as of 2026-12-18. Not established: the flawed code path, whether the liquidation changed an EMA or only spot reserves, the program version exploited, what the 16.8× price spread was between, the pool list, the cause of the 26 versus 27 and \$165K versus \$155K gap, and the white-hat outcome. OAK has not reviewed Omnipair contract code. The Technique stays provisional: if the post-mortem describes a moved oracle input, T9.001 is the better primary.

## Public references

- `[omnipairx12026]` — Omnipair (X), reduce-only notice (2026-12-14): <https://x.com/omnipair/status/2132608306049126441>
- `[omnipairx22026]` — Omnipair (X), "Omnipair v1 was exploited on Dec 14" (2026-12-15): <https://x.com/omnipair/status/2132701573134630996>
- `[certikalert12026]` — CertiK Alert (X), loss estimate and attacker address: <https://x.com/CertiKAlert/status/2132699293886898642>
- `[certikalert22026]` — CertiK Alert (X), thread 1/, mechanism and TRCH1 transaction: <https://x.com/CertiKAlert/status/2132700925043347774>
- `[rektradar20261215]` — RektRadar, "Web3 Daily Exploits — 15 Dec 2026" (relays the mechanism, the white-hat offer and the multi-chain trace): <https://www.rektradar.xyz/web3-daily-exploits-15-dec-2026-dymension-lavarage-omnipair/>
- `[omnipairdocs]` — Omnipair docs, "Liquidations & Collateral Valuation": <https://docs.omnipair.fi/technical-breakdown/liquidations-debt-write-off>
