# Bancor LM (FND) — `deposit()` priced shares from Uniswap V2 spot reserves, a flash loan crashed the valuation and a 0.002 ETH deposit minted a dominant share — FND contract / Uniswap V2 pair / Ethereum — 2026-12-22

**Loss:** **~\$13,976.79** per SlowMist's alert ("Loss: ～$13,976.79"). SlowMist says the attacker "withdrew ~80% of the contract's assets". No recovery and no project statement found.

**OAK Techniques observed:** **OAK-T9.001** (Oracle Price Manipulation — *primary, reported by SlowMist*. The contract's `deposit()` priced shares through `ExchangePortal.getTotalValue()`, which calls 1inch `getExpectedReturn()` and so reads instantaneous Uniswap V2 spot reserves, with no TWAP, deviation or staleness check. Moving that spot price changed the contract's own valuation of its holdings, and share minting followed the manipulated value. See [`techniques/T9.001-oracle-price-manipulation.md`](../techniques/T9.001-oracle-price-manipulation.md)). **OAK-T9.002** (Flash-Loan-Enabled Exploit — 19,794.56006751 WETH borrowed and repaid in one transaction, traced by OAK; SlowMist names Morpho as the lender).

**Attribution:** **pseudonymous** (attacker EOA [`0xb6ea5096f32f7241b51ab78ec913ddbd38e9337b`](https://etherscan.io/address/0xb6ea5096f32f7241b51ab78ec913ddbd38e9337b)).

**Key teaching point:** **A vault must not mint shares against a valuation read from a live AMM spot price.** Enforce the check inside `deposit()`: value holdings from a TWAP or multi-venue feed, revert on deviation or a failed price call (SlowMist notes a `catch{}` returning 0), and cap shares minted per block, so a flash-loaned reserve swing cannot turn a 0.002 ETH deposit into most of the pool.

## Summary

On 2026-12-22 an attacker contract borrowed 19,794.56006751 WETH, moved the price of a token pair on Uniswap V2, deposited into the FND contract, withdrew, and repaid the loan, all in one transaction. SlowMist's alert (2026-12-22 06:07:05 UTC) says the deposit was 0.002 ETH and that the contract's valuation of a token making up 99.99% of its holdings had been crashed first. Who operates the "FND" contract is **undisclosed**: "Bancor LM (FND)" is SlowMist's label, and no source reviewed ties the contract to Bancor's own deployments. OAK did not review the contract source (Sourcify has no match for it and the Blockscout API returned 403), so the contract's identity and function names rest on SlowMist alone. This is unrelated to OAK's older Bancor entries ([2018-07](2018-07-bancor.md), [2020-06](2020-06-bancor.md)).

## Timeline (UTC)

**Flaw** (share pricing), **Prep** (attack contract), **Take** (one transaction), **Money**, **Response**. The attack time is the block time from OAK's lookup.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-22 (deployment date undisclosed) | The FND contract [`0x967d46D405635D605E8881044468fdb4160B664a`](https://etherscan.io/address/0x967d46D405635D605E8881044468fdb4160B664a) prices `deposit()` shares via ExchangePortal [`0xd3b6933a448ff602711390f96e15c0b9cab5ff11`](https://etherscan.io/address/0xd3b6933a448ff602711390f96e15c0b9cab5ff11) `getTotalValue()` -> 1inch `getExpectedReturn()`, i.e. Uniswap V2 spot reserves (SlowMist; OAK did not review source). | **T9.001** |
| Before 2026-12-22 03:22 (undisclosed) | The attacker EOA creates an attack contract in the exploit transaction itself (the transaction has no `to`). How the EOA was funded is undisclosed. | — |
| 2026-12-22 03:22:11 | One transaction [`0x0519fae06fb186a692d72d0675c95c1f4fad473968e0c0fa767a9428f3119798`](https://etherscan.io/tx/0x0519fae06fb186a692d72d0675c95c1f4fad473968e0c0fa767a9428f3119798). The new contract [`0x9d7457bf66d85a87ba01c38957f2700076eec30b`](https://etherscan.io/address/0x9d7457bf66d85a87ba01c38957f2700076eec30b) receives 19,794.56006751 WETH from [`0xbbbbbbbbbb9cc5e90e3b3af64bdaf62c37eeffcb`](https://etherscan.io/address/0xbbbbbbbbbb9cc5e90e3b3af64bdaf62c37eeffcb) (SlowMist: a Morpho flash loan). | **T9.002** |
| 2026-12-22 03:22:11 | The contract swaps 0.11560315 WETH for 303,867,716.973554 COT (an unlabelled token, `0x5c872500c00565505f3624ab435c222e558e9ff8`) in the pair [`0x1c29181af7de928d44ec44f025ff1a6ac84e407e`](https://etherscan.io/address/0x1c29181af7de928d44ec44f025ff1a6ac84e407e), sends that COT to the FND contract, and pushes 19,609.83047267 WETH into the same pair. SlowMist names this pair as the one manipulated. | **T9.001** |
| 2026-12-22 03:22:11 | The FND contract pays the attack contract 2,465,647.99824491 COT and 1.7e-07 WBTC, then 240,722,681.46288735 COT and 1.671e-05 WBTC. The COT (243,188,329.46113226 in total) is sold back into the pair for 19,794.27246436 WETH. OAK did not decode which call was the 0.002 ETH deposit and which the withdrawal; internal ETH transfers are not visible over public RPC. | **T9.001** |
| 2026-12-22 03:22:11 | The contract repays 19,794.56006751 WETH to the lender. Where the profit went afterwards is undisclosed; OAK did not trace it. | — |
| 2026-12-22 06:07:05 | SlowMist publishes a TI alert with the loss, root cause and addresses. | response |
| After 2026-12-22 | No pause, patch or statement from the FND contract's operator found. | — |

Key addresses:

- Attacker EOA — [`0xb6ea5096f32f7241b51ab78ec913ddbd38e9337b`](https://etherscan.io/address/0xb6ea5096f32f7241b51ab78ec913ddbd38e9337b)
- Attack contract (created in the exploit transaction) — [`0x9d7457bf66d85a87ba01c38957f2700076eec30b`](https://etherscan.io/address/0x9d7457bf66d85a87ba01c38957f2700076eec30b) (traced by OAK)
- Victim / vulnerable contract (per SlowMist) — [`0x967d46D405635D605E8881044468fdb4160B664a`](https://etherscan.io/address/0x967d46D405635D605E8881044468fdb4160B664a)
- ExchangePortal (per SlowMist) — [`0xd3b6933a448ff602711390f96e15c0b9cab5ff11`](https://etherscan.io/address/0xd3b6933a448ff602711390f96e15c0b9cab5ff11)
- Manipulated Uniswap V2 pair (per SlowMist) — [`0x1c29181af7de928d44ec44f025ff1a6ac84e407e`](https://etherscan.io/address/0x1c29181af7de928d44ec44f025ff1a6ac84e407e)
- Flash-loan source — [`0xbbbbbbbbbb9cc5e90e3b3af64bdaf62c37eeffcb`](https://etherscan.io/address/0xbbbbbbbbbb9cc5e90e3b3af64bdaf62c37eeffcb) (traced by OAK; SlowMist calls the lender Morpho)

## Fund flow

```oak-flow
as_of: 2026-12-23T12:00Z
nodes:
  - {id: loan, chain: ethereum, address: 0xbbbbbbbbbb9cc5e90e3b3af64bdaf62c37eeffcb, role: lending, label: "Flash-loan source (SlowMist: Morpho)"}
  - {id: atk, chain: ethereum, address: 0x9d7457bf66d85a87ba01c38957f2700076eec30b, role: attack-contract, label: "Attack contract"}
  - {id: vic, chain: ethereum, address: 0x967d46D405635D605E8881044468fdb4160B664a, role: vulnerable-contract, label: "FND contract (SlowMist: Bancor LM)"}
  - {id: pair, chain: ethereum, address: 0x1c29181af7de928d44ec44f025ff1a6ac84e407e, role: dex, label: "Manipulated Uniswap V2 pair"}
  - {id: eoa, chain: ethereum, address: 0xb6ea5096f32f7241b51ab78ec913ddbd38e9337b, role: attacker-eoa, label: "Attacker EOA"}
edges:
  - {from: loan, to: atk, asset: WETH, amount: 19794.56006751, tx: 0x0519fae06fb186a692d72d0675c95c1f4fad473968e0c0fa767a9428f3119798, time: 2026-12-22T03:22:11Z, technique: T9.002, verified: oak}
  - {from: atk, to: pair, asset: WETH, amount: 19609.83047267, tx: 0x0519fae06fb186a692d72d0675c95c1f4fad473968e0c0fa767a9428f3119798, time: 2026-12-22T03:22:11Z, technique: T9.001, verified: oak}
  - {from: atk, to: vic, asset: COT, amount: 303867716.973554, tx: 0x0519fae06fb186a692d72d0675c95c1f4fad473968e0c0fa767a9428f3119798, time: 2026-12-22T03:22:11Z, technique: T9.001, verified: oak}
  - {from: vic, to: atk, asset: COT, amount: 243188329.46113226, tx: 0x0519fae06fb186a692d72d0675c95c1f4fad473968e0c0fa767a9428f3119798, time: 2026-12-22T03:22:11Z, technique: T9.001, verified: oak}
  - {from: pair, to: atk, asset: WETH, amount: 19794.27246436, tx: 0x0519fae06fb186a692d72d0675c95c1f4fad473968e0c0fa767a9428f3119798, time: 2026-12-22T03:22:11Z, technique: T9.001, verified: oak}
  - {from: atk, to: loan, asset: WETH, amount: 19794.56006751, tx: 0x0519fae06fb186a692d72d0675c95c1f4fad473968e0c0fa767a9428f3119798, time: 2026-12-22T03:22:11Z, verified: oak}
```

What the trace adds beyond SlowMist:

- **The loan size matches.** The WETH received and repaid is 19,794.56006751, the "19,794.56 WETH" in SlowMist's alert.
- **The FND contract paid out mostly COT.** The two COT payouts to the attack contract total 243,188,329.46113226, which equals the COT later sent into the pair, so the contract's holdings were drained in that token. OAK did not establish whether COT is the "99.99%-weighted token" SlowMist describes.
- **Not traced:** the 0.002 ETH deposit and any native-ETH movement (not visible over public RPC), the profit's later movement, and the EOA's funding.

## Root-cause evidence

- **Technique:** OAK-T9.001
- **Source:** <https://x.com/SlowMist_Team/status/2135255786167435570>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** SlowMist, a same-day third-party monitor, writes: "The deposit() function of the FND contract priced shares using ExchangePortal.getTotalValue() -> 1inch getExpectedReturn(), relying on instantaneous Uniswap V2 spot reserves with no TWAP/deviation/staleness checks and catch{} returning 0." OAK's on-chain check confirms the shape (a 19,794.56006751 WETH loan repaid in one transaction, large swings in the named pair, a COT payout from the FND contract) but OAK did not review contract source or decode the calls. No operator statement and no second analysis found, so the mechanism stays `reported`. The operator and the meaning of "Bancor LM" are undisclosed.

## Public references

- `[slowmist2026bancorlm]` — SlowMist (X), TI alert on Bancor LM (FND) (2026-12-22 06:07 UTC): <https://x.com/SlowMist_Team/status/2135255786167435570>
- Exploit transaction (Etherscan): <https://etherscan.io/tx/0x0519fae06fb186a692d72d0675c95c1f4fad473968e0c0fa767a9428f3119798>
