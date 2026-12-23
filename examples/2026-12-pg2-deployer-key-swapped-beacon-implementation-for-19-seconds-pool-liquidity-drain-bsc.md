# PG2 — the deployer key briefly swapped the implementation behind a contract that held the PG2/USDT pool's liquidity, and the swapped code removed it — PG2/USDT pool / BNB Chain — 2026-12-19

**Loss:** **~\$345,289** (345,289 USDT from the PG2/USDT liquidity pool, per the PG2 team's on-chain message: "(345,289 USDT)"). OAK's trace of the drain transaction shows the pair paying out 345,289.3535215232 USDT and 2,801,876.366615094 PG2. The team says the funds ended as 344,652 DAI on Ethereum; OAK read 344,652.438139 DAI at that address on 2026-12-23. No return found as of that read.

**OAK Techniques observed:** **OAK-T11.014** (Operator Privileged-Key Compromise — *primary, per the PG2 team: "the PG2 deployer key was used without authorization"*. The key that could change the contract's code was used by someone the team did not authorise. How the key was obtained is undisclosed. See [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md)). **OAK-T6.005** (Proxy-Upgrade Malicious Switching — traced by OAK: the implementation behind the contract that held the pool's LP tokens was switched, the contract was made to burn the LP tokens, and the implementation was switched back 19 seconds later. See [`techniques/T6.005-proxy-upgrade-malicious-switching.md`](../techniques/T6.005-proxy-upgrade-malicious-switching.md)). **OAK-T7.007** (DEX Aggregator Routing Laundering — USDT swapped to USDC through CoW Swap, traced by OAK, 2026-12-19 16:36:08). **OAK-T7.003** (Cross-Chain Bridge Laundering — the team says the funds then went through NEAR Intents / Omni Bridge to Ethereum; OAK did not trace the bridge hops).

**Attribution:** **unattributed** (the PG2 team's message is addressed to the holder of [`0x83bccde03a9c7b4123a854916de951d6d111ffac`](https://bscscan.com/address/0x83bccde03a9c7b4123a854916de951d6d111ffac), the address that received the funds; no identity is given).

**Key teaching point:** **Put the upgrade right of any contract that holds user or pool liquidity behind a timelocked multisig, not one key.** Here a single owner key changed the implementation, had the new code remove the pool's liquidity, and restored the old implementation within seconds. A delay between "upgrade queued" and "upgrade live" would have given the team time to cancel, and a rollback after the fact does not bring the funds back.

## Summary

On 2026-12-19 at 16:31 UTC, according to the PG2 team's on-chain message, the PG2 deployer key was used without authorization to drain the PG2/USDT pool on BNB Chain. OAK's trace shows how, in four transactions from one address in 27 seconds. That address deployed a new implementation contract and pointed an upgrade contract at it. The proxy that holds the pool's LP tokens uses that implementation, so the new code ran with those LP tokens. It burned them to take the pool's USDT and PG2, and then the implementation was set back. The receiving address was funded with gas by the same signer two minutes later. It sold the PG2, swapped the USDT to USDC on CoW Swap and sent it on. At 18:40:47 UTC the team posted an on-chain message to the receiving address on Ethereum offering a bounty. Defimon relayed it on X at 18:40:55 UTC. The PG2 team's own words on the way the key was obtained are not public.

## Timeline (UTC)

**Flaw** (one key could change code), **Preparation** (implementation deployed), **Execution** (upgrade, burn, rollback), **Money** (sale, swap, bridge), **Response** (on-chain message). Times are block times from OAK's lookup; the on-chain-message times are from OAK's lookup and the X post.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-19 (undisclosed) | The proxy [`0x9618b64223a2ca7f4edae115ce95198984048cfa`](https://bscscan.com/address/0x9618b64223a2ca7f4edae115ce95198984048cfa) gets its implementation from the upgrade contract [`0xd4c5f022b8b9efc381de66e0be0c6ea0ec5b6e4c`](https://bscscan.com/address/0xd4c5f022b8b9efc381de66e0be0c6ea0ec5b6e4c) (the address is fixed in the proxy's bytecode; OAK's reading). The upgrade contract's `upgradeTo` is owner-only and the owner was one externally owned key. The proxy was the holder of the pool's LP tokens (989,999.99999 LP burned in the drain). | **T11.014** |
| Before 2026-12-19 16:31 (undisclosed) | How the key was obtained is undisclosed. The team says: "Access to this key was limited to very few people and devices, and all relevant records have been preserved." | **T11.014** |
| 2026-12-19 16:31:31 | The key's address [`0x8f084303fe8d8a09467687c099556e445a66a56c`](https://bscscan.com/address/0x8f084303fe8d8a09467687c099556e445a66a56c) creates a new contract [`0x95a8019f05b423f40a9b522732ca2705e9d43dce`](https://bscscan.com/address/0x95a8019f05b423f40a9b522732ca2705e9d43dce) in tx [`0xb03ab03f88427ff1f5fc16a59c6e0157bc6b7c230a96b83985f929f5d0a3dd95`](https://bscscan.com/tx/0xb03ab03f88427ff1f5fc16a59c6e0157bc6b7c230a96b83985f929f5d0a3dd95). Its source was not reviewed. | **T6.005** |
| 2026-12-19 16:31:39 | `upgradeTo(0x95a8019f05b423f40a9b522732ca2705e9d43dce)` (selector `0x3659cfe6`) on the upgrade contract, tx [`0x416650333f002c573f91b82e87b6f63a22d01cc377cc573381e92152c7e7ff30`](https://bscscan.com/tx/0x416650333f002c573f91b82e87b6f63a22d01cc377cc573381e92152c7e7ff30). | **T6.005** |
| 2026-12-19 16:31:50 | The same address calls the proxy with selector `0xd3bb63f9` and the arguments pair `0x96ce7e457cc2aebc340cea504cb1e6d7d1d907eb` and receiver `0x83bccde03a9c7b4123a854916de951d6d111ffac`, tx [`0x944822bb14aa2870c0cf5a6df6ec54e275044df725b6e989c51c8ce9f3d12f30`](https://bscscan.com/tx/0x944822bb14aa2870c0cf5a6df6ec54e275044df725b6e989c51c8ce9f3d12f30). The proxy sends the pair 989,999.99999 LP tokens, which are burned, and the pair pays 345,289.3535215232 USDT and 2,801,876.366615094 PG2 to the receiver. | **T6.005** |
| 2026-12-19 16:31:58 | `upgradeTo(0xca108c35a1bab93e049e3ae5a0f1a09f524fef92)` on the upgrade contract, tx [`0x93842bfbc4eda8948bdfd16e52b970d12dbe2de25946a7b445f5a39b6e9d0f4d`](https://bscscan.com/tx/0x93842bfbc4eda8948bdfd16e52b970d12dbe2de25946a7b445f5a39b6e9d0f4d), 19 seconds after the first upgrade. The upgrade contract returns this address as its implementation on 2026-12-23. That it is the implementation from before the first upgrade is inferred, not read from earlier state. | **T6.005** |
| 2026-12-19 16:33:47 | The key's address sends the receiver 0.9604599430900147 BNB, tx [`0xf16df6b337fcd0ba7eb24efe576ed7bc9d34426cf6372bf6a5e2b75c5729d8f9`](https://bscscan.com/tx/0xf16df6b337fcd0ba7eb24efe576ed7bc9d34426cf6372bf6a5e2b75c5729d8f9). The same signer funds the receiver, which is the basis for saying the receiver is operated by whoever held the key. | — |
| 2026-12-19 16:34:32 to 16:36:08 | The receiver approves and sells the PG2 (tx [`0xd349be976785b735475cedb9a92f4588c687e0123ecaa2539edf6fab62135e9d`](https://bscscan.com/tx/0xd349be976785b735475cedb9a92f4588c687e0123ecaa2539edf6fab62135e9d), 16:34:35), then approves USDT and sends 345,303.22230552 USDT to the CoW Swap settlement contract [`0x9008d19f58aabd9ed0d60971565aa8510560ab41`](https://bscscan.com/address/0x9008d19f58aabd9ed0d60971565aa8510560ab41). In tx [`0x4655c2c3d0bea29ae3805fec0ad9aefe3d7fa0f66ad8f315cb41e38b83f39613`](https://bscscan.com/tx/0x4655c2c3d0bea29ae3805fec0ad9aefe3d7fa0f66ad8f315cb41e38b83f39613) (16:36:08) it is swapped, and 345,067.09429333 USDC goes from the settlement contract to [`0xd28b0389ed00b170309ef91a93eb17bbf44dc165`](https://bscscan.com/address/0xd28b0389ed00b170309ef91a93eb17bbf44dc165). | **T7.007** |
| After 2026-12-19 16:36 | Per the team: "CoW Swap -> NEAR Intents / Omni Bridge -> Ethereum -> Sky LitePSM", ending in the same address on Ethereum as 344,652 DAI. OAK did not trace these hops (keyless Ethereum history was unavailable at write time). On 2026-12-23 that Ethereum address held 344,652.438139 DAI (OAK `balanceOf`). | **T7.003** |
| 2026-12-19 18:40:47 | The team posts an on-chain message in Ethereum tx [`0x6691b9da1e9ff524b17c1318e519c42f8596d4b8cf0b56819b2add12dc049122`](https://etherscan.io/tx/0x6691b9da1e9ff524b17c1318e519c42f8596d4b8cf0b56819b2add12dc049122) from [`0xcb3ee74935ac67a25dce7ba58f771758560e26a7`](https://etherscan.io/address/0xcb3ee74935ac67a25dce7ba58f771758560e26a7) to the receiver: return at least 275,722 DAI (80%) within 24 hours or 292,955 DAI (85%) within 48 hours, and "will not take any legal action"; otherwise law enforcement and exchange flagging. Defimon relays it on X at 18:40:55. | response |
| After 2026-12-19 18:40 | No PG2 statement beyond the on-chain message found; no reply or return from the receiver found. How the team rotated or secured the key is undisclosed. The upgrade contract's `owner()` now returns [`0x1d25a1ae5dd58747e72bf82612bd23b1629b87b8`](https://bscscan.com/address/0x1d25a1ae5dd58747e72bf82612bd23b1629b87b8), not the address that signed the upgrades (OAK read, 2026-12-23); when and by whom it was changed is undisclosed. | — |

Key addresses:

- Signer of the upgrades (the "deployer key" per the team's wording; the team's message does not give the address) — [`0x8f084303fe8d8a09467687c099556e445a66a56c`](https://bscscan.com/address/0x8f084303fe8d8a09467687c099556e445a66a56c) (traced by OAK)
- Upgrade contract (owner-only `upgradeTo`) — [`0xd4c5f022b8b9efc381de66e0be0c6ea0ec5b6e4c`](https://bscscan.com/address/0xd4c5f022b8b9efc381de66e0be0c6ea0ec5b6e4c)
- Proxy holding the pool's LP tokens — [`0x9618b64223a2ca7f4edae115ce95198984048cfa`](https://bscscan.com/address/0x9618b64223a2ca7f4edae115ce95198984048cfa)
- Implementation used for 19 seconds — [`0x95a8019f05b423f40a9b522732ca2705e9d43dce`](https://bscscan.com/address/0x95a8019f05b423f40a9b522732ca2705e9d43dce)
- Implementation restored — [`0xca108c35a1bab93e049e3ae5a0f1a09f524fef92`](https://bscscan.com/address/0xca108c35a1bab93e049e3ae5a0f1a09f524fef92)
- PG2/USDT pair (victim pool) — [`0x96ce7e457cc2aebc340cea504cb1e6d7d1d907eb`](https://bscscan.com/address/0x96ce7e457cc2aebc340cea504cb1e6d7d1d907eb)
- PG2 token — [`0x580e34ca31ca910fdff1a93b3ec20b8ebaa52abb`](https://bscscan.com/address/0x580e34ca31ca910fdff1a93b3ec20b8ebaa52abb)
- Receiver on BNB Chain and Ethereum — [`0x83bccde03a9c7b4123a854916de951d6d111ffac`](https://bscscan.com/address/0x83bccde03a9c7b4123a854916de951d6d111ffac) / [Ethereum](https://etherscan.io/address/0x83bccde03a9c7b4123a854916de951d6d111ffac)
- First USDC recipient after the swap — [`0xd28b0389ed00b170309ef91a93eb17bbf44dc165`](https://bscscan.com/address/0xd28b0389ed00b170309ef91a93eb17bbf44dc165) (not labelled in the sources)
- Team address named for returns — [`0xcb3ee74935ac67a25dce7ba58f771758560e26a7`](https://etherscan.io/address/0xcb3ee74935ac67a25dce7ba58f771758560e26a7)

## Fund flow

```oak-flow
as_of: 2026-12-23T12:00Z
nodes:
  - {id: key, chain: bsc, address: 0x8f084303fe8d8a09467687c099556e445a66a56c, role: intermediary, label: "Signer of the upgrades (deployer key per the team)"}
  - {id: proxy, chain: bsc, address: 0x9618b64223a2ca7f4edae115ce95198984048cfa, role: vulnerable-contract, label: "Proxy holding the pool LP tokens"}
  - {id: pair, chain: bsc, address: 0x96ce7e457cc2aebc340cea504cb1e6d7d1d907eb, role: victim, label: "PG2/USDT pair"}
  - {id: rcv, chain: bsc, address: 0x83bccde03a9c7b4123a854916de951d6d111ffac, role: attacker-receiver, label: "Receiver (BNB Chain)"}
  - {id: cow, chain: bsc, address: 0x9008d19f58aabd9ed0d60971565aa8510560ab41, role: dex, label: "CoW Swap settlement"}
  - {id: usdc, chain: bsc, address: 0xd28b0389ed00b170309ef91a93eb17bbf44dc165, role: unknown, label: "First USDC recipient (unlabelled)"}
  - {id: bridge, chain: ethereum, role: bridge, label: "NEAR Intents / Omni Bridge and Sky LitePSM (per the team, not traced)"}
  - {id: eth, chain: ethereum, address: 0x83bccde03a9c7b4123a854916de951d6d111ffac, role: attacker-holding, label: "Receiver (Ethereum), DAI"}
edges:
  - {from: key, to: rcv, asset: BNB, amount: 0.9604599430900147, tx: 0xf16df6b337fcd0ba7eb24efe576ed7bc9d34426cf6372bf6a5e2b75c5729d8f9, time: 2026-12-19T16:33:47Z, verified: oak}
  - {from: pair, to: rcv, asset: USDT, amount: 345289.3535215232, tx: 0x944822bb14aa2870c0cf5a6df6ec54e275044df725b6e989c51c8ce9f3d12f30, time: 2026-12-19T16:31:50Z, technique: T6.005, verified: oak}
  - {from: rcv, to: cow, asset: USDT, amount: 345303.22230552, tx: 0x4655c2c3d0bea29ae3805fec0ad9aefe3d7fa0f66ad8f315cb41e38b83f39613, time: 2026-12-19T16:36:08Z, technique: T7.007, verified: oak}
  - {from: cow, to: usdc, asset: USDC, amount: 345067.09429333, tx: 0x4655c2c3d0bea29ae3805fec0ad9aefe3d7fa0f66ad8f315cb41e38b83f39613, time: 2026-12-19T16:36:08Z, technique: T7.007, verified: oak}
  - {from: bridge, to: eth, asset: DAI, amount: 344652, source: pg2msg2026, time: 2026-12-19T18:40:47Z, technique: T7.003, verified: source}
```

What the trace adds beyond the team's message:

- **The mechanism.** The message says the key was "used without authorization to drain" the pool. The chain shows the steps: a new implementation, an `upgradeTo`, a call that burns the proxy's LP tokens for the pair's USDT and PG2, and an `upgradeTo` back.
- **The numbers reconcile.** The USDT out of the pair (345,289.3535215232) matches the team's 345,289 USDT. The receiver's 345,303.22230552 USDT sent to CoW is 13.86880 USDT more than the pair paid, which OAK attributes to proceeds of the PG2 sale (not itemised by OAK). The 344,652.438139 DAI read on Ethereum matches the team's 344,652 DAI, so nothing had left that address on 2026-12-23. The PG2 leg (2,801,876.366615094 PG2 from the pair) is not drawn as an edge because the PG2 token was sold into the market within three minutes.
- **Not traced:** the NEAR Intents / Omni Bridge and Sky LitePSM hops between the USDC recipient and the Ethereum address. The edge for the DAI uses the team's own figure and is marked `source`.

## Root-cause evidence

- **Technique:** OAK-T11.014
- **Source:** <https://etherscan.io/tx/0x6691b9da1e9ff524b17c1318e519c42f8596d4b8cf0b56819b2add12dc049122>; <https://x.com/DefimonAlerts/status/2134358330730561947>; OAK's trace of the BNB Chain transactions above
- **Source type:** operator
- **Confidence:** corroborated
- **Evidence:** The PG2 team's own on-chain message says the deployer key was used without authorization to drain the pool at 16:31 UTC and gives the loss; OAK read the message from the transaction input and Defimon relays the same text. OAK's trace of the BNB Chain transactions independently shows the upgrade, the drain and the rollback by one signer within 27 seconds, which is the mechanism. Not established: how the key was obtained, whether the team's deployer key is the signer address above (inferred from it deploying the implementation and passing the owner-only check), the contents of the implementation contract, and the Ethereum hops. No team post describing the change as a temporary implementation upgrade was found; the 19-second rollback figure is OAK's own from block times.

## Public references

- `[pg2msg2026]` — PG2 Team, on-chain message to the receiver, Ethereum (2026-12-19): <https://etherscan.io/tx/0x6691b9da1e9ff524b17c1318e519c42f8596d4b8cf0b56819b2add12dc049122>
- `[defimon2026]` — Defimon Alerts, relay of the PG2 on-chain message (2026-12-19): <https://x.com/DefimonAlerts/status/2134358330730561947>
