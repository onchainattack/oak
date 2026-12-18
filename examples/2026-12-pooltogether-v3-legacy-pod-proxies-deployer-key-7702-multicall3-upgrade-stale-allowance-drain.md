# PoolTogether V3 legacy Pods — a leaked 2020 deployer key was used, through an EIP-7702 delegation to Multicall3, to upgrade two Pod proxies, and the years-old USDC allowances users had given those proxies were then drained — PoolTogether V3 Pods / Ethereum — 2026-12-15

**Loss:** **~\$142.18K** by Defimon's figure, **~\$157K** (USDC and DAI from wallets) plus ~\$8K from the Pod contracts, ~\$165K in total, by SlowMist and Revoke.cash, across **478 wallets** (SlowMist, Revoke.cash). OAK traced two legs on-chain (`verified: oak`): **142,387.9214 USDC** taken from **55 wallets** in one transaction, and **6,873.450600959765794418 DAI plus 1,325.695181 USDC** redeemed out of the two Pods' own deposits in the upgrade transaction. The rest of the 478-wallet total (the DAI side) is not located in a transaction OAK read. Recovery: none found in the sources; part of the proceeds went into Tornado Cash. Operator statement: undisclosed (none found).

**OAK Techniques observed:** **OAK-T11.014** (Operator Privileged-Key Compromise — *primary, reported*. The key of the 2020 deployer EOA, which was also the admin of the Pod proxies and of their `ProxyAdmin`, signed an EIP-7702 authorization; SlowMist files the incident as private key leakage. How the key leaked is undisclosed. The control that would have stopped it is that no single externally owned key could upgrade value-holding proxies, see [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md)). **OAK-T6.005** (Proxy-Upgrade Malicious Switching — *secondary*: both Pod proxies were upgraded to Multicall3 in one transaction, and because the proxy addresses did not change, every allowance granted to them stayed valid. See [`techniques/T6.005-proxy-upgrade-malicious-switching.md`](../techniques/T6.005-proxy-upgrade-malicious-switching.md)). **OAK-T13.004** (EIP-7702 Delegation Abuse — *secondary, closest fit*: the delegation was set by the key holder's own signature, not phished from a victim, and used as a batching tool; the Technique is written for victim-side delegation, so this is a partial fit). **OAK-T7.001** (Mixer-Routed Hop — Tornado Cash deposits). The allowance step does not fit [`T4.004`](../techniques/T4.004-allowance-approve-drainer.md): no victim was induced to approve anything in this incident; the approvals were made years earlier to a legitimate contract whose code was then replaced.

**Attribution:** **unattributed** (attacker EOA [`0x1e7Bd709fb53ef70F6B6f9C04b1bd2e77d0dE29A`](https://etherscan.io/address/0x1e7Bd709fb53ef70F6B6f9C04b1bd2e77d0dE29A); no source names an actor).

**Key teaching point:** **A proxy that holds or can spend user funds must not be upgradable by one old EOA key; put the upgrade behind a multisig with a timelock and retire (or renounce) the admin of legacy deployments.** The proxies were years old, the users' approvals never expire, and an upgrade to arbitrary code turns every one of those approvals into spending power for whoever holds the key.

## Summary

On 2026-12-15 an attacker used the signing key of the PoolTogether V3 deployer address to upgrade two legacy Pod proxies (a USDC Pod and a DAI Pod, both deployed in 2020 per Defimon) so that they delegated to the public Multicall3 contract. The upgrade ran through an EIP-7702 delegation of the deployer address to Multicall3, so the `ProxyAdmin` call came from the owner address. Because the proxy addresses were unchanged, wallets that had approved them for USDC or DAI in the past still had live allowances. Two hours later the attacker used a fresh contract that called `transferFrom` on those allowances for 55 wallets in one transaction, swapped the USDC to WETH and ETH, and deposited ETH into Tornado Cash. Defimon reported the incident on X; SlowMist and Revoke.cash list it as private key leakage with 478 affected wallets. OAK found no statement from PoolTogether or the former G9 team. The sources disagree on how the upgrade worked (a plain upgrade by the admin key versus a 7702 delegation); the chain data show both, in order: a signed 7702 authorization by the admin key, then a `ProxyAdmin` upgrade.

## Timeline (UTC)

**Flaw** (stale admin, old approvals) → **Take** (key used, proxies upgraded) → **Drain** (allowances pulled) → **Money** (swap, Tornado Cash) → **Response** (revoke advice). Times are block timestamps read by OAK from Blockscout.

| When | What happened | OAK |
|---|---|---|
| 2020 (Defimon); before the incident | The deployer EOA [`0x567fb0238d73fcF4DB40C3BD83433b9a39284CaE`](https://etherscan.io/address/0x567fb0238d73fcF4DB40C3BD83433b9a39284CaE) created the `ProxyAdmin` [`0xE8309a662C45CEaF5e9f52610B87A03d3A3C4C24`](https://etherscan.io/address/0xE8309a662C45CEaF5e9f52610B87A03d3A3C4C24) and the two Pod `AdminUpgradeabilityProxy` contracts (creator addresses traced by OAK). Users approved the Pods for USDC and DAI over the following years; those allowances were never revoked. | **T11.014** |
| Before 2026-12-15 (undisclosed) | The deployer key leaked. How is undisclosed; SlowMist's category is private key leakage. | **T11.014** |
| 2026-12-15 12:55:59, tx [`0x01c089b5a5f4927e39f47ed2da586a2a9538d2d7435e6cf62b84b902cbcebf35`](https://etherscan.io/tx/0x01c089b5a5f4927e39f47ed2da586a2a9538d2d7435e6cf62b84b902cbcebf35) | A type-4 (EIP-7702) transaction from [`0x9255E001e2E8A48bcF4D64ba96f2D5ae875d7C1B`](https://etherscan.io/address/0x9255E001e2E8A48bcF4D64ba96f2D5ae875d7C1B) to its contract [`0xDc1E219cD86019f609Cd1dAB4BA361FE9dD1e4D0`](https://etherscan.io/address/0xDc1E219cD86019f609Cd1dAB4BA361FE9dD1e4D0) carried an authorization signed by the deployer EOA pointing to Multicall3 [`0xcA11bde05977b3631167028862bE2a173976CA11`](https://etherscan.io/address/0xcA11bde05977b3631167028862bE2a173976CA11). The contract then called the deployer address (now running Multicall3 code), which called the `ProxyAdmin`; both Pod proxies emitted `Upgraded` and then delegate-called Multicall3. | **T11.014**, **T6.005**, **T13.004** |
| 2026-12-15 12:55:59, same tx | With the Pods now running Multicall3 code, the contract redeemed the Pods' own deposits: 6,873.450600959765794418 DAI from the DAI Pod [`0x9F4C5D8d9BE360DF36E67F52aE55C1B137B4d0C4`](https://etherscan.io/address/0x9F4C5D8d9BE360DF36E67F52aE55C1B137B4d0C4) and 1,325.695181 USDC from the USDC Pod [`0x6F5587E191C8b222F634C78111F97c4851663ba4`](https://etherscan.io/address/0x6F5587E191C8b222F634C78111F97c4851663ba4), swapped them on Uniswap V2 pairs to 4.875361754183918156 and 0.942693919872995941 WETH, and unwrapped 5.818055674056914097 as ETH. Where that ETH went: undisclosed. | **T6.005** |
| 2026-12-15 14:47:11, tx [`0x93373cfa8ae9908176cb2509ccd481abd9601a6eb50a478ef332c3eda5778688`](https://etherscan.io/tx/0x93373cfa8ae9908176cb2509ccd481abd9601a6eb50a478ef332c3eda5778688) | The attacker EOA created contract [`0x948CFf530dA08Aa73355507958634a15f503C164`](https://etherscan.io/address/0x948CFf530dA08Aa73355507958634a15f503C164), which created [`0x5f6F333e9b2e217634c73Ff1182C1Ab25C6511dc`](https://etherscan.io/address/0x5f6F333e9b2e217634c73Ff1182C1Ab25C6511dc). That contract pulled USDC with `transferFrom` from 55 wallets that had allowances on the USDC Pod, 142,387.9214 USDC in total (62 token transfers in the tx). | **T6.005** |
| 2026-12-15 14:47:11, same tx | The 142,387.9214 USDC was split across three Uniswap pools (75,000 to [`0x88e6A0c2dDD26FEEb64F039a2c41296FcB3f5640`](https://etherscan.io/address/0x88e6A0c2dDD26FEEb64F039a2c41296FcB3f5640), 65,387.9214 to [`0x8ad599c3A0ff1De082011EFDDc58f1908eb6e6D8`](https://etherscan.io/address/0x8ad599c3A0ff1De082011EFDDc58f1908eb6e6D8), 2,000 to [`0xE0554a476A092703abdB3Ef35c80e0D76d32939F`](https://etherscan.io/address/0xE0554a476A092703abdB3Ef35c80e0D76d32939F)), returning 102.277181189459505994 ETH to the attacker contract, then to the attacker EOA. | — |
| 2026-12-15 14:51:47 | Two transactions from [`0x000000000000e4735758ae082Fcdcf4f84317e7c`](https://etherscan.io/address/0x000000000000e4735758ae082Fcdcf4f84317e7c) called `tryAggregate` on the DAI Pod (transactions [`0x0fb0836e6e6589d4c7d590ff879630b96ecbe2d8c2d432b1d387ae348e43fa3d`](https://etherscan.io/tx/0x0fb0836e6e6589d4c7d590ff879630b96ecbe2d8c2d432b1d387ae348e43fa3d) and [`0x7f5525b1d06f88dd486e0a04daf2a8cb980eee8d424802fb0e6b818751222e4c`](https://etherscan.io/tx/0x7f5525b1d06f88dd486e0a04daf2a8cb980eee8d424802fb0e6b818751222e4c)). Multicall3 has no access control, so any caller could use the upgraded proxy. What these calls did: not decoded by OAK. | **T6.005** |
| 2026-12-15 15:39:23 to 15:45:23 | The attacker EOA made ten Tornado Cash Router deposits: 100 ETH, three of 10 ETH and six of 0.1 ETH (130.6 ETH in total; more than the 102.28 ETH of the 14:47 tx, the source of the rest is not established). | T7.001 |
| 2026-12-15 (later, times per Revoke.cash undisclosed) | Revoke.cash reports that hours later an unknown address took exclusive ownership of the admin contracts for all eight legacy contracts and tested whether it could still pull approved tokens. Relayed, not verified by OAK. | — |
| 2026-12-15 onward | Revoke.cash set up an exploit-checker page for the incident and advises revoking approvals to the old PoolTogether contracts. PoolTogether statement: undisclosed. | response |

Key addresses:

- Attacker EOA — [`0x1e7Bd709fb53ef70F6B6f9C04b1bd2e77d0dE29A`](https://etherscan.io/address/0x1e7Bd709fb53ef70F6B6f9C04b1bd2e77d0dE29A)
- Attacker contract (deployed by the EOA, calls the allowances) — [`0x948CFf530dA08Aa73355507958634a15f503C164`](https://etherscan.io/address/0x948CFf530dA08Aa73355507958634a15f503C164)
- Child contract that received the USDC — [`0x5f6F333e9b2e217634c73Ff1182C1Ab25C6511dc`](https://etherscan.io/address/0x5f6F333e9b2e217634c73Ff1182C1Ab25C6511dc)
- Upgrade-transaction sender EOA — [`0x9255E001e2E8A48bcF4D64ba96f2D5ae875d7C1B`](https://etherscan.io/address/0x9255E001e2E8A48bcF4D64ba96f2D5ae875d7C1B)
- Upgrade-transaction contract (created by the sender above) — [`0xDc1E219cD86019f609Cd1dAB4BA361FE9dD1e4D0`](https://etherscan.io/address/0xDc1E219cD86019f609Cd1dAB4BA361FE9dD1e4D0)
- 2020 deployer / admin EOA (the key that leaked) — [`0x567fb0238d73fcF4DB40C3BD83433b9a39284CaE`](https://etherscan.io/address/0x567fb0238d73fcF4DB40C3BD83433b9a39284CaE)
- `ProxyAdmin` — [`0xE8309a662C45CEaF5e9f52610B87A03d3A3C4C24`](https://etherscan.io/address/0xE8309a662C45CEaF5e9f52610B87A03d3A3C4C24)
- USDC Pod proxy (victim) — [`0x6F5587E191C8b222F634C78111F97c4851663ba4`](https://etherscan.io/address/0x6F5587E191C8b222F634C78111F97c4851663ba4)
- DAI Pod proxy — [`0x9F4C5D8d9BE360DF36E67F52aE55C1B137B4d0C4`](https://etherscan.io/address/0x9F4C5D8d9BE360DF36E67F52aE55C1B137B4d0C4)
- Multicall3 (implementation the proxies were pointed at) — [`0xcA11bde05977b3631167028862bE2a173976CA11`](https://etherscan.io/address/0xcA11bde05977b3631167028862bE2a173976CA11)
- Tornado Cash Router — [`0xd90e2f925DA726b50C4Ed8D0Fb90Ad053324F31b`](https://etherscan.io/address/0xd90e2f925DA726b50C4Ed8D0Fb90Ad053324F31b)

## Fund flow

Traced by OAK from Blockscout (`verified: oak`). The 55 source wallets are not listed individually; they are in the token transfers of the 14:47 transaction. The 12:55 leg's ETH is not followed (undisclosed). The attacker EOA held 0.061528228999996696 ETH at the time of reading.

```oak-flow
as_of: 2026-12-18T00:00Z
nodes:
  - {id: wal, chain: ethereum, role: victim, label: "55 wallets with old USDC allowances to the USDC Pod"}
  - {id: pod, chain: ethereum, address: 0x6F5587E191C8b222F634C78111F97c4851663ba4, role: vulnerable-contract, label: "USDC Pod proxy"}
  - {id: pdd, chain: ethereum, address: 0x9F4C5D8d9BE360DF36E67F52aE55C1B137B4d0C4, role: vulnerable-contract, label: "DAI Pod proxy"}
  - {id: dc1, chain: ethereum, address: 0xDc1E219cD86019f609Cd1dAB4BA361FE9dD1e4D0, role: attack-contract, label: "Upgrade-transaction contract"}
  - {id: rcv, chain: ethereum, address: 0x5f6F333e9b2e217634c73Ff1182C1Ab25C6511dc, role: attack-contract, label: "Drain contract"}
  - {id: atk, chain: ethereum, address: 0x1e7Bd709fb53ef70F6B6f9C04b1bd2e77d0dE29A, role: attacker-eoa, label: "Attacker EOA"}
  - {id: tc, chain: ethereum, address: 0xd90e2f925DA726b50C4Ed8D0Fb90Ad053324F31b, role: mixer, label: "Tornado Cash Router"}
edges:
  - {from: pdd, to: dc1, asset: DAI, amount: 6873.450600959765794418, tx: 0x01c089b5a5f4927e39f47ed2da586a2a9538d2d7435e6cf62b84b902cbcebf35, time: 2026-12-15T12:55:59Z, technique: T6.005, verified: oak}
  - {from: pod, to: dc1, asset: USDC, amount: 1325.695181, tx: 0x01c089b5a5f4927e39f47ed2da586a2a9538d2d7435e6cf62b84b902cbcebf35, time: 2026-12-15T12:55:59Z, technique: T6.005, verified: oak}
  - {from: wal, to: rcv, asset: USDC, amount: 142387.9214, tx: 0x93373cfa8ae9908176cb2509ccd481abd9601a6eb50a478ef332c3eda5778688, time: 2026-12-15T14:47:11Z, technique: T6.005, verified: oak}
  - {from: rcv, to: atk, asset: ETH, amount: 102.277181189459505994, tx: 0x93373cfa8ae9908176cb2509ccd481abd9601a6eb50a478ef332c3eda5778688, time: 2026-12-15T14:47:11Z, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 100, tx: 0xccd520f024c82e7e5910dbb58fcd21b2f1e5af0addb0f555738e146bb73329b2, time: 2026-12-15T15:39:23Z, technique: T7.001, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 10, tx: 0x1b89ffe3904bcdb311e2699cc9cf760a1113fe1d14be5c18b8c92619ed744d91, time: 2026-12-15T15:39:59Z, technique: T7.001, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 10, tx: 0x85bb5ad8c73ef7b7f5e226e6aa040aa94a8cc3624598aff79469d78c6fb37aea, time: 2026-12-15T15:40:35Z, technique: T7.001, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 10, tx: 0x6761f886da324c25c22a815d5cf6845feb2151aef2fb9b98ae6924a8a651c2e8, time: 2026-12-15T15:41:47Z, technique: T7.001, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 0.1, tx: 0xd50e3f3c4b1a03c73deded0fb942aa217eb26793709605a29b38ceb6a305f73d, time: 2026-12-15T15:42:23Z, technique: T7.001, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 0.1, tx: 0xe32de5d78a915fe95e7cc1b585b473d5fe8f87d0ce9e928e745eaaeb57ae137a, time: 2026-12-15T15:42:59Z, technique: T7.001, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 0.1, tx: 0x5b0c3e6bd5ac255f56e86c64e69ed6016d6831bf4fa7058724985294b1fdb966, time: 2026-12-15T15:43:35Z, technique: T7.001, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 0.1, tx: 0x6e6876d2c297a4f5795b73fbe682a3aff4937e64f079c01d096e43e377853b26, time: 2026-12-15T15:44:11Z, technique: T7.001, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 0.1, tx: 0x7520f929bc8db14c891718960aa67161e5de7c6c3f1d0dcb1a07d842ec1a80a3, time: 2026-12-15T15:44:47Z, technique: T7.001, verified: oak}
  - {from: atk, to: tc, asset: ETH, amount: 0.1, tx: 0x20d6412b9768a040a06f5e374dc2ceab5559aa2f2380488fce9a67cab45e0bfa, time: 2026-12-15T15:45:23Z, technique: T7.001, verified: oak}
```

The 130.6 ETH deposited exceeds the 102.277 ETH received in the drain transaction; the extra 28.3 ETH came from a source OAK did not identify (the EOA has no other plain ETH inflow in the first page of its transactions). The 6,873.45 DAI and 1,325.70 USDC legs end in the upgrade-transaction contract and were swapped and unwrapped in the same transaction.

## Root-cause evidence

- **Technique:** OAK-T11.014
- **Source:** <https://x.com/DefimonAlerts/status/2132868677800231117>; <https://hacked.slowmist.io/>; <https://revoke.cash/exploits/pooltogether?chainId=1>; on-chain data (traced by OAK)
- **Source type:** security-firm
- **Confidence:** corroborated
- **Evidence:** Defimon (relayed from a fetch summary), SlowMist and Revoke.cash independently describe a compromised legacy deployer or admin key, an upgrade of the Pod proxies, and a stale-allowance drain; SlowMist adds the EIP-7702 delegation to Multicall3 and Tornado Cash. OAK confirmed from the chain that a type-4 transaction carried a deployer-signed authorization to Multicall3, that both Pods emitted `Upgraded` in it, and that 55 wallets' USDC was pulled two hours later. Not established: how the key leaked, the owner of the upgrade-transaction sender EOA, whether the later ownership takeover reported by Revoke.cash was the same actor, the DAI-side victims, and any statement from PoolTogether. The sources describe the upgrade differently (Defimon: admin key upgrades the implementation slot; SlowMist: deployer delegated to Multicall3 by EIP-7702); the on-chain trace shows the 7702 delegation was how the admin call was made, so the two agree.

## Public references

- `[defimon2026pt]` — Defimon Alerts (X), PoolTogether legacy Pod proxy upgraded to Multicall3, stale-allowance drain (2026-12-15): <https://x.com/DefimonAlerts/status/2132868677800231117>
- `[slowmist2026pt]` — SlowMist Hacked, "PoolTogether V3" entry (2026-12-15): <https://hacked.slowmist.io/>
- `[revoke2026pt]` — Revoke.cash, PoolTogether exploit page (2026-12-15): <https://revoke.cash/exploits/pooltogether?chainId=1>
- `[etherscan01c0]` — Etherscan, upgrade transaction: <https://etherscan.io/tx/0x01c089b5a5f4927e39f47ed2da586a2a9538d2d7435e6cf62b84b902cbcebf35>
- `[etherscan9337]` — Etherscan, drain transaction: <https://etherscan.io/tx/0x93373cfa8ae9908176cb2509ccd481abd9601a6eb50a478ef332c3eda5778688>
- Related: [`examples/2026-12-hegic-manager-key-compromise-grantrole-pool-drain.md`](2026-12-hegic-manager-key-compromise-grantrole-pool-drain.md) (an old manager key used years after deployment). No earlier PoolTogether file exists in `examples/`.
