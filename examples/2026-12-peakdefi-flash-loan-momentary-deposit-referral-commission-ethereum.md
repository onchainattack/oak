# PeakDeFi — referral commission computed on a flash-loaned deposit that was withdrawn in the same transaction — PeakDeFiFund / Ethereum — 2026-12-04

**Loss:** **~\$33.8K** (33,819.894047 USDC paid out of the fund as referral commission, per the Rektradar brief, which relays SlowMist; Defimon: "Loss ~\$33.8K"). Roughly half of it went to the attacker's referrer contract and half to its up-line. The attacker's net after swaps was about 15,219 USDC plus ~1.07 ETH (per Defimon and Rektradar). No recovery, pause or statement by the operator was found as of 2026-12-09 (undisclosed).

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *primary*, per Defimon and SlowMist as relayed by Rektradar). The fund's referral-commission logic (`peakReferralRedeemCommissionForCycle`) weighted the referrer by token balance at the moment of redemption, and a `nextPhase()` call set the cycle snapshot to the current block. A deposit that existed for one transaction therefore counted as if it had been held for a full cycle. The caller was entitled to every call; the books were wrong. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md). **OAK-T9.002** (Flash-Loan-Enabled Exploit — enabling: a 50M USDC Morpho flash loan supplied the inflated balance). **OAK-T7.001** (Mixer-Routed Hop, Tornado Cash — gas funding before the attack, and 10 ETH deposited to the Tornado router after it, traced by OAK).

**Attribution:** **unattributed** (attacker EOA [`0x72aee6fc4cd538001ad3d30d7b5df2ba6f5097d9`](https://etherscan.io/address/0x72aee6fc4cd538001ad3d30d7b5df2ba6f5097d9); no source attributes it to a named actor).

**Key teaching point:** **Pay referral and reward commission only on balances that were held across a snapshot taken in an earlier block.** The commission here was computed from a balance that existed for one transaction, so a flash loan bought a 99.9692% share of the prior cycle's commission pool (per SlowMist, as relayed by Rektradar).

## Summary

On 2026-12-04 the attacker's contract flash-borrowed 50M USDC from Morpho, deposited it into the PeakDeFiFund at [`0x07cdb44fa1e7eceb638c12a3451a3dc9ce1400e4`](https://etherscan.io/address/0x07cdb44fa1e7eceb638c12a3451a3dc9ce1400e4) via `depositUSDC()` and registered a fresh contract it controlled as referrer. The fund then paid referral commission on that momentary balance, 33,819.894047 USDC, through the PeakReward router. The attacker withdrew the full 50M USDC, repaid Morpho and swapped part of the proceeds to ETH, all in one transaction. DefimonAlerts reported it on X; SlowMist's analysis is relayed by Rektradar. The operator's own account was not readable (see below).

## Timeline (UTC)

Stages: **Flaw** (commission keyed to a momentary balance) → **Preparation** (gas funding) → **Take** (one transaction) → **Money** (swaps, Tornado) → **Response**. Times of on-chain events are from Blockscout via `tools/explorer.py`.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-04 (deployment date undisclosed) | PeakDeFiFund's referral-commission logic trusted the referrer's balance at redemption time rather than a balance that persisted from an earlier snapshot ("the commission math trusts the referrer's balance at redemption time", Defimon). | **T9.016** |
| 2026-12-04 11:47:47 | Preparation: the attacker EOA receives 0.9936189 ETH from the Tornado Cash 1 ETH pool, tx [`0x488db7a770c8b149fef544b25a792455fe4cb5e5f4ce57c5bb8fd3d6d5398f15`](https://etherscan.io/tx/0x488db7a770c8b149fef544b25a792455fe4cb5e5f4ce57c5bb8fd3d6d5398f15) (traced by OAK). | T7.001 |
| 2026-12-04 12:40:11 | Execution, block 26556847, tx [`0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7`](https://etherscan.io/tx/0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7), sent by the attacker EOA to the attack contract. Morpho (`0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb`) lends 50,000,000 USDC; the contract deposits it into the fund and receives SHARE tokens, while the referrer contract is minted PRT tokens; the fund pays 33,819.894047 USDC to the PeakReward router, which splits it 16,909.947023 to the referrer contract and 16,909.947024 to the up-line; the tokens are burned; the fund returns 50,000,000 USDC; Morpho is repaid (all traced by OAK from the token transfers). SlowMist, as relayed: `nextPhase()` set cycle 19's snapshot to the current block so the minted tokens counted before the withdrawal burned them. | **T9.016**, **T9.002** |
| 2026-12-04 12:40:11 | Same transaction: the referrer contract forwards 16,909.947023 USDC to the attack contract, which swaps 1,690.994702 USDC for 1.0677478726116112 WETH on Uniswap V3 and sends 15,218.952321 USDC to the attacker EOA (traced by OAK). | — |
| 2026-12-04 12:54:35 | The EOA swaps the 15,218.952321 USDC for 9.62151777 ETH on Uniswap V3, tx [`0x75dfeaacfc2db29797d7ba46c1f7395ade4d836df58f29eef3f25bef835bde07`](https://etherscan.io/tx/0x75dfeaacfc2db29797d7ba46c1f7395ade4d836df58f29eef3f25bef835bde07) (traced by OAK). | — |
| 2026-12-04 17:14:35 | The EOA sends 10 ETH to the Tornado Cash router, tx [`0xa91272fdbb93e4ed3593f59b1d68c8525db4afdc3cd8d83465e401fdbca85478`](https://etherscan.io/tx/0xa91272fdbb93e4ed3593f59b1d68c8525db4afdc3cd8d83465e401fdbca85478) (traced by OAK). | T7.001 |
| 2026-12-04 onward | Response: no operator statement, pause, post-mortem or bounty offer found (Rektradar, relayed: none available at the brief's cutoff; OAK did not find one by 2026-12-09). Undisclosed. | response |

Key addresses:

- Attacker EOA — [`0x72aee6fc4cd538001ad3d30d7b5df2ba6f5097d9`](https://etherscan.io/address/0x72aee6fc4cd538001ad3d30d7b5df2ba6f5097d9)
- Attack contract — [`0x820bad10a48bb433b9fc06a94e32d6c1bb450c4d`](https://etherscan.io/address/0x820bad10a48bb433b9fc06a94e32d6c1bb450c4d)
- Attacker referrer contract — [`0xc7e138df7fbfae9c95548010a4775daa9523ae61`](https://etherscan.io/address/0xc7e138df7fbfae9c95548010a4775daa9523ae61)
- Victim fund (PeakDeFiFund proxy) — [`0x07cdb44fa1e7eceb638c12a3451a3dc9ce1400e4`](https://etherscan.io/address/0x07cdb44fa1e7eceb638c12a3451a3dc9ce1400e4); implementation per OAK's lookup [`0xA1dFf47E3e9C4a18D341e386c6707A18686FB834`](https://etherscan.io/address/0xA1dFf47E3e9C4a18D341e386c6707A18686FB834)
- Logic contract named by SlowMist (via Rektradar) — [`0x2fc252886160b638a235dc656ad69ae52efa5d5f`](https://etherscan.io/address/0x2fc252886160b638a235dc656ad69ae52efa5d5f)
- PeakReward router — [`0xf8bc0856472486c20dceeab81d5e5980d9fc302e`](https://etherscan.io/address/0xf8bc0856472486c20dceeab81d5e5980d9fc302e)
- Up-line recipient of the second half of the commission — [`0xb902891525339c2fd101a5a79a5e7e2fb39e094d`](https://etherscan.io/address/0xb902891525339c2fd101a5a79a5e7e2fb39e094d) (role per Defimon, "its up-line"; whether it is independent of the attacker is undisclosed)
- Flash-loan source (Morpho) — [`0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb`](https://etherscan.io/address/0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb)

## Fund flow

Traced by OAK from the attack transaction's token transfers and the attacker EOA's later transfers (Blockscout).

```oak-flow
as_of: 2026-12-09T12:00Z
nodes:
  - {id: tc1, chain: ethereum, address: 0x47ce0c6ed5b0ce3d3a51fdb1c52dc66a7c3c2936, role: mixer, label: "Tornado Cash 1 ETH pool"}
  - {id: atk, chain: ethereum, address: 0x72aee6fc4cd538001ad3d30d7b5df2ba6f5097d9, role: attacker-eoa, label: "Attacker EOA"}
  - {id: atkc, chain: ethereum, address: 0x820bad10a48bb433b9fc06a94e32d6c1bb450c4d, role: attack-contract, label: "Attack contract"}
  - {id: morpho, chain: ethereum, address: 0xbbbbbbbbbb9cc5e90e3b3af64bdaf62c37eeffcb, role: dex, label: "Morpho (flash loan)"}
  - {id: fund, chain: ethereum, address: 0x07cdb44fa1e7eceb638c12a3451a3dc9ce1400e4, role: vulnerable-contract, label: "PeakDeFiFund"}
  - {id: rtr, chain: ethereum, address: 0xf8bc0856472486c20dceeab81d5e5980d9fc302e, role: intermediary, label: "PeakReward router"}
  - {id: ref, chain: ethereum, address: 0xc7e138df7fbfae9c95548010a4775daa9523ae61, role: attacker-receiver, label: "Attacker referrer contract"}
  - {id: up, chain: ethereum, address: 0xb902891525339c2fd101a5a79a5e7e2fb39e094d, role: unknown, label: "Up-line recipient"}
  - {id: uni, chain: ethereum, address: 0x88e6a0c2ddd26feeb64f039a2c41296fcb3f5640, role: dex, label: "Uniswap V3 USDC/WETH 0.05%"}
  - {id: tcr, chain: ethereum, address: 0xd90e2f925da726b50c4ed8d0fb90ad053324f31b, role: mixer, label: "Tornado Cash router"}
edges:
  - {from: tc1, to: atk, asset: ETH, amount: 0.9936189, tx: 0x488db7a770c8b149fef544b25a792455fe4cb5e5f4ce57c5bb8fd3d6d5398f15, time: 2026-12-04T11:47:47Z, technique: T7.001, verified: oak}
  - {from: morpho, to: atkc, asset: USDC, amount: 50000000, tx: 0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7, time: 2026-12-04T12:40:11Z, technique: T9.002, verified: oak}
  - {from: atkc, to: fund, asset: USDC, amount: 50000000, tx: 0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7, time: 2026-12-04T12:40:11Z, technique: T9.016, verified: oak}
  - {from: fund, to: rtr, asset: USDC, amount: 33819.894047, tx: 0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7, time: 2026-12-04T12:40:11Z, technique: T9.016, verified: oak}
  - {from: rtr, to: ref, asset: USDC, amount: 16909.947023, tx: 0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7, time: 2026-12-04T12:40:11Z, technique: T9.016, verified: oak}
  - {from: rtr, to: up, asset: USDC, amount: 16909.947024, tx: 0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7, time: 2026-12-04T12:40:11Z, technique: T9.016, verified: oak}
  - {from: ref, to: atkc, asset: USDC, amount: 16909.947023, tx: 0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7, time: 2026-12-04T12:40:11Z, technique: T9.016, verified: oak}
  - {from: atkc, to: uni, asset: USDC, amount: 1690.994702, tx: 0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7, time: 2026-12-04T12:40:11Z, verified: oak}
  - {from: atkc, to: atk, asset: USDC, amount: 15218.952321, tx: 0xf73b9bd1eadcbbe58695b1bf2ec84a27c360ef3bb94d58e30e6570e21f07aef7, time: 2026-12-04T12:40:11Z, verified: oak}
  - {from: atk, to: uni, asset: USDC, amount: 15218.952321, tx: 0x75dfeaacfc2db29797d7ba46c1f7395ade4d836df58f29eef3f25bef835bde07, time: 2026-12-04T12:54:35Z, verified: oak}
  - {from: atk, to: tcr, asset: ETH, amount: 10, tx: 0xa91272fdbb93e4ed3593f59b1d68c8525db4afdc3cd8d83465e401fdbca85478, time: 2026-12-04T17:14:35Z, technique: T7.001, verified: oak}
```

Not traced: the up-line recipient's onward movements, and whether the 10 ETH sent to Tornado was withdrawn. Later small transfers by the attacker EOA (0.005 ETH to a Spoke Pool proxy and to LI.FI on 2026-12-07, and others to 2026-12-09) were not followed.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/DefimonAlerts/status/2128832225487536158>; <https://www.rektradar.xyz/web3-daily-exploits-05-dec-2026-peakdefi-34k-referral-flash/>
- **Source type:** security-firm
- **Confidence:** corroborated
- **Evidence:** Defimon (same-day, read directly) describes the flash loan, the `depositUSDC()` call with an attacker-controlled referrer and commission paid on the inflated cycle pool. Rektradar relays SlowMist's separate finding about `nextPhase()` and the 99.9692% weight, and lists Olympix, TechFlow, TokenPost, CryptoCoin.News and Gate as reporting the same figures and cause (not read by OAK). OAK's trace of the attack transaction confirms the fund-side movements: 50,000,000 USDC in and out of the fund, 33,819.894047 USDC to the router, and SHARE and PRT tokens minted and burned within the transaction. The operator has not confirmed the cause; the exact code path in `PeakDeFiLogic` was not checked by OAK from source.

## Public references

- `[defimonpeakdefi2026]` — DefimonAlerts, "@PEAKDEFI - Loss ~\$33.8K (2026-12-04)" (2026-12-04): <https://x.com/DefimonAlerts/status/2128832225487536158>
- `[rektradarpeakdefi2026]` — Rektradar, "Web3 daily exploits 05 Dec 2026: PeakDeFi ~\$34K referral flash" (2026-12-05): <https://www.rektradar.xyz/web3-daily-exploits-05-dec-2026-peakdefi-34k-referral-flash/>
