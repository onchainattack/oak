# ApeChain — native-yield bug let a self-destructed contract leave a copy of the attacker's balance, doubling it 28 times, then 138M APE was bridged out — ApeChain / Ethereum — 2026-12-02

**Loss:** **~\$9.87M** (138M real APE released from the ApeCoin Staking contract on Ethereum), per Blockaid: "unlocking ~138M real APE (~\$9.87M) from ApeCoin Staking on Ethereum". The operator (Yuga Labs' VP of blockchain, 0xQuit) says the team froze "the remaining ~130M on ApeChain" and offered "a bounty of 10% of the stolen value". Return of funds and a full post-mortem: undisclosed as of this entry.

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *primary*, operator-stated). ApeChain's native-yield feature let an account delegate its yield to another address. The attacker pointed the yield at a contract and self-destructed that contract in the same transaction. The operator says this would typically revert the whole transaction, but a bug left behind a copy of the attacker's balance, so each round doubled the balance. The caller was entitled to every call; the chain's balance bookkeeping was wrong. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md). The bridge leg (ApeOFTAdapter releasing real APE against the inflated balance) behaved as designed and has no separate OAK Technique here. The operator states the flaw was not in the bridge or token contracts.

**Attribution:** **unattributed** (attacker EOA [`0x484651FFAcF3f43fC4861b4190b880a4e15f3DB7`](https://etherscan.io/address/0x484651FFAcF3f43fC4861b4190b880a4e15f3DB7); no firm or government attribution to a named actor in the sources read).

**Key teaching point:** **A chain that mints its native token from its own accounting needs a conservation check outside that accounting: total native supply must be unable to rise by more than the real supply can justify, and the canonical bridge must cap what it will release per window.** Here the bridge honoured an inflated balance as real, and the only barrier between a chain-level bug and real APE on Ethereum was the operators' freeze of the part not yet bridged.

## Summary

On 2026-12-02 an attacker started with 1 APE on ApeChain and, in a single transaction, doubled their native balance 28 times to about 268M APE through a bug in ApeChain's native-yield code (operator: "From 1 ape to 268M ape in 28 rounds, all within a single transaction"; Blockaid names a CREATE2/SELFDESTRUCT loop). The attacker bridged 138M APE through the official LayerZero OFT adapter, which released real APE from the ApeCoin Staking contract on Ethereum. The team froze the remaining ~130M on ApeChain and paused the chain. On Ethereum the attacker sold APE and moved 4,431.84 ETH to one holding address (traced by OAK). Blockaid reported the exploit as ongoing at 18:48 UTC; the operator posted its statement at 20:20 UTC.

## Timeline (UTC)

Stages: **Flaw** (native-yield code on ApeChain) → **Take** (balance doubling, then bridge) → **Money** (sales on Ethereum, ETH to one wallet) → **Response** (pause, freeze, bounty). Times for the two transactions are from block explorers, read by OAK; the other times are from the cited posts.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-02 (undisclosed) | ApeChain's native yield let an account delegate yield to another address, and a self-destruct inside the same transaction left behind a copy of the delegator's balance instead of reverting. Since when the flaw existed and how it was found: undisclosed. | **T9.016** |
| Before 2026-12-02 18:03 (undisclosed) | Preparation: funding of the attacker EOA and deployment of the attack contract [`0x6C2e749Eab6930450397B886D0a3347b98ebc60C`](https://apechain.calderaexplorer.xyz/address/0x6C2e749Eab6930450397B886D0a3347b98ebc60C) are not traced by OAK; undisclosed. | — |
| 2026-12-02 18:03:34, [`0xee4ab556e8073393ee779d7381fed7528e520bf47f3e4145d56f643ac6cde949`](https://apechain.calderaexplorer.xyz/tx/0xee4ab556e8073393ee779d7381fed7528e520bf47f3e4145d56f643ac6cde949) | Attack transaction on ApeChain, sent by the attacker EOA with a value of 1 APE to the attack contract, status success (traced by OAK; tx hash first given by RektRadar). Per the operator, the balance doubled 28 times in this one transaction, 1 APE to ~268M APE. | **T9.016** |
| 2026-12-02 18:04:59, [`0xc3b927a9aa06fb89b865edc21848f3bc9bab878a416326bb7d7c91dcec8de5f6`](https://etherscan.io/tx/0xc3b927a9aa06fb89b865edc21848f3bc9bab878a416326bb7d7c91dcec8de5f6) | Ethereum: LayerZero `execute302` released 138,000,000 APE from ApeCoinStaking [`0x5954ab967bc958940b7eb73ee84797dc8a2afbb9`](https://etherscan.io/address/0x5954ab967bc958940b7eb73ee84797dc8a2afbb9) via ApeOFTAdapter [`0x5182fede730b31a9cf7f49c5781214b4a99f2370`](https://etherscan.io/address/0x5182fede730b31a9cf7f49c5781214b4a99f2370) to the attacker (traced by OAK). | **T9.016** |
| 2026-12-02 18:48 | Blockaid posts that it "detected an ongoing exploit on @apecoin" ([post](https://x.com/blockaid_/status/2128199662834499933)). | response |
| 2026-12-02 20:17 onward | On Ethereum the attacker approves APE and calls [`0x3d90f66B534Dd8482b181e24655A9e8265316BE9`](https://etherscan.io/address/0x3d90f66B534Dd8482b181e24655A9e8265316BE9), an unlabelled TransparentUpgradeableProxy, repeatedly with method `0x47ee97ff`, for example [`0x3a046b95f915ce7832414c9f37134f8c30490b89ea33dd8beaaf52d45383ecf9`](https://etherscan.io/tx/0x3a046b95f915ce7832414c9f37134f8c30490b89ea33dd8beaaf52d45383ecf9) at 20:37:35 (traced by OAK). The operator says the attacker "steadily" sold the funds on Ethereum mainnet. The purpose of method `0x47ee97ff` and the total sold: undisclosed. | — |
| 2026-12-02 20:32:47 to 20:38:35 | The attacker sent 1 ETH ([`0x0a2e7620b110400643e8065ceda73deff282ece69d4f2278dc12c967c00af683`](https://etherscan.io/tx/0x0a2e7620b110400643e8065ceda73deff282ece69d4f2278dc12c967c00af683)), 2,000 ETH ([`0x3aa1eebf7bb15be410387d4f975c58def36f328d3c30c1e3b9461d058bd72110`](https://etherscan.io/tx/0x3aa1eebf7bb15be410387d4f975c58def36f328d3c30c1e3b9461d058bd72110)) and 2,430.84 ETH ([`0x768149ea2e0be56b95101a2c8cd6b45f905cf833e2947deae9d53b41577ffe3e`](https://etherscan.io/tx/0x768149ea2e0be56b95101a2c8cd6b45f905cf833e2947deae9d53b41577ffe3e)) to one holding address, [`0x6a3b551196998e97A83c7e318F723Ed2Be546fCD`](https://etherscan.io/address/0x6a3b551196998e97A83c7e318F723Ed2Be546fCD), which held 4,431.84219369 ETH when OAK checked on 2026-12-09 (traced by OAK). | — |
| 2026-12-02 20:20 | Operator statement: ApeChain paused, 130M APE frozen, 138M APE bridged out, work with Caldera, SEAL911 and exchanges, 10% bounty, full post-mortem promised ([post](https://x.com/0xQuit/status/2128222775961944275)). | response |
| 2026-12-04 18:00 | Bounty deadline under the SEAL Safe Harbor framework: return of the remaining bridged APE and all sale proceeds to a Yuga Labs multisig, bounty capped at about 989,598 USDC (relayed by RektRadar; not read from the primary post). OAK found no return transfer from the attacker EOA to the holding wallet or any named multisig; the outcome is undisclosed. | response |

Key addresses:

- Attacker EOA (same address on ApeChain and Ethereum) — [`0x484651FFAcF3f43fC4861b4190b880a4e15f3DB7`](https://etherscan.io/address/0x484651FFAcF3f43fC4861b4190b880a4e15f3DB7)
- Attack contract on ApeChain — [`0x6C2e749Eab6930450397B886D0a3347b98ebc60C`](https://apechain.calderaexplorer.xyz/address/0x6C2e749Eab6930450397B886D0a3347b98ebc60C)
- Bridge adapter (victim path) — ApeOFTAdapter [`0x5182fede730b31a9cf7f49c5781214b4a99f2370`](https://etherscan.io/address/0x5182fede730b31a9cf7f49c5781214b4a99f2370)
- APE source — ApeCoinStaking [`0x5954ab967bc958940b7eb73ee84797dc8a2afbb9`](https://etherscan.io/address/0x5954ab967bc958940b7eb73ee84797dc8a2afbb9)
- LayerZero executor proxy that delivered the release — [`0x173272739bd7aa6e4e214714048a9fe699453059`](https://etherscan.io/address/0x173272739bd7aa6e4e214714048a9fe699453059)
- Sale route (unlabelled proxy) — [`0x3d90f66B534Dd8482b181e24655A9e8265316BE9`](https://etherscan.io/address/0x3d90f66B534Dd8482b181e24655A9e8265316BE9)
- ETH holding address — [`0x6a3b551196998e97A83c7e318F723Ed2Be546fCD`](https://etherscan.io/address/0x6a3b551196998e97A83c7e318F723Ed2Be546fCD). The attacker EOA also sent worthless look-alike tokens to many addresses that start `0x6a3b` and end `fCD`, so match the whole address, never its ends.

## Fund flow

The ApeChain-side doubling is a balance change inside one transaction, not a transfer, so it is not drawn. The flow starts at the bridge release on Ethereum.

```oak-flow
as_of: 2026-12-09T12:00Z
nodes:
  - {id: stake, chain: ethereum, address: 0x5954ab967bc958940b7eb73ee84797dc8a2afbb9, role: victim, label: "ApeCoinStaking"}
  - {id: oft, chain: ethereum, address: 0x5182fede730b31a9cf7f49c5781214b4a99f2370, role: bridge, label: "ApeOFTAdapter"}
  - {id: atk, chain: ethereum, address: 0x484651ffacf3f43fc4861b4190b880a4e15f3db7, role: attacker-eoa, label: "Attacker EOA"}
  - {id: hold, chain: ethereum, address: 0x6a3b551196998e97a83c7e318f723ed2be546fcd, role: attacker-holding, label: "ETH holding address"}
edges:
  - {from: stake, to: oft, asset: APE, amount: 138000000, tx: 0xc3b927a9aa06fb89b865edc21848f3bc9bab878a416326bb7d7c91dcec8de5f6, time: 2026-12-02T18:04:59Z, technique: T9.016, verified: oak}
  - {from: oft, to: atk, asset: APE, amount: 138000000, tx: 0xc3b927a9aa06fb89b865edc21848f3bc9bab878a416326bb7d7c91dcec8de5f6, time: 2026-12-02T18:04:59Z, technique: T9.016, verified: oak}
  - {from: atk, to: hold, asset: ETH, amount: 1, tx: 0x0a2e7620b110400643e8065ceda73deff282ece69d4f2278dc12c967c00af683, time: 2026-12-02T20:32:47Z, verified: oak}
  - {from: atk, to: hold, asset: ETH, amount: 2000, tx: 0x3aa1eebf7bb15be410387d4f975c58def36f328d3c30c1e3b9461d058bd72110, time: 2026-12-02T20:33:35Z, verified: oak}
  - {from: atk, to: hold, asset: ETH, amount: 2430.84, tx: 0x768149ea2e0be56b95101a2c8cd6b45f905cf833e2947deae9d53b41577ffe3e, time: 2026-12-02T20:38:35Z, verified: oak}
```

The three ETH transfers sum to 4,431.84 ETH, equal to the holding address's balance on 2026-12-09. The APE-to-ETH sale steps between the release and the ETH transfers were not fully traced and are not drawn.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/0xQuit/status/2128222775961944275>; <https://x.com/blockaid_/status/2128199662834499933>; <https://www.rektradar.xyz/web3-daily-exploits-03-dec-2026-apechain-987m-hydration-223m/>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** The operator's own statement describes the mechanism: native yield delegated to a contract that self-destructs in the same transaction, a bug leaving a copy of the balance, 28 doublings from 1 APE to 268M APE, and "This was not a bug within the token or the bridge contracts, but the chain itself." Blockaid independently names a CREATE2/SELFDESTRUCT loop. OAK confirmed on-chain the 1 APE attack transaction on ApeChain and the 138,000,000 APE release on Ethereum. Still unknown: the exact flawed code path, the patch, the full post-mortem (promised by the operator), and whether any funds were returned.

## Public references

- `[quit2026]` — 0xQuit (Yuga Labs), X statement (2026-12-02): <https://x.com/0xQuit/status/2128222775961944275>
- `[blockaid2026]` — Blockaid, X post (2026-12-02): <https://x.com/blockaid_/status/2128199662834499933>
- `[rektradar2026]` — RektRadar, "Web3 Daily Exploits 03 Dec 2026" (2026-12-03), read through a summarising fetch, so its figures are relayed: <https://www.rektradar.xyz/web3-daily-exploits-03-dec-2026-apechain-987m-hydration-223m/>
- `[w3igg2026]` — Web3 is Going Just Great, ApeChain entry (2026-12-03), relayed: <https://www.web3isgoinggreat.com/>
