# DexFi — two administrative signing accounts were used to upgrade the vault beacon contracts to malicious code and withdraw user vault and LP assets — DexFi vaults / Base, Arbitrum, Robinhood Chain and others — 2026-12-20

**Loss:** **~\$1.62M** of TVL in the affected infrastructure, per DexFi: "approximately \$1.62 million in total value locked (TVL), the vast majority of which was impacted by the exploit. The final loss amount remains subject to reconciliation." SlowMist's tracker (relayed) lists \$1,620,000. DeFiLlama's hack record (relayed) lists \$1,200,000. DexFi offered a 10% bounty for the return of 90% of the stolen assets with a 72-hour deadline; no return is reported. DexFi's separate Bond Fund Aave position on Base (about \$916,000) is stated as unaffected.

**OAK Techniques observed:** **OAK-T6.005** (Proxy-Upgrade Malicious Switching — *primary, per SlowMist and Blockaid (both relayed)*. The vault implementations sat behind beacon contracts. The attacker upgraded the beacons to malicious implementations, so every vault behind a beacon ran attacker code and could hand over user assets, including Uniswap V3 and Aerodrome liquidity positions (Blockaid, relayed). See [`techniques/T6.005-proxy-upgrade-malicious-switching.md`](../techniques/T6.005-proxy-upgrade-malicious-switching.md)). **OAK-T11.014** (Operator Privileged-Key Compromise — *operator-stated*. DexFi: "unauthorized use of two administrative signing accounts". How the access was obtained is undisclosed. See [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md)).

**Attribution:** **unattributed.** DexFi says the attacker's funding history connects to an address labelled "Fake_Phishing4734896" on blockchain explorers, "being examined for potential links to previous security incidents". The address is not published. No firm names an actor.

**Key teaching point:** **Put the beacon's upgrade authority behind a timelock and a multisig that no two day-to-day signing accounts can satisfy, so a malicious implementation is visible and cancellable before it goes live.** Here two administrative signing accounts were enough to replace the code of every vault behind the beacons on several chains. A delay of even a day would have let monitoring catch the upgrade transactions before any asset moved.

## Summary

On 2026-12-20 an attacker used two of DexFi's administrative signing accounts to upgrade beacon contracts that control the implementations of DexFi's user vaults, then withdrew assets from vaults, liquidity pools and other protocol infrastructure. DexFi's post-mortem says this happened "across eight networks"; SlowMist names Base, Arbitrum and Robinhood Chain. Much of the loot was converted to ETH and bridged to Ethereum Mainnet, where DexFi counted about 856.97 ETH spread over ten wallets. DexFi says the method of access "remains under investigation". OAK could not find a published attacker address, upgrade transaction hash or beacon contract address, so no on-chain step is traced by OAK.

## Timeline (UTC)

Stages: **Entry** (two admin signing accounts, undisclosed) → **Preparation** (funding) → **Execution** (beacon upgrades and withdrawals) → **Money** (ETH, bridge to Ethereum) → **Response**. No source gives times of day for the on-chain steps; the dates come from DexFi's post-mortem.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-20 (undisclosed) | The attacker gains "unauthorized use of two administrative signing accounts" (DexFi). The route in is undisclosed: DexFi says "the precise method through which access was obtained remains under investigation". DexFi notes similarities to other attacks on signing infrastructure, including the Binance breach involving malware and compromised credentials; it does not say this was the method here. | **T11.014** |
| Before 2026-12-20 (undisclosed) | The attacker's wallet is funded; DexFi connects the funding history to an address labelled "Fake_Phishing4734896" on explorers. Address and amounts are not published. | — |
| 2026-12-20 (times undisclosed) | The two accounts are used to run "malicious contract upgrades" on the beacon contracts controlling the user vault implementations (SlowMist, Blockaid via DeFiLlama; both relayed). Beacon addresses and upgrade tx hashes are not published. | **T6.005** |
| 2026-12-20 (times undisclosed) | The upgraded implementations withdraw assets from vaults, liquidity pools and other infrastructure on eight networks, including users' Uniswap V3 and Aerodrome liquidity positions, to an attacker-controlled wallet (Blockaid, relayed). | **T6.005** |
| 2026-12-20 to 2026-12-21 (undisclosed) | "A significant portion" is converted to ETH and bridged to Ethereum Mainnet; about 856.97 ETH sits in ten wallets, with more on other networks (DexFi). Wallet addresses are not published. | — |
| 2026-12-21 | DexFi replaces the compromised signing accounts, restricts activity and pauses dependent protocols "to the extent possible", messages the attacker on-chain with a 10% bounty offer and 72-hour deadline, and says it is filing with the FBI IC3. It publishes the post-mortem (post timestamp 2026-12-21 19:28 UTC, read by OAK). | response |

Key addresses: none published by DexFi, SlowMist or Blockaid at the time of writing. The only address in the sources is DexFi's token `0x92a212d9f5eef0b262ac7d84aea64a0d0758b94f` on Arbitrum ([Arbiscan](https://arbiscan.io/address/0x92a212d9f5eef0b262ac7d84aea64a0d0758b94f)), listed by DeFiLlama as the protocol's address; it is not shown to be a beacon or a victim contract.

## Fund flow

No address or transaction hash for the beacons, the two signing accounts, the attacker wallets or the ten Ethereum wallets is public in the sources OAK read, so the flow below is relayed from DexFi, with no node addresses. It is to be replaced by a traced flow once addresses appear.

```oak-flow
as_of: 2026-12-23T12:00Z
nodes:
  - {id: vlt, chain: base, role: victim, label: "DexFi vaults and LP positions (Base, Arbitrum, Robinhood Chain and others; addresses undisclosed)"}
  - {id: atk, chain: base, role: attacker-receiver, label: "Attacker wallets (undisclosed)"}
  - {id: eth, chain: ethereum, role: attacker-holding, label: "Ten Ethereum wallets holding about 856.97 ETH (undisclosed)"}
edges:
  - {from: vlt, to: atk, asset: vault-and-LP-assets, verified: source, source: dexfi2026, technique: T6.005}
  - {from: atk, to: eth, asset: ETH, amount: 856.97, verified: source, source: dexfi2026}
```

## Root-cause evidence

- **Technique:** OAK-T6.005 (primary); OAK-T11.014
- **Source:** <https://x.com/DexFinance/status/2135095059121074268>; <https://hacked.slowmist.io/>; <https://api.llama.fi/hacks>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** Confirmed for the mechanism at the level the operator states it; the account-compromise method is undisclosed and "under investigation". DexFi's post-mortem states that "unauthorized use of two administrative signing accounts" enabled "malicious contract upgrades". SlowMist (relayed through a summarising fetch, so a paraphrase) says the attacker upgraded a beacon contract maliciously and drained user vaults and LP positions on Base, Arbitrum and Robinhood Chain; its tracker lists the attack method as unknown. DeFiLlama's record, which attributes the detail to Blockaid, says the upgraded implementations allowed withdrawal of Uniswap V3 and Aerodrome positions. Unknown: how the signing accounts were compromised, the upgrade transactions, and the beacon and attacker addresses. DexFi's loss figure (\$1.62M TVL) and DeFiLlama's (\$1.2M) differ.

## Public references

- `[dexfi2026]` — DexFi (operator), "DexFi Security Incident | Postmortem" (2026-12-21): <https://x.com/DexFinance/status/2135095059121074268>
- `[slowmist2026]` — SlowMist, hacked-incident tracker entry for DexFi (2026-12-20), read via a summarising fetch: <https://hacked.slowmist.io/>
- `[llama2026]` — DeFiLlama hacks dataset, "DexFi Aggregator" record citing Blockaid (2026-12-20): <https://api.llama.fi/hacks>
