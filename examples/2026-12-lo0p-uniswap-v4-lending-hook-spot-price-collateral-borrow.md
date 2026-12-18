# lo0p — a lending hook priced collateral at its own pool's spot price and guarded only by a one-block lockout, so the attacker moved the price, waited three blocks, borrowed, crashed the price and liquidated themselves — lo0p LendingHookV2 / Uniswap V4 / Ethereum — 2026-12-15

**Loss:** **~\$26.5K (19.2 ETH) net to the attacker side** and **96.26 ETH (~\$124K) gross from the pool**, both per Defimon Alerts ("the pool lost 96.26 ETH ($124K gross)"; "the attacker cleared about 19.2 ETH (~$26.5K)"). OAK's own read of the attack transaction shows 93.9084 ETH leaving the Uniswap V4 PoolManager in it (60.48317280038223 ETH to the hook, 33.0 and 0.4253617394282558 ETH to the exploit contract) and does not reproduce the 96.26 figure independently. Not recovered as of the sources. Defimon says the remaining LO0P holders "are left with no ETH to sell into". The operator's statement: undisclosed (none found).

**OAK Techniques observed:** **OAK-T9.001** (Oracle Price Manipulation — *primary, per Defimon Alerts and confirmed against the chain by OAK*. `borrow()` in the lending hook valued LOOP collateral at the pool's instant spot price (`getSlot0`) and paid out 40% of that value. The only price guard was a same-block lockout on `lastSwapBlock`. The attacker bought 672K LOOP with borrowed ETH, waited three blocks so the lockout no longer applied, posted 485K LOOP as collateral at the inflated price, borrowed 60.5 ETH from the pool's own liquidity, sold into the pool to crash the price, and liquidated their own position in the same transaction. See [`techniques/T9.001-oracle-price-manipulation.md`](../techniques/T9.001-oracle-price-manipulation.md)). The price was moved on the same pool the hook lends from, so this is the spot-AMM-feed sub-class; the closest sub-technique is listed in the Technique page's discussion, not forced here.

**Explicitly not OAK-T9.002** (Flash-Loan-Enabled Exploit). The 73 ETH was borrowed from Aave through credit delegation in an earlier transaction (block 26637421) and held across the buy (block 26637449) and the borrow (block 26637452); it was not borrowed and repaid within one transaction. That held, multi-block capital is also why the same-block lockout did not stop the attack.

**Attribution:** **unattributed.** Defimon names no actor. On-chain identifiers only (see Key addresses).

**Key teaching point:** **A same-block swap lockout does not make a spot price safe: it only makes the attacker wait one block, and borrowed capital can wait.** A lending hook that reads `getSlot0` for collateral value needs a time-weighted or external reference with a deviation bound, and its liquidation path has to check the same price state the borrow path does. Here `liquidate()` checked only `lastLiquidationBlock`, not swaps earlier in the block, so the attacker crashed the price and liquidated themselves in the same transaction. Ownership was renounced, so nobody can patch the deployed hook.

## Summary

On 2026-12-15 an attacker took 73 ETH from an Aave credit-delegation position, used 72.1078221923211 ETH to buy 671,999.9999999999 LO0P from the LOOP/ETH Uniswap V4 pool (about 67% of supply per Defimon), waited three blocks, and in one transaction posted 485,000 LO0P as collateral to the pool's own lending hook (`LendingHookV2`), borrowed ETH against a collateral value inflated by their own buy, sold a further 187,000 LO0P into the depleted pool, and liquidated their own position. The hook's collateral sale into a pool with no ETH left returned 2.35 ETH against a 60.5 ETH debt, per Defimon. The attacker then sent 92.19125829147984 ETH back to the address that had supplied the 73 ETH, which repaid Aave. Defimon Alerts published the first public analysis on 2026-12-16, about 15 hours after the attack transaction. No operator statement was found.

## Timeline (UTC)

**Flaw** (hook design) → **Preparation** (delegated Aave borrow, contract deployment) → **Move** (price pushed up) → **Take** (borrow, crash, self-liquidation in one transaction) → **Money** (return leg and what stayed behind) → **Response** (none published). Times and blocks are from OAK's read of Ethereum (Blockscout) unless a row says Defimon.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-15 (deployment date undisclosed) | `LendingHookV2` at [`0xb0cc755b03abf0b981dd57a0fb12b8a54e08facc`](https://etherscan.io/address/0xb0cc755b03abf0b981dd57a0fb12b8a54e08facc) lends ETH from its own LOOP/ETH V4 pool. `borrow()` values collateral at `getSlot0` spot and pays 40% of it; the only guard is a lockout on `lastSwapBlock`; `liquidate()` checks only `lastLiquidationBlock`; ownership is renounced (all per Defimon). Contract creation tx per Blockscout: [`0x73a06010243e3eaec291a1c1a8a9469bb473adca9eb05aa37553a73b86c8148c`](https://etherscan.io/tx/0x73a06010243e3eaec291a1c1a8a9469bb473adca9eb05aa37553a73b86c8148c), date not read. | **T9.001** |
| 2026-12-15 18:11:23, tx [`0x3e0a3cff04583da4d7fb78ac5ff0e7d7ea8c681204ac9ecd2c6a13b6c1c8a1fb`](https://etherscan.io/tx/0x3e0a3cff04583da4d7fb78ac5ff0e7d7ea8c681204ac9ecd2c6a13b6c1c8a1fb) | The delegator address [`0x03a71884aF49450F44598cC380E99e27df310f8F`](https://etherscan.io/address/0x03a71884aF49450F44598cC380E99e27df310f8F) called `approveDelegation` on an Aave contract (`0xeA51d7853EEFb32b6ee06b1C12E6dcCA88Be0fFE`). | — |
| 2026-12-15 18:11:59, tx [`0xa78425da7e1fd40c520c5d74092e1c71475bcf3d252947a3bc536983cf89b99e`](https://etherscan.io/tx/0xa78425da7e1fd40c520c5d74092e1c71475bcf3d252947a3bc536983cf89b99e) | The delegator called `borrowETH` on [`0xd01607c3C5eCABa394D8be377a08590149325722`](https://etherscan.io/address/0xd01607c3C5eCABa394D8be377a08590149325722), receiving 73.0 ETH. | — |
| 2026-12-15 18:12:59, block 26637421, tx [`0x6a299f3fa57131f68f84bfaea6b7211ed5e42d478c24b339004bdd24faed0bc5`](https://etherscan.io/tx/0x6a299f3fa57131f68f84bfaea6b7211ed5e42d478c24b339004bdd24faed0bc5) | The delegator sent 73.0 ETH to the attacker EOA [`0x66a454b5060d9c4ab192347340707a6d5202e7c9`](https://etherscan.io/address/0x66a454b5060d9c4ab192347340707a6d5202e7c9). | — |
| 2026-12-15 18:18:35, block 26637449, tx [`0xc2b82538d956e2b251c6678101a20bfd8d7cfb3fadfcd50632d4ff7103cfb305`](https://etherscan.io/tx/0xc2b82538d956e2b251c6678101a20bfd8d7cfb3fadfcd50632d4ff7103cfb305) | The attacker sent 72.5 ETH in a contract-creation call that deployed [`0x6f6B2B1E5a7CC2c3BB81C1002025402e0aca7a40`](https://etherscan.io/address/0x6f6B2B1E5a7CC2c3BB81C1002025402e0aca7a40), which created the exploit contract [`0x5c371720648df0e83a9d573a602dfdfd9859070a`](https://etherscan.io/address/0x5c371720648df0e83a9d573a602dfdfd9859070a) and forwarded the 72.5 ETH. The exploit contract paid 72.1078221923211 ETH into the Uniswap V4 PoolManager [`0x000000000004444c5dc75cB358380D2e3dE08A90`](https://etherscan.io/address/0x000000000004444c5dc75cB358380D2e3dE08A90) and received 671,999.9999999999 LO0P (Defimon: 672K LOOP, 67% of supply). It also sent 0.1 ETH to [`0x4838B106FCe9647Bdf1E7877BF73cE8B0BAD5f97`](https://etherscan.io/address/0x4838B106FCe9647Bdf1E7877BF73cE8B0BAD5f97) (role undisclosed). This swap set `lastSwapBlock`. | **T9.001** |
| 2026-12-15 18:19:11, block 26637452 (three blocks later), tx [`0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db`](https://etherscan.io/tx/0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db) | The attacker called `settle` on `0x6f6B2B1E5a7CC2c3BB81C1002025402e0aca7a40`. In this one transaction the exploit contract transferred 485,000 LO0P to the hook; the hook took 60.48317280038223 ETH from the PoolManager and paid 58.97109348037267 ETH to the exploit contract and 1.5120793200095557 ETH to a FeeCollector contract [`0x6beAc0dd77044A9B6D290efC8Fb95D1fd670a415`](https://etherscan.io/address/0x6beAc0dd77044A9B6D290efC8Fb95D1fd670a415). The exploit contract then sold 187,000.0000000000 LO0P (181,546.71949569436 plus 5,453.28050430564) into the pool for 33.0 plus 0.4253617394282558 ETH (Defimon: "33.4 ETH"). Defimon says the hook then sold the 485K collateral for 2.35 ETH against a 60.5 ETH debt in the same transaction, because `liquidate()` "checks only lastLiquidationBlock, not swaps earlier in the block". The 2.35 ETH and the self-liquidation sequence are relayed from Defimon; OAK did not decode the call order. | **T9.001** |
| 2026-12-15 18:19:11 (same tx) | The exploit contract sent 91.69863302747983 ETH to the attacker EOA and 1.0 ETH to [`0xFB74767C1ce1aadA0a0E114441173b57f8C1571b`](https://etherscan.io/address/0xFB74767C1ce1aadA0a0E114441173b57f8C1571b) (role undisclosed). | — |
| 2026-12-15 18:22:35, tx [`0x27200fc1c6b17244cacb57d8591424aaa4ce23b5629af61100cf8bb00128805e`](https://etherscan.io/tx/0x27200fc1c6b17244cacb57d8591424aaa4ce23b5629af61100cf8bb00128805e) | The attacker sent 92.19125829147984 ETH to the delegator address `0x03a71884aF49450F44598cC380E99e27df310f8F`. | — |
| 2026-12-15 18:23:47, tx [`0x2016eacbc6c168487c5448bd7a799c77b0ce86512f2d38bbbc573fc2f91bcb1e`](https://etherscan.io/tx/0x2016eacbc6c168487c5448bd7a799c77b0ce86512f2d38bbbc573fc2f91bcb1e) | The delegator called `repayETH` on the Aave gateway with 73.18253074067687 ETH and got 0.18249867258913827 ETH back. Net kept at the delegator: 19.19 ETH by OAK's arithmetic, matching Defimon's 19.2. The delegator held 20.21435902 ETH when OAK read it on 2026-12-18; no onward move to an exchange or mixer was seen in its recent transactions. | — |
| 2026-12-15 18:30 to 2026-12-16 03:26 | Several zero-value or 1 to 10 gwei dust transfers from lookalike addresses (for example the sender of tx [`0xf09bffd32fb0662fabe505b6f4fc21a84b891cc8f1e6346944c6959c5770fbe1`](https://etherscan.io/tx/0xf09bffd32fb0662fabe505b6f4fc21a84b891cc8f1e6346944c6959c5770fbe1), `0x66A486f5c63F560F2354B992395045A98C3FE7C9`) hit the attacker EOA and the delegator. They are consistent with address-poisoning bots copying the attacker's prefix and suffix; their purpose was not established. | — |
| 2026-12-16 09:26 | Defimon Alerts published the analysis on X. Project statement, pause or recovery: undisclosed; ownership is renounced, so no admin pause is possible (Defimon). | response |

Key addresses:

- Attacker EOA — [`0x66a454b5060d9c4ab192347340707a6d5202e7c9`](https://etherscan.io/address/0x66a454b5060d9c4ab192347340707a6d5202e7c9)
- Deployer contract (called `settle`) — [`0x6f6B2B1E5a7CC2c3BB81C1002025402e0aca7a40`](https://etherscan.io/address/0x6f6B2B1E5a7CC2c3BB81C1002025402e0aca7a40)
- Exploit contract — [`0x5c371720648df0e83a9d573a602dfdfd9859070a`](https://etherscan.io/address/0x5c371720648df0e83a9d573a602dfdfd9859070a)
- Victim: `LendingHookV2` — [`0xb0cc755b03abf0b981dd57a0fb12b8a54e08facc`](https://etherscan.io/address/0xb0cc755b03abf0b981dd57a0fb12b8a54e08facc)
- LOOP token contract — [`0x00000000000050806673B532D7486ac114c1De3F`](https://etherscan.io/address/0x00000000000050806673B532D7486ac114c1De3F) (named "LOOP" in Blockscout)
- Uniswap V4 PoolManager — [`0x000000000004444c5dc75cB358380D2e3dE08A90`](https://etherscan.io/address/0x000000000004444c5dc75cB358380D2e3dE08A90)
- Aave credit delegator, supplier of the 73 ETH and holder of the proceeds — [`0x03a71884aF49450F44598cC380E99e27df310f8F`](https://etherscan.io/address/0x03a71884aF49450F44598cC380E99e27df310f8F); whether the same actor controls it and the attacker EOA is undisclosed
- Aave WETH gateway used for borrow and repay — [`0xd01607c3C5eCABa394D8be377a08590149325722`](https://etherscan.io/address/0xd01607c3C5eCABa394D8be377a08590149325722)
- Unlabelled recipients of 0.1 ETH and 1.0 ETH — [`0x4838B106FCe9647Bdf1E7877BF73cE8B0BAD5f97`](https://etherscan.io/address/0x4838B106FCe9647Bdf1E7877BF73cE8B0BAD5f97), [`0xFB74767C1ce1aadA0a0E114441173b57f8C1571b`](https://etherscan.io/address/0xFB74767C1ce1aadA0a0E114441173b57f8C1571b)

## Fund flow

Traced by OAK from Blockscout internal transactions and token transfers (`verified: oak`). Amounts are ETH unless stated. The accounting is for the attacker's loop; it does not decompose Defimon's 96.26 ETH gross.

```oak-flow
as_of: 2026-12-18T00:00Z
nodes:
  - {id: dlg, chain: ethereum, address: 0x03a71884aF49450F44598cC380E99e27df310f8F, role: attacker-holding, label: "Aave delegator (holds proceeds)"}
  - {id: gw, chain: ethereum, address: 0xd01607c3C5eCABa394D8be377a08590149325722, role: lending, label: "Aave WETH gateway"}
  - {id: atk, chain: ethereum, address: 0x66a454b5060d9c4ab192347340707a6d5202e7c9, role: attacker-eoa, label: "Attacker EOA"}
  - {id: dep, chain: ethereum, address: 0x6f6B2B1E5a7CC2c3BB81C1002025402e0aca7a40, role: attack-contract, label: "Deployer contract (settle)"}
  - {id: exp, chain: ethereum, address: 0x5c371720648df0e83a9d573a602dfdfd9859070a, role: attack-contract, label: "Exploit contract"}
  - {id: pm, chain: ethereum, address: 0x000000000004444c5dc75cB358380D2e3dE08A90, role: dex, label: "Uniswap V4 PoolManager (LOOP/ETH pool)"}
  - {id: hook, chain: ethereum, address: 0xb0cc755b03abf0b981dd57a0fb12b8a54e08facc, role: vulnerable-contract, label: "LendingHookV2"}
  - {id: fee, chain: ethereum, address: 0x6beAc0dd77044A9B6D290efC8Fb95D1fd670a415, role: intermediary, label: "FeeCollector"}
  - {id: t1, chain: ethereum, address: 0xFB74767C1ce1aadA0a0E114441173b57f8C1571b, role: unknown, label: "Unlabelled recipient, 1.0 ETH"}
  - {id: t2, chain: ethereum, address: 0x4838B106FCe9647Bdf1E7877BF73cE8B0BAD5f97, role: unknown, label: "Unlabelled recipient, 0.1 ETH"}
edges:
  - {from: dlg, to: atk, asset: ETH, amount: 73.0, tx: 0x6a299f3fa57131f68f84bfaea6b7211ed5e42d478c24b339004bdd24faed0bc5, time: 2026-12-15T18:12:59Z, verified: oak}
  - {from: atk, to: dep, asset: ETH, amount: 72.5, tx: 0xc2b82538d956e2b251c6678101a20bfd8d7cfb3fadfcd50632d4ff7103cfb305, time: 2026-12-15T18:18:35Z, verified: oak}
  - {from: dep, to: exp, asset: ETH, amount: 72.5, tx: 0xc2b82538d956e2b251c6678101a20bfd8d7cfb3fadfcd50632d4ff7103cfb305, time: 2026-12-15T18:18:35Z, verified: oak}
  - {from: exp, to: pm, asset: ETH, amount: 72.1078221923211, tx: 0xc2b82538d956e2b251c6678101a20bfd8d7cfb3fadfcd50632d4ff7103cfb305, time: 2026-12-15T18:18:35Z, technique: T9.001, verified: oak}
  - {from: exp, to: t2, asset: ETH, amount: 0.1, tx: 0xc2b82538d956e2b251c6678101a20bfd8d7cfb3fadfcd50632d4ff7103cfb305, time: 2026-12-15T18:18:35Z, verified: oak}
  - {from: pm, to: hook, asset: ETH, amount: 60.48317280038223, tx: 0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db, time: 2026-12-15T18:19:11Z, technique: T9.001, verified: oak}
  - {from: hook, to: exp, asset: ETH, amount: 58.97109348037267, tx: 0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db, time: 2026-12-15T18:19:11Z, technique: T9.001, verified: oak}
  - {from: hook, to: fee, asset: ETH, amount: 1.5120793200095557, tx: 0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db, time: 2026-12-15T18:19:11Z, verified: oak}
  - {from: pm, to: exp, asset: ETH, amount: 33.0, tx: 0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db, time: 2026-12-15T18:19:11Z, technique: T9.001, verified: oak}
  - {from: pm, to: exp, asset: ETH, amount: 0.4253617394282558, tx: 0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db, time: 2026-12-15T18:19:11Z, technique: T9.001, verified: oak}
  - {from: exp, to: atk, asset: ETH, amount: 91.69863302747983, tx: 0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db, time: 2026-12-15T18:19:11Z, verified: oak}
  - {from: exp, to: t1, asset: ETH, amount: 1.0, tx: 0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db, time: 2026-12-15T18:19:11Z, verified: oak}
  - {from: atk, to: dlg, asset: ETH, amount: 92.19125829147984, tx: 0x27200fc1c6b17244cacb57d8591424aaa4ce23b5629af61100cf8bb00128805e, time: 2026-12-15T18:22:35Z, verified: oak}
  - {from: dlg, to: gw, asset: ETH, amount: 73.18253074067687, tx: 0x2016eacbc6c168487c5448bd7a799c77b0ce86512f2d38bbbc573fc2f91bcb1e, time: 2026-12-15T18:23:47Z, verified: oak}
```

The 72.5 ETH sent to the deployer contract is 72.1078221923211 ETH into the pool, 0.1 ETH to `0x4838B106FCe9647Bdf1E7877BF73cE8B0BAD5f97`, and the rest left at the exploit contract. The delegator repaid 73.18253074067687 ETH to Aave and received 0.18249867258913827 ETH of excess back (Blockscout internal transaction, tx `0x2016eacbc6c168487c5448bd7a799c77b0ce86512f2d38bbbc573fc2f91bcb1e`), so the net kept is 92.19125829147984 − 73.18253074067687 + 0.18249867258913827 = 19.19 ETH, against Defimon's "about 19.2 ETH". The 1.5120793200095557 ETH to the FeeCollector is 2.5% of the hook's 60.48317280038223 ETH payout; that ratio is OAK's observation, not a documented fee rate. The 1.0 ETH and 0.1 ETH recipients are not identified; builder tips are one possibility, not established. The delegator's holdings on 2026-12-18 were 20.21435902 ETH, not moved to an exchange or mixer in the transactions OAK read.

## Root-cause evidence

- **Technique:** OAK-T9.001
- **Source:** <https://x.com/DefimonAlerts/status/2133131708249579556>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** One non-operator, same-week analysis (Defimon Alerts): "borrow() values the LOOP collateral at the pool's instant spot price (getSlot0) and pays out 40% of that value. The only guard against price manipulation is a same-block lockout (lastSwapBlock), so an attacker only has to wait one block after moving the price." OAK checked the transaction trail on-chain: the 72.1078221923211 ETH buy is in block 26637449 and the borrow-and-sell transaction is in block 26637452, three blocks later, matching Defimon's "Three blocks later". The 485,000 LO0P transfer to the hook, the 60.48317280038223 ETH leaving the PoolManager to the hook, and the 187,000 LO0P sale for 33.4253617394282558 ETH are visible in the transaction. Not read: the hook source, so the `getSlot0`, 40% and `lastLiquidationBlock` claims, the 2.35 ETH liquidation proceeds and the exact call order are Defimon's. No operator statement and no second independent analysis were found; SlowMist's hacked list and an X search for the project returned nothing usable.

## Public references

- `[defimon2026]` — Defimon Alerts (X), "lo0p.io - Loss ~$26.5K (2026-12-15)" (2026-12-16): <https://x.com/DefimonAlerts/status/2133131708249579556>
- `[oakchain2026]` — OAK on-chain read of the attack transactions via Blockscout (2026-12-18): <https://eth.blockscout.com/tx/0x68712a8af99bbefe16c6be049830d664b6a2ff2459b8b5c3073df3e1f57dd2db>
- Related, same mechanism class: [`examples/2026-09-spiralcom-uniswap-v4-spot-price-collateral-inflation.md`](2026-09-spiralcom-uniswap-v4-spot-price-collateral-inflation.md), [`examples/2026-10-kolan-uniswap-v4-hook-expired-window-buyback-spot-price.md`](2026-10-kolan-uniswap-v4-hook-expired-window-buyback-spot-price.md).
