# NFTStrategy — `buyTargetNFT()` let anyone make a strategy contract call any contract, so the strategy "bought" its own NFT inventory from a Seaport listing it was made to sign — NFTStrategy (CHMPSTR and related) / Ethereum — 2026-12-05

**Loss:** **No USD figure published.** 366 Chimpers, 37 Quirkies and 15 Sweeps NFTs left the strategy contracts, per the 0xQuit post ("366 Chimpers, 37 Quirkies, and 15 Sweeps NFTs"). OAK's own count of the transfer events agrees (366, 37 and 15, below). **343 Chimpers were recovered** to the Chimpers treasury on-chain at 10:12:47 UTC (OAK traced the `rescueStolen` call); the post says 344 were locked and 22 sold, and the 37 Quirkies "were unfortunately sold before mitigation" (same post).

**OAK Techniques observed:** **OAK-T9.004** (Access-Control Misconfiguration — *primary, per 0xQuit's analysis and OAK's trace*. `buyTargetNFT()` had no gate on the call target or calldata, so any caller could make the strategy contract call any contract. The caller made it call Seaport with an order whose offerer was the strategy itself. Seaport skips the signature check when the offerer is also `msg.sender`, so the "listing" needed no signature from the strategy. A control on the target and calldata, or on who may call, would have stopped it. See [`techniques/T9.004-access-control-misconfiguration.md`](../techniques/T9.004-access-control-misconfiguration.md)). Same sub-pattern as the Pennysia Settlement V1 arbitrary external call (see [that example](2026-11-pennysia-settlement-v1-arbitrary-external-call-residual-approvals.md)); here the contract's own inventory was taken, not user approvals. No second Technique fits the sales on Seaport and the swap on CoW Swap; OAK did not force one. No technique page covers a token-policy lock (ERC721C blacklist) used as a recovery control; it is recorded here as a response only.

**Attribution:** **unattributed.** The attacker EOA is [`0xe969ef90ed7b81382a7126abed9367d38c60b0b0`](https://etherscan.io/address/0xe969ef90ed7b81382a7126abed9367d38c60b0b0). No source names a person or group, and OAK found none.

**Key teaching point:** **A contract that holds assets must not let the caller pick the target and calldata of its own external calls.** `buyTargetNFT()` was meant to buy NFTs on the strategy's behalf. Because the target was caller-chosen, the strategy became a signer of orders for anyone, and Seaport's the offerer-equals-caller shortcut turned that into a free purchase of everything it held. Restrict the target to a fixed marketplace and the selector to the buy functions, and forbid the strategy from being the offerer of any order it relays.

## Summary

NFTStrategy contracts (each a small vault for one NFT collection) hold NFTs and have a public `buyTargetNFT()` function. According to 0xQuit's post of 2026-12-05 08:12 UTC, the function "lets anyone make the strategy contract call any other contract". The attacker pointed it at Seaport with an order in which the strategy was the offerer, listing every NFT it held for 1 wei each. Seaport does not require the offerer's signature when the offerer is the caller, and here the caller was the strategy. In the post's words the attacker bought "the strategy's entire inventory for dust in a single call". OAK read the on-chain calls: the attacker's contract called the strategy, the strategy called Seaport with 1 wei of value, and Seaport moved the NFTs out through OpenSea's conduit to the attacker's contract. This was done once per collection: the ChimpStrategy, the StreetStrategy (Quirkies) and the SweepStrategy (15 NFTsweeps NFTs). The post says the issue needs an OpenSea approval, which "only a small subset of strategy contracts implemented" so their listings would show on OpenSea's frontend. About 343 Chimpers were recovered. The post says the Chimpers were locked by blacklisting the attacker's wallet and the strategy contracts on ERC721C List 13. The Quirkies were sold before mitigation.

## Timeline (UTC)

Stages: **Flaw** (the public call path) → **Preparation** (funding, attack contract) → **Take** (three collections emptied) → **Money** (sales, swap) → **Response** (freeze, rescue). Times are Ethereum block times from OAK's trace (`tools/explorer.py` and Blockscout) unless a source is named. The attacker's contract was not verified, so the exact calldata is read from the call trace, not source code.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-05 (undisclosed) | `buyTargetNFT()` on the strategy contracts accepted a caller-chosen target and calldata. Only strategies that had given OpenSea an approval (so their listings show on OpenSea) were exposed, per 0xQuit. When the code shipped is undisclosed. | **T9.004** |
| 2026-12-05 05:58:23 | The attacker EOA received 3.97822627 ETH from the Mayan Swift destination contract [`0xd78d199f8c402e7b5cc2abe278df0412400a3bae`](https://etherscan.io/address/0xd78d199f8c402e7b5cc2abe278df0412400a3bae) ([tx](https://etherscan.io/tx/0x602d29d3b5e47a86ff31218b5d9c0e07f801fbfc626795c69de4ce5631dd26ca)), traced by OAK. The source chain is undisclosed. | — |
| 2026-12-05 06:05:35 to 06:06:23 | The EOA bought one Chimpers and three Quirkies on Seaport from other holders for 0.3339, 0.334, 1.084998 and 1.085 ETH, e.g. [tx](https://etherscan.io/tx/0x21b20e61d0d9f58a4361560ded1af3476820a662cbc5cfe0aee30fddfac80517), traced by OAK. Why these were bought is undisclosed. | — |
| 2026-12-05 06:25:35 | The EOA deployed the attack contract [`0x9c87a5b8b2D7DeF013F82fFc5099247629d1f79f`](https://etherscan.io/address/0x9c87a5b8b2D7DeF013F82fFc5099247629d1f79f) ([tx](https://etherscan.io/tx/0x48bc5b865ffb44b263c5120409e4fbebd0db64e5d567af2f38f6aab17a801f7f)). Its constructor sets approvals on the Chimpers contract for the OpenSea conduit [`0x1E0049783F008A0085193E00003D00cd54003c71`](https://etherscan.io/address/0x1E0049783F008A0085193E00003D00cd54003c71) and on WETH, traced by OAK. | — |
| 2026-12-05 06:26:59 and 06:27:11 (blocks 26562170 and 26562171) | The attack contract called the ChimpStrategy [`0x3ca20831ebea5c99aa6e574d83f0a7c733f7e4d0`](https://etherscan.io/address/0x3ca20831ebea5c99aa6e574d83f0a7c733f7e4d0); the strategy called Seaport 1.6 with 1 wei; Seaport moved the NFTs through the conduit to the attack contract. 202 Chimpers in [the first tx](https://etherscan.io/tx/0x34b703ae0a767ed08064542e97bac9b6f234058a1660557a0f6f4aa4a20c52ae) and 164 in [the second](https://etherscan.io/tx/0x4f8c7f5410f41d0157bc4b1f1b900c92552251c89b14192bf768711568688cc3) = 366, matching the post. Traced by OAK. | **T9.004** |
| 2026-12-05 06:27:23 to 06:28:23 | The attack contract moved the Chimpers to the EOA in four `0x2d10ea49` calls of 80 each ([first](https://etherscan.io/tx/0x910dee868fafede1d1def4cb9484f40d656806ce2ca8b356cfe5d64f53eac7ac)), then `sweep()` returned its WETH to the EOA ([tx](https://etherscan.io/tx/0xd5fddb497b7f33e1a6a22bee83c476bee847a6a5144d6f3046839f1004a6b0d3)). Traced by OAK. | **T9.004** |
| 2026-12-05 06:31:59 to 06:32:23 | A second attack contract [`0x154D25945EA749453B1D4D881B210227C5Bf4E8c`](https://etherscan.io/address/0x154D25945EA749453B1D4D881B210227C5Bf4E8c) took 37 Quirkies from the StreetStrategy [`0xe789dE4a9F6CDA9c829e6bb9C96452331738fbFC`](https://etherscan.io/address/0xe789dE4a9F6CDA9c829e6bb9C96452331738fbFC) in one call ([tx](https://etherscan.io/tx/0xe0f14450635e0d14ddffcb8b723ad114070377af3fbd9831e457e77b9676cbc7)) and forwarded them to the EOA ([tx](https://etherscan.io/tx/0x4b3e04313d30945844f22a10671e49ee2de01afa012fa4a45fc401337e2ac27b)). Traced by OAK. | **T9.004** |
| 2026-12-05 06:35:11 to 06:35:35 | A third attack contract [`0xf072B0E1eF9C402b3DdC2d4D4734d459513c327D`](https://etherscan.io/address/0xf072B0E1eF9C402b3DdC2d4D4734d459513c327D) took 15 NFTsweeps NFTs from the SweepStrategy [`0xB072951Bb2Fb34490EF2c216066af684042D7480`](https://etherscan.io/address/0xB072951Bb2Fb34490EF2c216066af684042D7480) in one call ([tx](https://etherscan.io/tx/0x965f0d3bc866125a8bebbcc7376471e4d8e2b0dbe3ea3d2f11abef80522ae648)) and forwarded them to the EOA ([tx](https://etherscan.io/tx/0x306e28c6baac973d5ff03ca167c17bb893e024bc4faa467066cc0dbb8c4401e0)). Traced by OAK. | **T9.004** |
| 2026-12-05 06:40:59 to 07:13:59 | The EOA sold NFTs on Seaport through `fulfillAvailableAdvancedOrders` ([first](https://etherscan.io/tx/0xb6d2b9a3958a01b8362de40d4d3801263c240c255fd1157e3ac70a57f6b31876)) and received 12 ETH payments from Seaport totalling 5.592136 ETH between 06:44:59 and 07:07:59. Traced by OAK. RektRadar puts the Chimpers sales at about 06:41 to 06:52 (relayed). | — |
| 2026-12-05 06:59:35 | The address [`0x6Cc435F69fbac8cCdDc8757E46A9D4376FDB16b5`](https://etherscan.io/address/0x6Cc435F69fbac8cCdDc8757E46A9D4376FDB16b5) (Blockscout label: Chimpers deployer) called `setSeaport(false)` on the ChimpStrategy ([tx](https://etherscan.io/tx/0x5044ade5e16f143f31e3bc9dabcc82f6d5a1e06af436794ab3b93d2591491954)), which closes the Seaport path. Traced by OAK. RektRadar says transfers from the attacker's wallet were blocked at 06:58 (relayed). | response |
| 2026-12-05 08:12:25 | 0xQuit posted the explanation and the ERC721C blacklisting ([post](https://x.com/0xQuit/status/2129126736181043509)). | response |
| 2026-12-05 09:06 to 09:49 | The EOA unwrapped 21.0066 WETH and sent 13 ETH and 14.56304951 ETH (27.56304951 ETH) to CoW Swap Eth Flow [`0xba3cb449bd2b4adddbc894d8697f5170800eadec`](https://etherscan.io/address/0xba3cb449bd2b4adddbc894d8697f5170800eadec) ([first tx](https://etherscan.io/tx/0x7be29ff173c27e08b7f1a93ad31dad813b5c89d3017a88df3d3363bd699b97b1)). What the orders bought and where it went next is not visible in the Eth Flow transfers (undisclosed). Traced by OAK. | — |
| 2026-12-05 10:12:47 | `rescueStolen` on the Chimpers contract moved Chimpers from the attacker EOA to the Chimpers treasury (`chimperstreasury.eth`) [`0x7490a603e155502A79BA2cee2372d952A6D8060c`](https://etherscan.io/address/0x7490a603e155502A79BA2cee2372d952A6D8060c) ([tx](https://etherscan.io/tx/0xeedb1f0b419811eff02087635060994290aa3b956c3fb6c316ec6c3a681de1c8)). OAK counted 343 Chimpers going from the EOA to that address in the EOA's token transfers; RektRadar also says 343 (relayed). | response |

Key addresses:

- Attacker EOA — [`0xe969ef90ed7b81382a7126abed9367d38c60b0b0`](https://etherscan.io/address/0xe969ef90ed7b81382a7126abed9367d38c60b0b0)
- Attack contract (Chimpers) — [`0x9c87a5b8b2D7DeF013F82fFc5099247629d1f79f`](https://etherscan.io/address/0x9c87a5b8b2D7DeF013F82fFc5099247629d1f79f)
- Attack contract (Quirkies) — [`0x154D25945EA749453B1D4D881B210227C5Bf4E8c`](https://etherscan.io/address/0x154D25945EA749453B1D4D881B210227C5Bf4E8c)
- Attack contract (NFTsweeps) — [`0xf072B0E1eF9C402b3DdC2d4D4734d459513c327D`](https://etherscan.io/address/0xf072B0E1eF9C402b3DdC2d4D4734d459513c327D)
- Vulnerable contract (ChimpStrategy) — [`0x3ca20831ebea5c99aa6e574d83f0a7c733f7e4d0`](https://etherscan.io/address/0x3ca20831ebea5c99aa6e574d83f0a7c733f7e4d0)
- Vulnerable contract (StreetStrategy, Quirkies) — [`0xe789dE4a9F6CDA9c829e6bb9C96452331738fbFC`](https://etherscan.io/address/0xe789dE4a9F6CDA9c829e6bb9C96452331738fbFC)
- Vulnerable contract (SweepStrategy) — [`0xB072951Bb2Fb34490EF2c216066af684042D7480`](https://etherscan.io/address/0xB072951Bb2Fb34490EF2c216066af684042D7480)
- Seaport 1.6 — [`0x0000000000000068F116a894984e2DB1123eB395`](https://etherscan.io/address/0x0000000000000068F116a894984e2DB1123eB395)
- OpenSea conduit — [`0x1E0049783F008A0085193E00003D00cd54003c71`](https://etherscan.io/address/0x1E0049783F008A0085193E00003D00cd54003c71)
- Recovery destination (Chimpers treasury) — [`0x7490a603e155502A79BA2cee2372d952A6D8060c`](https://etherscan.io/address/0x7490a603e155502A79BA2cee2372d952A6D8060c)

## Fund flow

The NFTs are listed as assets with their token names (CHIMP for Chimpers, QRKS for Quirkies, NFTsweeps for the sweeps NFTs); counts are numbers of tokens. The attacker's sale proceeds in ETH are the Seaport payments received by the EOA.

```oak-flow
as_of: 2026-12-09T13:53Z
nodes:
  - {id: may, chain: ethereum, address: 0xd78d199f8c402e7b5cc2abe278df0412400a3bae, role: bridge, label: "Mayan Swift destination"}
  - {id: atk, chain: ethereum, address: 0xe969ef90ed7b81382a7126abed9367d38c60b0b0, role: attacker-eoa, label: "Attacker EOA"}
  - {id: ac1, chain: ethereum, address: 0x9c87a5b8b2D7DeF013F82fFc5099247629d1f79f, role: attack-contract, label: "Attack contract (Chimpers)"}
  - {id: ac2, chain: ethereum, address: 0x154D25945EA749453B1D4D881B210227C5Bf4E8c, role: attack-contract, label: "Attack contract (Quirkies)"}
  - {id: ac3, chain: ethereum, address: 0xf072B0E1eF9C402b3DdC2d4D4734d459513c327D, role: attack-contract, label: "Attack contract (NFTsweeps)"}
  - {id: chs, chain: ethereum, address: 0x3ca20831ebea5c99aa6e574d83f0a7c733f7e4d0, role: vulnerable-contract, label: "ChimpStrategy"}
  - {id: sts, chain: ethereum, address: 0xe789dE4a9F6CDA9c829e6bb9C96452331738fbFC, role: vulnerable-contract, label: "StreetStrategy (Quirkies)"}
  - {id: sws, chain: ethereum, address: 0xB072951Bb2Fb34490EF2c216066af684042D7480, role: vulnerable-contract, label: "SweepStrategy"}
  - {id: sea, chain: ethereum, address: 0x0000000000000068F116a894984e2DB1123eB395, role: dex, label: "Seaport 1.6"}
  - {id: cow, chain: ethereum, address: 0xba3cb449bd2b4adddbc894d8697f5170800eadec, role: dex, label: "CoW Swap Eth Flow"}
  - {id: tre, chain: ethereum, address: 0x7490a603e155502A79BA2cee2372d952A6D8060c, role: returned, label: "Chimpers treasury"}
edges:
  - {from: may, to: atk, asset: ETH, amount: 3.97822627, tx: 0x602d29d3b5e47a86ff31218b5d9c0e07f801fbfc626795c69de4ce5631dd26ca, time: 2026-12-05T05:58:23Z, verified: oak}
  - {from: chs, to: ac1, asset: CHIMP, amount: 366, tx: 0x34b703ae0a767ed08064542e97bac9b6f234058a1660557a0f6f4aa4a20c52ae, time: 2026-12-05T06:26:59Z, time_last: 2026-12-05T06:27:11Z, tx_count: 2, technique: T9.004, verified: oak}
  - {from: ac1, to: atk, asset: CHIMP, amount: 320, tx: 0x910dee868fafede1d1def4cb9484f40d656806ce2ca8b356cfe5d64f53eac7ac, time: 2026-12-05T06:27:23Z, time_last: 2026-12-05T06:27:59Z, tx_count: 4, technique: T9.004, verified: oak}
  - {from: sts, to: ac2, asset: QRKS, amount: 37, tx: 0xe0f14450635e0d14ddffcb8b723ad114070377af3fbd9831e457e77b9676cbc7, time: 2026-12-05T06:31:47Z, technique: T9.004, verified: oak}
  - {from: ac2, to: atk, asset: QRKS, amount: 37, tx: 0x4b3e04313d30945844f22a10671e49ee2de01afa012fa4a45fc401337e2ac27b, time: 2026-12-05T06:31:59Z, technique: T9.004, verified: oak}
  - {from: sws, to: ac3, asset: NFTsweeps, amount: 15, tx: 0x965f0d3bc866125a8bebbcc7376471e4d8e2b0dbe3ea3d2f11abef80522ae648, time: 2026-12-05T06:35:11Z, technique: T9.004, verified: oak}
  - {from: ac3, to: atk, asset: NFTsweeps, amount: 15, tx: 0x306e28c6baac973d5ff03ca167c17bb893e024bc4faa467066cc0dbb8c4401e0, time: 2026-12-05T06:35:23Z, technique: T9.004, verified: oak}
  - {from: sea, to: atk, asset: ETH, amount: 5.592136, tx: 0xef8b759b140fa3b7a6729a6c53f170681fb201be177374d4b96f7345e4a43913, time: 2026-12-05T06:44:59Z, time_last: 2026-12-05T07:07:59Z, tx_count: 12, verified: oak}
  - {from: atk, to: cow, asset: ETH, amount: 27.56304951, tx: 0x7be29ff173c27e08b7f1a93ad31dad813b5c89d3017a88df3d3363bd699b97b1, time: 2026-12-05T09:16:59Z, time_last: 2026-12-05T09:49:23Z, tx_count: 2, verified: oak}
  - {from: atk, to: tre, asset: CHIMP, amount: 343, tx: 0xeedb1f0b419811eff02087635060994290aa3b956c3fb6c316ec6c3a681de1c8, time: 2026-12-05T10:12:47Z, verified: oak}
```

What the trace adds beyond the sources:

- The post says the attacker bought the inventory in "the next block". OAK sees two buy calls per Chimpers batch in consecutive blocks 26562170 and 26562171, from an attack contract the EOA deployed about a minute earlier, and one call each for Quirkies and Sweeps. The strategy itself calls Seaport with 1 wei of value in each call.
- The counts match the post: 202 + 164 = 366 Chimpers, 37 Quirkies, 15 NFTsweeps. Each of the Chimpers buy calls also shows 2 Chimpers moving back from the attack contract to the strategy; OAK did not work out why.
- The EOA's token transfers show 364 Chimpers received from the Chimpers attack contract. The four calls in the table carry 320 of them; the other 44 moved in calls OAK did not open. The 2-token gap to 366 may be the 2 Chimpers that went back to the strategy; that is OAK's inference only.
- 343 Chimpers went from the EOA to the treasury. The post says 344 were locked; RektRadar and OAK say 343. OAK counted 22 other outgoing Chimpers transfers from the EOA, 2 of which went to the attack contract and 2 to a seller address.
- The 5.592136 ETH figure is the sum of 12 internal ETH payments from Seaport to the EOA between 06:44:59 and 07:07:59. It covers the sales OAK could see in that window. The `tx` on that edge is the first of them: [`0xef8b759b140fa3b7a6729a6c53f170681fb201be177374d4b96f7345e4a43913`](https://etherscan.io/tx/0xef8b759b140fa3b7a6729a6c53f170681fb201be177374d4b96f7345e4a43913).
- 27.56304951 ETH went to CoW Swap Eth Flow. CoW orders are filled off-chain by solvers, so the output asset and recipient are undisclosed.
- Not traced: the source chain of the Mayan funding, and the EOA's remaining balance. The EOA held 0.00986425 ETH at 2026-12-09 13:53 UTC (OAK lookup).

## Root-cause evidence

- **Technique:** OAK-T9.004
- **Source:** <https://x.com/0xQuit/status/2129126736181043509>; <https://www.rektradar.xyz/web3-daily-exploits-05-dec-2026-peakdefi-34k-referral-flash/>; OAK's trace of the calls and transfers above.
- **Source type:** independent-researcher
- **Confidence:** corroborated
- **Evidence:** Source types: 0xQuit's post (the author says he blacklisted the wallet, but his formal role at NFTStrategy is not stated in it) and a RektRadar daily roundup (news). The post names the flaw (`buyTargetNFT()` accepts a caller-chosen target), the order shape (the strategy as offerer, 1 wei per NFT) and Seaport's skipped signature check. OAK's call trace independently shows the attack contract calling the strategy, the strategy calling Seaport with 1 wei, and the NFTs moving to the attacker. RektRadar relays the same mechanism and the recovery. It is not `confirmed`: no operator post-mortem or published fix was found, and the unverified attack contract's calldata was not decoded. Open: the root-cause source code of `buyTargetNFT()` was not read (the implementation [`0x3F59F76f8249347A90D80f874Dee2AC87797c6ce`](https://etherscan.io/address/0x3F59F76f8249347A90D80f874Dee2AC87797c6ce) sits behind the ChimpStrategy proxy); which other strategies had the OpenSea approval; and whether any other collections were touched.

## Public references

- `[quit2026nftstrategy]` — 0xQuit on X, NFTStrategy exploit explanation and ERC721C blacklisting (2026-12-05): <https://x.com/0xQuit/status/2129126736181043509>
- `[rektradar2026nftstrategy]` — RektRadar, "Web3 daily exploits 05 Dec 2026" (2026-12-05): <https://www.rektradar.xyz/web3-daily-exploits-05-dec-2026-peakdefi-34k-referral-flash/>
