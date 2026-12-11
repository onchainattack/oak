# Hydration — oracle receiver accepted a Wormhole price message from an unexpected sender, setting SPY to \$2B and allowing undercollateralized borrows — Hydration / Polkadot (EVM), Base, Ethereum — 2026-12-03

**Loss:** **~\$2.23M** (about 1,421 ETH, per Hydration's own post: "Around 1,421 ETH (~\$2.23M) left Hydration"). Hydration says the remaining affected funds are frozen on-chain and reclaimable by the protocol, and that it sent the attacker an on-chain message offering a bounty. As of 2026-12-09 OAK found no source reporting a return. Hydration's post says "More updates will follow"; OAK found no later update.

**OAK Techniques observed:** **OAK-T10.002** (Message-Verification Bypass — *primary*, per CertiK as relayed by RektRadar; not yet confirmed by the operator). A Wormhole price message that the attacker published from their own address on Base was accepted by Hydration's oracle receiver even though it did not come from the usual price emitter, and it set the SPY price. The check that failed is the one on the message's origin, not a cryptographic one. See [`techniques/T10.002-message-verification-bypass.md`](../techniques/T10.002-message-verification-bypass.md). **OAK-T7.001** (Mixer-Routed Hop — proceeds sent to the Tornado Cash router, traced by OAK). The follow-on borrow against a false price is the same oracle-trust failure and is not mapped to a second Technique; T9.001 describes price manipulation of the oracle's input venues, which is not what the sources describe here.

**Attribution:** **unattributed** (attack address `0x0da7a527940cddfd8c4e6abfe671f07d41769f21`, named by CertiK; no source links it to a person or group).

**Key teaching point:** **A price-feed receiver must check the message's source chain and emitter address against an allowlist, and must reject a price that jumps by orders of magnitude, before it writes the price that lending reads.** Here a message from an arbitrary Base address set one collateral asset to \$2B, and 0.01 SPY of collateral then supported 19 borrows. Either check, enforced in the receiver, breaks the first step.

## Summary

On 2026-12-03 Hydration (a Polkadot DeFi protocol) announced it was responding to an active exploit. About 1,421 ETH (~\$2.23M) had left the protocol, operations were paused, and the affected path was shut. CertiK's alert, posted at 10:08 UTC, said "An unauthorized Wormhole price message set SPY to \$2B, enabling undercollateralized borrows." The attacker's address is `0x0da7a527940cddfd8c4e6abfe671f07d41769f21`. RektRadar's daily brief relays CertiK's analysis in more detail: the message was published from the attacker's own address on Base, was accepted by the Hydration oracle receiver although it did not come from the usual price emitter, and the attacker then ran 19 borrows across 17 assets in roughly 90 seconds against 0.01 SPY of collateral. It also relays that a Hydration team member pointed to a bug in the Substrate EVM compatibility layer (Frontier), involving renounced ownership keys. OAK traced the Ethereum side: ETH and apyUSD arrived from a contract that Blockscout labels "Agent", the apyUSD was swapped to ETH, and 1,455.4 ETH was moved to one address that OAK then followed into the Tornado Cash router. EdgeX's news desk reports a Hydration follow-up of 2026-12-03 (7:27 p.m. ET) saying "a runtime upgrade had fixed the root cause of the incident: Frontier, the Substrate EVM compatibility layer", followed by a staged reopening of EVM services. OAK has not read that Hydration post directly. No Hydration post-mortem was found as of 2026-12-11.

## Timeline (UTC)

Stages: **Flaw** (the receiver trusts a message it should reject), **Take** (price message, borrows), **Money** (exit to Ethereum, swap, mixer), **Response**. Times on Ethereum come from OAK's trace; times on Hydration and Base are undisclosed because no source or explorer reading for those chains was available.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-03 (undisclosed since when) | Hydration's oracle receiver accepts a Wormhole price message that did not originate from the usual price emitter. A Hydration team member, as relayed by RektRadar, attributes the underlying bug to the Substrate EVM compatibility layer (Frontier) and renounced ownership keys; this is a relayed claim and the mechanics are not published. | **T10.002** |
| 2026-12-03 01:42:11 | The attack address `0x0da7a527940cddfd8c4e6abfe671f07d41769f21` receives 0.46584632 ETH from the contract [`0xd78d199f8c402e7b5cc2abe278df0412400a3bae`](https://etherscan.io/address/0xd78d199f8c402e7b5cc2abe278df0412400a3bae) (labelled "SwiftDest" by Blockscout) in tx [`0xe82e68f4231d892384808c2cce6f35e64c1f3fe0342cdfc4cda2ee26b30a305b`](https://etherscan.io/tx/0xe82e68f4231d892384808c2cce6f35e64c1f3fe0342cdfc4cda2ee26b30a305b). Where that value came from is undisclosed. | — |
| Undisclosed (before 03:50:59) | The attacker publishes the Wormhole price message from their own address on Base, per CertiK as relayed by RektRadar. The message sets SPY to \$2B. Message tx and exact time are not published. | **T10.002** |
| Undisclosed (before 03:50:59) | With 0.01 SPY as collateral the attacker makes 19 borrows across 17 assets in roughly 90 seconds (RektRadar, relaying CertiK). Hydration-side transaction hashes are not published. | **T10.002** |
| 2026-12-03 03:50:59 to 05:16:47 | Proceeds arrive on Ethereum from the contract [`0xd803472c47a87d7b63e888de53f03b4191b846a8`](https://etherscan.io/address/0xd803472c47a87d7b63e888de53f03b4191b846a8) (labelled "Agent" by Blockscout): 361 ETH in 8 transactions (first [`0xb58e6dd9029f09cb9a393ca6baf29a583e561eab5d41e156a4a2be9d25018a76`](https://etherscan.io/tx/0xb58e6dd9029f09cb9a393ca6baf29a583e561eab5d41e156a4a2be9d25018a76)) and 1,349,723 apyUSD in 7 transactions (first [`0xa0b031d9fbc9d18fbca5b871c599897bd0d10836d0081d0d0ab3a20b051c32dc`](https://etherscan.io/tx/0xa0b031d9fbc9d18fbca5b871c599897bd0d10836d0081d0d0ab3a20b051c32dc) at 04:28:11). RektRadar says some funds moved via Snowbridge; OAK has not tied this contract to Snowbridge. | — |
| 2026-12-03 04:30:23 to 12:21:35 | The apyUSD is sold into the Uniswap V2DutchOrderReactor [`0x00000011f84b9aa48e5f8aa8b9897600006289be`](https://etherscan.io/address/0x00000011f84b9aa48e5f8aa8b9897600006289be) for 1,094.06 ETH in 10 swaps (first [`0x2da62417bf8562d2f32ca2f250a9204161b3c6d14f28eff5f9fb869fe81b8460`](https://etherscan.io/tx/0x2da62417bf8562d2f32ca2f250a9204161b3c6d14f28eff5f9fb869fe81b8460)). | — |
| 2026-12-03 04:45:35 to 12:27:23 | The attacker sends 1,455.4 ETH to [`0xde7DE3D4DF5537054a81A4933d7f6B4624A8Fb99`](https://etherscan.io/address/0xde7DE3D4DF5537054a81A4933d7f6B4624A8Fb99) in 7 transfers (first [`0xe7e840e97660b1adbfb2eb63475b0f81249b8a8c8246f79919186cd11ff22ab7`](https://etherscan.io/tx/0xe7e840e97660b1adbfb2eb63475b0f81249b8a8c8246f79919186cd11ff22ab7)). The first six sum to exactly 1,421 ETH, the figure in Hydration's post. | — |
| 2026-12-03 07:40:47 | DefimonAlerts posts an on-chain message in tx [`0x224e7301ab60af7b957627cb22c21c61628fccb3c9127f64ce84c4a0e0d00ff1`](https://etherscan.io/tx/0x224e7301ab60af7b957627cb22c21c61628fccb3c9127f64ce84c4a0e0d00ff1) to the holding address, offering a 160 ETH bounty and asking that the remaining proceeds (about 1,286.8 ETH) be returned to the Safe [`0xD557AeAf1e0cB3D226BfF3B7a10C2cdA9dA081E7`](https://etherscan.io/address/0xD557AeAf1e0cB3D226BfF3B7a10C2cdA9dA081E7) by 2026-12-05 12:00 UTC. | response |
| 2026-12-03 08:01:18 | Hydration posts: security procedures triggered, relevant operations paused, "the affected path shut down", remaining affected funds frozen on-chain; a bounty offer has been sent to the attacker on-chain. | response |
| 2026-12-03 10:08:15 | CertiK posts the mechanism and the attacker address. | response |
| 2026-12-03 12:36:23 to 12:59:35 | The holding address sends 1,455.1 ETH to the Tornado Cash router [`0xd90e2f925da726b50c4ed8d0fb90ad053324f31b`](https://etherscan.io/address/0xd90e2f925da726b50c4ed8d0fb90ad053324f31b) in 25 transactions (14 of 100 ETH, 5 of 10, 5 of 1, 1 of 0.1; first [`0x7f98857fee5276554f4b6386127d9c87c31c714ec6a78b4683bd23776d850fc5`](https://etherscan.io/tx/0x7f98857fee5276554f4b6386127d9c87c31c714ec6a78b4683bd23776d850fc5)). This is after the bounty message and about 2 days before its deadline. The holding address held 0.05044607 ETH when OAK read it on 2026-12-09. | **T7.001** |
| 2026-12-05 12:00 | Bounty deadline passes. No return is reported in the sources OAK found. | response |

Key addresses:

- Attack address (CertiK) — [`0x0da7a527940cddfd8c4e6abfe671f07d41769f21`](https://etherscan.io/address/0x0da7a527940cddfd8c4e6abfe671f07d41769f21)
- Source of proceeds on Ethereum (Blockscout label "Agent") — [`0xd803472c47a87d7b63e888de53f03b4191b846a8`](https://etherscan.io/address/0xd803472c47a87d7b63e888de53f03b4191b846a8)
- Holding address (named in Defimon's message) — [`0xde7DE3D4DF5537054a81A4933d7f6B4624A8Fb99`](https://etherscan.io/address/0xde7DE3D4DF5537054a81A4933d7f6B4624A8Fb99)
- Return address named by Defimon (a Safe) — [`0xD557AeAf1e0cB3D226BfF3B7a10C2cdA9dA081E7`](https://etherscan.io/address/0xD557AeAf1e0cB3D226BfF3B7a10C2cdA9dA081E7)
- Sender of the on-chain message — [`0x448f9d9e2ad278658f39b8c4d47e1ba9ed0fa999`](https://etherscan.io/address/0x448f9d9e2ad278658f39b8c4d47e1ba9ed0fa999)
- Tornado Cash router — [`0xd90e2f925da726b50c4ed8d0fb90ad053324f31b`](https://etherscan.io/address/0xd90e2f925da726b50c4ed8d0fb90ad053324f31b)
- Hydration oracle receiver, Wormhole message tx on Base, and Hydration-side transactions — undisclosed (no address or hash published in the sources OAK read).

Lookalike warning: the attack address was flooded with zero-value and fake-token transfers from addresses ending in `fb99` that mimic the holding address (for example `0xde780e840215f26584d5a42c86f35a6e95a8fb99`). Copy the holding address from this page or Defimon's message, not from a wallet's history.

## Fund flow

OAK read Ethereum only. The Hydration-side borrows and the Base message are not traced. Fake-token events from poisoning addresses are excluded.

```oak-flow
as_of: 2026-12-09T12:00Z
nodes:
  - {id: src, chain: ethereum, address: 0xd803472c47a87d7b63e888de53f03b4191b846a8, role: bridge, label: "Agent contract (source of proceeds on Ethereum)"}
  - {id: atk, chain: ethereum, address: 0x0da7a527940cddfd8c4e6abfe671f07d41769f21, role: attacker-eoa, label: "Attack address"}
  - {id: dex, chain: ethereum, address: 0x00000011f84b9aa48e5f8aa8b9897600006289be, role: dex, label: "Uniswap V2DutchOrderReactor"}
  - {id: hold, chain: ethereum, address: 0xde7de3d4df5537054a81a4933d7f6b4624a8fb99, role: attacker-holding, label: "Holding address"}
  - {id: tc, chain: ethereum, address: 0xd90e2f925da726b50c4ed8d0fb90ad053324f31b, role: mixer, label: "Tornado Cash router"}
edges:
  - {from: src, to: atk, asset: ETH, amount: 361, tx: 0xb58e6dd9029f09cb9a393ca6baf29a583e561eab5d41e156a4a2be9d25018a76, time: 2026-12-03T03:50:59Z, tx_count: 8, time_last: 2026-12-03T05:16:47Z, verified: oak}
  - {from: src, to: atk, asset: apyUSD, amount: 1349723, tx: 0xa0b031d9fbc9d18fbca5b871c599897bd0d10836d0081d0d0ab3a20b051c32dc, time: 2026-12-03T04:28:11Z, tx_count: 7, time_last: 2026-12-03T05:03:59Z, verified: oak}
  - {from: atk, to: dex, asset: apyUSD, amount: 1349723, tx: 0x2da62417bf8562d2f32ca2f250a9204161b3c6d14f28eff5f9fb869fe81b8460, time: 2026-12-03T04:30:23Z, tx_count: 10, time_last: 2026-12-03T12:21:35Z, verified: oak}
  - {from: dex, to: atk, asset: ETH, amount: 1094.06, tx: 0x2da62417bf8562d2f32ca2f250a9204161b3c6d14f28eff5f9fb869fe81b8460, time: 2026-12-03T04:30:23Z, tx_count: 10, time_last: 2026-12-03T12:21:35Z, verified: oak}
  - {from: atk, to: hold, asset: ETH, amount: 1455.4, tx: 0xe7e840e97660b1adbfb2eb63475b0f81249b8a8c8246f79919186cd11ff22ab7, time: 2026-12-03T04:45:35Z, tx_count: 7, time_last: 2026-12-03T12:27:23Z, verified: oak}
  - {from: hold, to: tc, asset: ETH, amount: 1455.1, tx: 0x7f98857fee5276554f4b6386127d9c87c31c714ec6a78b4683bd23776d850fc5, time: 2026-12-03T12:36:23Z, tx_count: 25, time_last: 2026-12-03T12:59:35Z, technique: T7.001, verified: oak}
```

The 361 ETH from the Agent contract plus the 1,094.06 ETH from the apyUSD sales is 1,455.06 ETH, which is close to the 1,455.4 ETH sent on, differing by 0.34 ETH; OAK did not trace the difference. The Tornado total of 1,455.1 ETH is the sum of the 25 transfers.

## Root-cause evidence

- **Technique:** OAK-T10.002
- **Source:** <https://x.com/hydration_net/status/2128399160571306162>; <https://x.com/CertiKAlert/status/2128431111533645961>; <https://www.rektradar.xyz/web3-daily-exploits-03-dec-2026-apechain-987m-hydration-223m/>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** Hydration, the operator, confirms the loss, the pause and the freeze, but its post does not describe the mechanism. The mechanism comes from CertiK's alert: "An unauthorized Wormhole price message set SPY to \$2B, enabling undercollateralized borrows." RektRadar relays more detail from CertiK (message published from the attacker's Base address, accepted despite not coming from the usual emitter, 0.01 SPY of collateral, 19 borrows across 17 assets in about 90 seconds) and a Hydration team member's remark about the Frontier EVM layer and renounced ownership keys. That is one non-operator source plus a relayed team remark, and it is a same-day analysis, so it is not `confirmed`. Not public: the receiver's code and the exact check that was missing, the Base message tx, and any Hydration post-mortem. Why the Frontier layer and renounced keys matter to the receiver's check is not explained in any source OAK read. A later report (EdgeX, 2026-12-04, quoting Hydration) says a runtime upgrade fixed the root cause in Frontier; this matches the team remark but still does not explain the receiver check, and the two accounts (CertiK: a forged price message; Hydration: a Frontier bug) are not reconciled.

## Public references

- `[hydrationx2026]` — Hydration on X, exploit notice (2026-12-03): <https://x.com/hydration_net/status/2128399160571306162>
- `[certikalert2026]` — CertiK Alert on X (2026-12-03): <https://x.com/CertiKAlert/status/2128431111533645961>
- `[defimonmsg2026]` — DefimonAlerts on X, on-chain message to the holding address (2026-12-03): <https://x.com/DefimonAlerts/status/2128394034523636074>
- `[edgex2026]` — EdgeX news, "Hydration restores EVM services" (2026-12-04; quotes Hydration's follow-up, not read directly by OAK): <https://pro.edgex.exchange/en-US/news/article/hydration-restores-evm-services-frontier-exploit>
- `[rektradar2026]` — RektRadar, "Web3 daily exploits 03 Dec 2026" (read via a summarising fetch; relayed, not quoted): <https://www.rektradar.xyz/web3-daily-exploits-03-dec-2026-apechain-987m-hydration-223m/>
- OAK's own Ethereum reads on 2026-12-09 (`tools/explorer.py`): addresses and transactions linked in the table above.
