# TLD Save Vault (LifeDAO) — when the 30-minute TWAP call reverted, the strategy fell back to the pool's instant price, so a flash loan set the share price at deposit and again at withdrawal — TLD Save Vault / Uniswap V3 USDC-USDT strategy / Arbitrum — 2026-12-22

**Loss:** **~\$130.4K** from 111 depositors, per the vault team's on-chain message ("you took about \$130,400 from our vault. That money belongs to 111 depositors"). The public analysis puts the attacker's combined net proceeds at \$130,174.512282 and the vault's reported assets at \$130,361.478030 before and \$2.556549 after. Nothing is recovered as of 2026-12-23. The team offers a 10% bounty (about \$13,000) for the return of "117,400 DAI" if the taker replies on-chain by 2026-12-24 12:00 UTC.

**OAK Techniques observed:** **OAK-T9.001** (Oracle Price Manipulation — *primary, reported by an independent public analysis*. `SFUniswapV3Strategy._valuationSqrtPriceX96()` tried a 30-minute `observe()` TWAP and, in its `catch` branch, returned the pool's current `slot0()` price. The pool had only about 1,557 s of observation history, so `observe([1800,0])` reverted with `OLD` and the instant price drove `totalAssets()`, share issuance in `deposit()` and the mixed-token payout on withdrawal. See [`techniques/T9.001-oracle-price-manipulation.md`](../techniques/T9.001-oracle-price-manipulation.md)). **OAK-T9.002** (Flash-Loan-Enabled Exploit — 100,000 USDT and 280,000 USDT borrowed and repaid in the same transaction, traced by OAK). **OAK-T7.003** (Cross-Chain Bridge Laundering — USDT moved from Arbitrum to an Ethereum address through an Across-attributed gateway route, per the analysis; payouts traced by OAK).

**Attribution:** **unattributed** (exploiter EOA [`0xf722c805ed1888d4584a3ac92c958e281f036585`](https://arbiscan.io/address/0xf722c805ed1888d4584a3ac92c958e281f036585); Ethereum recipient [`0x43b8c9040de3efd92f5e4b44c033c93fff21c036`](https://etherscan.io/address/0x43b8c9040de3efd92f5e4b44c033c93fff21c036)).

**Key teaching point:** **A vault that prices shares from a Uniswap V3 pool must revert, not fall back to `slot0()`, when the TWAP cannot be computed.** Here the fallback fired in normal conditions (the pool's history was shorter than the configured window), so a flash loan set the vault's valuation for the deposit and again for the withdrawal in one transaction. Also check that the pool's observation history actually covers the configured window, and bound share issuance and withdrawal value against a second price source.

## Summary

On 2026-12-22 a contract funded with flash loans swapped 380,000 USDT into the Uniswap V3 USDC/USDT pool, moving the tick from 8 to 107,687. It then deposited 3,000 USDC into TLD Save Vault and received 31,546,717.503555 shares (OAK's trace shows the mint). The public analysis says a normal deposit would have minted 2,931.920037 shares and that the existing supply was 127,403.143191. A partial swap back moved the tick to 37,410, the shares were burned, and the vault paid out 3,000 USDC plus 9.339145 USDC and 129,428.394123 USDT, which the vault recorded at only 6,081.296165 USDC in total (the vault's USDT payout is booked at the manipulated price). The pool was restored to its start price and both loans were repaid. A second transaction 44 minutes later repeated the pattern for about \$950. The team's on-chain message to the taker, posted by Defimon Alerts at 09:46 UTC, states the loss and bounty terms but not the mechanism. The mechanism comes from a public GitHub gist created at 10:40 UTC the same day by an account whose operator affiliation is undisclosed. No LifeDAO or TLD statement beyond the on-chain message was found.

## Timeline (UTC)

**Flaw** (strategy design), **Prep** (approval), **Take** (two transactions), **Money** (consolidation and bridge), **Response** (on-chain message). Times for transactions are block times from OAK's lookup; other times are from the public analysis.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-22 (deployment date undisclosed) | The strategy implementation [`0x5c1a809b482087c0ef664c9e42c04aeaeabae9bb`](https://arbiscan.io/address/0x5c1a809b482087c0ef664c9e42c04aeaeabae9bb) (behind proxy [`0x2e9db0a46ab897d0e1e08cca9157d06b61f8112e`](https://arbiscan.io/address/0x2e9db0a46ab897d0e1e08cca9157d06b61f8112e)) has a `catch` branch in `_valuationSqrtPriceX96()` that returns `slot0()` when `observe()` reverts. `twapWindow` is 1,800 s; the pool's oldest observation is about 1,557 s old, so `observe([1800,0])` reverts `OLD` (public analysis; code and RPC reads not re-run by OAK). | **T9.001** |
| 2026-12-22 06:22:33 | The exploiter grants the execution contract an unlimited vault-share allowance ([`0x2a579c8fee2fec794ff475762ec6baf508ec0a21934bcd803eb2f5b6ee37cbe1`](https://arbiscan.io/tx/0x2a579c8fee2fec794ff475762ec6baf508ec0a21934bcd803eb2f5b6ee37cbe1), per the analysis). How the EOA was funded is undisclosed. | — |
| 2026-12-22 06:22:41 | Exploit transaction [`0x14ce35a216edfe50b756bab21473ef3b4ace06b98237a4187267bf3314abd96d`](https://arbiscan.io/tx/0x14ce35a216edfe50b756bab21473ef3b4ace06b98237a4187267bf3314abd96d). The execution contract [`0x4bc7b56631e97843bee8127728555ae93ded7d08`](https://arbiscan.io/address/0x4bc7b56631e97843bee8127728555ae93ded7d08) receives 100 USDC from the EOA, 100,000 USDT from [`0x6c247b1f6182318877311737bac0844baa518f5e`](https://arbiscan.io/address/0x6c247b1f6182318877311737bac0844baa518f5e) and 280,000 USDT from [`0x6ab707aca953edaefbc4fd23ba73294241490620`](https://arbiscan.io/address/0x6ab707aca953edaefbc4fd23ba73294241490620) (the analysis names them Morpho and Aave V3; OAK did not check the labels). | **T9.002** |
| 2026-12-22 06:22:41 | Same transaction: 380,000 USDT is swapped for 207,669.491738 USDC in pool [`0xbe3ad6a5669dc0b8b12febc03608860c31e2eef6`](https://arbiscan.io/address/0xbe3ad6a5669dc0b8b12febc03608860c31e2eef6) (tick 8 to 107,687, per the analysis). 3,000 USDC is deposited into the vault [`0x6d1bd94cd572e51aa018ae6bf909ba61f8f8d4f9`](https://arbiscan.io/address/0x6d1bd94cd572e51aa018ae6bf909ba61f8f8d4f9) and 31,546,717.503555 TLDSV shares are minted to the EOA. | **T9.001** |
| 2026-12-22 06:22:41 | Same transaction: 119.175448 USDC is swapped in for 168,156.230037 USDT (tick to 37,410), the 31,546,717.498423 shares are burned, and the strategy returns 9.339145 USDC and 129,428.394123 USDT through the aggregator [`0xfe23a1d0e823f15a2b3af47f128dd2bd8b047a21`](https://arbiscan.io/address/0xfe23a1d0e823f15a2b3af47f128dd2bd8b047a21) plus the 3,000 USDC deposit back. The pool is swapped back (188,187.966593 USDC in, 192,407.861732 USDT out), 100,000 and 280,140 USDT are repaid, and the EOA receives 19,471.688842 USDC and 109,852.485892 USDT. | **T9.001** |
| 2026-12-22 06:26:44 to 06:26:54 | The EOA moves 109,852.485892 USDT and 22,871.284893 USDC to the intermediate wallet [`0xb6fca6cf412d5a3d9e7d9662706c71b81b0bc353`](https://arbiscan.io/address/0xb6fca6cf412d5a3d9e7d9662706c71b81b0bc353) (per the analysis; the transfer transactions are [`0x15962483da556664c28d4b5d197039d490058141abad29d389345736c2d79351`](https://arbiscan.io/tx/0x15962483da556664c28d4b5d197039d490058141abad29d389345736c2d79351) and [`0xda2f39dc4995238df83666ae706107b1d27959e1bb908fc0e0c2de9225ac6dc6`](https://arbiscan.io/tx/0xda2f39dc4995238df83666ae706107b1d27959e1bb908fc0e0c2de9225ac6dc6)). | — |
| 2026-12-22 06:58:27 | 109,832.485922 USDT goes from the intermediate wallet into the gateway [`0x998d7c178a1f9607b47ea3a8e22426451b3ce707`](https://arbiscan.io/address/0x998d7c178a1f9607b47ea3a8e22426451b3ce707) ([`0x0e5ac37a4e7221e5c5b2b308c1920ed5982fd1e3eb07f8ca0ef8bd5917c69d32`](https://arbiscan.io/tx/0x0e5ac37a4e7221e5c5b2b308c1920ed5982fd1e3eb07f8ca0ef8bd5917c69d32)); at 06:58:35, 109,823.806565 USDT arrives at [`0x43b8c9040de3efd92f5e4b44c033c93fff21c036`](https://etherscan.io/address/0x43b8c9040de3efd92f5e4b44c033c93fff21c036) on Ethereum ([`0x0b98ac1ccd2a6f0b83e066682b825b6630a2ec1cd5fbcd47d5c7ba3bf92806fc`](https://etherscan.io/tx/0x0b98ac1ccd2a6f0b83e066682b825b6630a2ec1cd5fbcd47d5c7ba3bf92806fc)). The analysis attributes the route to Across (Dark Forest metadata). | **T7.003** |
| 2026-12-22 07:06:40 | Second exploit transaction [`0xb8d012c2278e6e268d313f7c240960752ef25d793bfd2d9c45a444548402d0a4`](https://arbiscan.io/tx/0xb8d012c2278e6e268d313f7c240960752ef25d793bfd2d9c45a444548402d0a4) from contract [`0x28635036771724ecdd4df9b0465d5f3f4653271d`](https://arbiscan.io/address/0x28635036771724ecdd4df9b0465d5f3f4653271d): 190,000 USDT swapped in, 803 USDC deposited, 91,353,784.535911 shares minted and burned, the EOA receives 949.97126 USDT and 0.366288 USDC. | **T9.001** |
| 2026-12-22 07:08:35 | 949.843103 USDT arrives at the same Ethereum address ([`0x22d7b776f42d41de526d9a6c64ca2f2d96476272cea239ee9c32a144b1e83776`](https://etherscan.io/tx/0x22d7b776f42d41de526d9a6c64ca2f2d96476272cea239ee9c32a144b1e83776)). A 22,871.284986 USDC gateway input at 07:08:59 has no confirmed Ethereum settlement in the analysis. | **T7.003** |
| 2026-12-22 09:46:23 | The team's on-chain message to [`0x43b8c9040de3efd92f5e4b44c033c93fff21c036`](https://etherscan.io/address/0x43b8c9040de3efd92f5e4b44c033c93fff21c036) is sent from [`0x93cd82b9d4292a7871be8d281aba5991bb14a8c2`](https://etherscan.io/address/0x93cd82b9d4292a7871be8d281aba5991bb14a8c2) ([`0x0af5d1a1a8ae477862fd93a7015e3a9275e744ab006f6b09ebf14da8dba75121`](https://etherscan.io/tx/0x0af5d1a1a8ae477862fd93a7015e3a9275e744ab006f6b09ebf14da8dba75121)). It names the multisig [`0x3F2bdF387e75C9896F94C6BA1aC36754425aCf5F`](https://etherscan.io/address/0x3F2bdF387e75C9896F94C6BA1aC36754425aCf5F), offers a 10% bounty (about \$13,000) and sets a reply deadline of Thursday, 24 December 2026, 12:00 UTC. Defimon Alerts relays it at 09:46:31. OAK confirmed the transaction exists; the message text is read from the relay. | response |
| After 2026-12-22 | Pause, patch, affected-user reimbursement and any reply from the taker are undisclosed. | — |

Key addresses:

- Exploiter EOA — [`0xf722c805ed1888d4584a3ac92c958e281f036585`](https://arbiscan.io/address/0xf722c805ed1888d4584a3ac92c958e281f036585)
- Execution contracts — [`0x4bc7b56631e97843bee8127728555ae93ded7d08`](https://arbiscan.io/address/0x4bc7b56631e97843bee8127728555ae93ded7d08) (first), [`0x28635036771724ecdd4df9b0465d5f3f4653271d`](https://arbiscan.io/address/0x28635036771724ecdd4df9b0465d5f3f4653271d) (second)
- Vault proxy — [`0x6d1bd94cd572e51aa018ae6bf909ba61f8f8d4f9`](https://arbiscan.io/address/0x6d1bd94cd572e51aa018ae6bf909ba61f8f8d4f9)
- Vulnerable strategy (proxy / implementation) — [`0x2e9db0a46ab897d0e1e08cca9157d06b61f8112e`](https://arbiscan.io/address/0x2e9db0a46ab897d0e1e08cca9157d06b61f8112e) / [`0x5c1a809b482087c0ef664c9e42c04aeaeabae9bb`](https://arbiscan.io/address/0x5c1a809b482087c0ef664c9e42c04aeaeabae9bb)
- Strategy aggregator proxy — [`0xfe23a1d0e823f15a2b3af47f128dd2bd8b047a21`](https://arbiscan.io/address/0xfe23a1d0e823f15a2b3af47f128dd2bd8b047a21)
- Manipulated pool — [`0xbe3ad6a5669dc0b8b12febc03608860c31e2eef6`](https://arbiscan.io/address/0xbe3ad6a5669dc0b8b12febc03608860c31e2eef6)
- Intermediate wallet — [`0xb6fca6cf412d5a3d9e7d9662706c71b81b0bc353`](https://arbiscan.io/address/0xb6fca6cf412d5a3d9e7d9662706c71b81b0bc353)
- Ethereum recipient — [`0x43b8c9040de3efd92f5e4b44c033c93fff21c036`](https://etherscan.io/address/0x43b8c9040de3efd92f5e4b44c033c93fff21c036)
- Vault team multisig (per the message) — [`0x3F2bdF387e75C9896F94C6BA1aC36754425aCf5F`](https://etherscan.io/address/0x3F2bdF387e75C9896F94C6BA1aC36754425aCf5F)

## Fund flow

```oak-flow
as_of: 2026-12-23T12:00Z
nodes:
  - {id: lend1, chain: arbitrum, address: 0x6c247b1f6182318877311737bac0844baa518f5e, role: lending, label: "Flash-loan source 1 (Morpho per analysis)"}
  - {id: lend2, chain: arbitrum, address: 0x6ab707aca953edaefbc4fd23ba73294241490620, role: lending, label: "Flash-loan source 2 (Aave V3 per analysis)"}
  - {id: atk1, chain: arbitrum, address: 0x4bc7b56631e97843bee8127728555ae93ded7d08, role: attack-contract, label: "First execution contract"}
  - {id: aggr, chain: arbitrum, address: 0xfe23a1d0e823f15a2b3af47f128dd2bd8b047a21, role: vulnerable-contract, label: "Strategy aggregator (victim funds)"}
  - {id: eoa, chain: arbitrum, address: 0xf722c805ed1888d4584a3ac92c958e281f036585, role: attacker-eoa, label: "Exploiter EOA"}
  - {id: mid, chain: arbitrum, address: 0xb6fca6cf412d5a3d9e7d9662706c71b81b0bc353, role: intermediary, label: "Intermediate wallet"}
  - {id: gw, chain: arbitrum, address: 0x998d7c178a1f9607b47ea3a8e22426451b3ce707, role: bridge, label: "Gateway (Across-attributed route)"}
  - {id: eth, chain: ethereum, address: 0x43b8c9040de3efd92f5e4b44c033c93fff21c036, role: attacker-holding, label: "Ethereum recipient"}
edges:
  - {from: lend1, to: atk1, asset: USDT, amount: 100000, tx: 0x14ce35a216edfe50b756bab21473ef3b4ace06b98237a4187267bf3314abd96d, time: 2026-12-22T06:22:41Z, technique: T9.002, verified: oak}
  - {from: lend2, to: atk1, asset: USDT, amount: 280000, tx: 0x14ce35a216edfe50b756bab21473ef3b4ace06b98237a4187267bf3314abd96d, time: 2026-12-22T06:22:41Z, technique: T9.002, verified: oak}
  - {from: aggr, to: atk1, asset: USDT, amount: 129428.394123, tx: 0x14ce35a216edfe50b756bab21473ef3b4ace06b98237a4187267bf3314abd96d, time: 2026-12-22T06:22:41Z, technique: T9.001, verified: oak}
  - {from: atk1, to: lend1, asset: USDT, amount: 100000, tx: 0x14ce35a216edfe50b756bab21473ef3b4ace06b98237a4187267bf3314abd96d, time: 2026-12-22T06:22:41Z, verified: oak}
  - {from: atk1, to: lend2, asset: USDT, amount: 280140, tx: 0x14ce35a216edfe50b756bab21473ef3b4ace06b98237a4187267bf3314abd96d, time: 2026-12-22T06:22:41Z, verified: oak}
  - {from: atk1, to: eoa, asset: USDT, amount: 109852.485892, tx: 0x14ce35a216edfe50b756bab21473ef3b4ace06b98237a4187267bf3314abd96d, time: 2026-12-22T06:22:41Z, technique: T9.001, verified: oak}
  - {from: eoa, to: mid, asset: USDT, amount: 109852.485892, tx: 0x15962483da556664c28d4b5d197039d490058141abad29d389345736c2d79351, time: 2026-12-22T06:26:44Z, verified: source, source: saulcapital2026tld}
  - {from: mid, to: gw, asset: USDT, amount: 109832.485922, tx: 0x0e5ac37a4e7221e5c5b2b308c1920ed5982fd1e3eb07f8ca0ef8bd5917c69d32, time: 2026-12-22T06:58:27Z, technique: T7.003, verified: oak}
  - {from: gw, to: eth, asset: USDT, amount: 109823.806565, tx: 0x0b98ac1ccd2a6f0b83e066682b825b6630a2ec1cd5fbcd47d5c7ba3bf92806fc, time: 2026-12-22T06:58:35Z, technique: T7.003, verified: oak}
```

What the trace adds beyond the public analysis:

- **Token flows match.** OAK's lookup of both exploit transactions reproduces the loan, swap, deposit, mint, burn, payout and repayment amounts quoted above, and the 31,546,717.503555-share mint to the EOA.
- **Gateway hops.** On Arbitrum the 109,832.485922 USDT moves from the intermediate wallet through the gateway to [`0xe35e9842fceaca96570b734083f4a58e8f7c5f2a`](https://arbiscan.io/address/0xe35e9842fceaca96570b734083f4a58e8f7c5f2a) via [`0x7fb0be7fcce8cb60a20f050771b53134148dac10`](https://arbiscan.io/address/0x7fb0be7fcce8cb60a20f050771b53134148dac10); on Ethereum it arrives through [`0x9e64d18073cd8ec20e2680124d0551ba1629fa20`](https://etherscan.io/address/0x9e64d18073cd8ec20e2680124d0551ba1629fa20). The gateway is drawn as one node and the Ethereum hop is a single edge.
- **Not traced:** the 22,871.284986 USDC leg, the EOA to intermediate transfers (taken from the analysis, marked source), and anything the Ethereum recipient did after receiving USDT. The team's message asks for "117,400 DAI" back, so a swap from USDT is implied but not traced. The Ethereum address lookup returned HTTP 403, so the current balance is undisclosed.

## Root-cause evidence

- **Technique:** OAK-T9.001
- **Source:** <https://gist.github.com/saulcapital/84208391c7870587c4a1d74908fdf8ff>; <https://x.com/DefimonAlerts/status/2135311009539568117>
- **Source type:** independent-researcher
- **Confidence:** reported
- **Evidence:** One non-operator analysis, published the day of the attack by a GitHub account whose affiliation is undisclosed, names the mechanism (`catch` branch of `_valuationSqrtPriceX96()` falling back to `slot0()` after `observe()` reverted `OLD`) and gives block-level evidence. OAK re-derived the token movements of both transactions from on-chain data, which agree with the analysis, but did not re-run the contract source or the historical `observe()` call. The operator's on-chain message confirms the loss, the 111 depositors and the date but says nothing about the mechanism, so the operator has not confirmed the root cause. Still unknown: how long the fallback was reachable, whether other vaults share the implementation, and whether the Ethereum recipient replies.

## Public references

- `[saulcapital2026tld]` — GitHub gist "Exploit report: 0x14ce35a2…" (2026-12-22 10:40 UTC): <https://gist.github.com/saulcapital/84208391c7870587c4a1d74908fdf8ff>
- `[defimon2026tld]` — Defimon Alerts (X), relay of the TLD Save Vault on-chain message (2026-12-22 09:46 UTC): <https://x.com/DefimonAlerts/status/2135311009539568117>
- On-chain message transaction (Etherscan): <https://etherscan.io/tx/0x0af5d1a1a8ae477862fd93a7015e3a9275e744ab006f6b09ebf14da8dba75121>
- First exploit transaction (Arbiscan): <https://arbiscan.io/tx/0x14ce35a216edfe50b756bab21473ef3b4ace06b98237a4187267bf3314abd96d>
- Second exploit transaction (Arbiscan): <https://arbiscan.io/tx/0xb8d012c2278e6e268d313f7c240960752ef25d793bfd2d9c45a444548402d0a4>
