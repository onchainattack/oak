# Shutter DAO — a Snapshot X proposal described as a 1 SHU test transfer carried a hidden delegatecall that would have emptied the treasury Safe; the Security Council cancelled it before voting opened — Shutter DAO 0x36 / Ethereum — 2026-09-29

**Loss:** **None.** The proposal was cancelled on-chain at block 26090998 (2026-09-30 14:49:23 UTC), before its voting window opened at block 26095502, per the Space contract's `ProposalCancelled` event for proposal 5 ([Blockscout logs](https://eth.blockscout.com/api/v2/addresses/0x594EB60b35C4E91A06a5df988e0504f7463cB769/logs)). The reviewer's fork simulation (not an on-chain event) projected a treasury loss of about 554k USDS and about 60 ETH, leaving the Safe with zero SHU, USDC, WETH, sUSDS and ETH ([review README](https://raw.githubusercontent.com/blockful/dao-proposals/main/src/shutter/proposals/snapshotx-5-treasury-drain/README.md)).

**OAK Techniques observed:** **OAK-T16.005** (Malicious Proposal Snowballing — *primary*. The proposal text said the treasury would send 1 SHU to a sub-DAO and the Snapshot UI showed no execution metadata, while the committed on-chain payload was one `DELEGATECALL` from the treasury Safe into an unverified contract. See [`techniques/T16.005-malicious-proposal-snowballing.md`](../techniques/T16.005-malicious-proposal-snowballing.md)). **OAK-T16.002** (Hostile-Vote Treasury Drain — secondary: the proposer bought enough voting token to clear the proposal threshold and aimed the payload at the treasury; the proposal never reached a vote. See [`techniques/T16.002-hostile-vote-treasury-drain.md`](../techniques/T16.002-hostile-vote-treasury-drain.md)).

**Attribution:** **unattributed** (the proposer address [`0x61F31C7B10ab421dD45aaC97813286A5Ed8aA880`](https://etherscan.io/address/0x61F31C7B10ab421dD45aaC97813286A5Ed8aA880) is public; the review links the drainer's deployer to an address with a history of address-poisoning and spoofed-token transfers, but names no actor).

**Key teaching point:** **Give a governance space an independent veto that works up to execution, and review the committed payload hash, not the description.** Here the Security Council Safe cancelled proposal 5 before voting began. The review's own tests show the payload hash does not match the description, so a check that decodes the calldata of every proposal against its text would catch this class.

## Summary

On 2026-09-29 an address submitted proposal 5, "Snapshot X execution re-test", to Shutter DAO 0x36's Snapshot X space on Ethereum. The description said the treasury would send 1 SHU to a sub-DAO. The committed payload was a single `DELEGATECALL` from the treasury Safe to an unverified contract that, per a community security review, would sell the treasury's assets and send the proceeds to a fresh address. The 1 SHU transfer was gated on a block number the voting period would already have passed, so it would never run. The Security Council (5-of-8 Safe) cancelled the proposal on 2026-09-30, before voting opened. No funds moved. The incident is documented by a Blockful review PR and by on-chain events; Shutter's own statement was not found.

## Timeline (UTC)

Stages: **Preparation** (funding, voting power, drainer deployment) → **Entry** (proposal submitted) → **Response** (review, cancel). Times for on-chain events are from Blockscout; the voting-window dates are the review's approximation.

| When | What happened | OAK |
|---|---|---|
| About 228 blocks before the proposal | Drainer contract [`0x77B19Bcb9BDad5bB6F9756d085084a1aa03b9fD0`](https://etherscan.io/address/0x77B19Bcb9BDad5bB6F9756d085084a1aa03b9fD0) deployed from an EOA the review links to address-poisoning history (deployer printed only in truncated form on the pages opened). | **T16.005** |
| Within about 150 blocks before the proposal | Proposer funded with 6.04 ETH from an exchange hot wallet, swaps 5.7 ETH for about 10.36M SHU on Uniswap V2, self-delegates. The threshold is 10M SHU; quorum is 30M SHU, so the proposer could submit but not pass it alone. | **T16.002** |
| 2026-09-29 05:42:23 | Proposal 5 created via [`0xac40a1d7fc085af0025deb3367cf3e6945af91bd4093672762f65952b8b98f3c`](https://etherscan.io/tx/0xac40a1d7fc085af0025deb3367cf3e6945af91bd4093672762f65952b8b98f3c) (block 26081102), execution strategy `0x5716a3b2d988Bd7a2D95942ee8a175D27a75E7bB`, payload hash `0x404395cd7f9284437b243055ff230c654e20353f448a8fafc5059bc972f8ed1e`. Payload: operation 1 (`DELEGATECALL`), value 0, data `0x8a4068dd` to the drainer. | **T16.005** |
| 2026-09-29 | Blockful's review PR #124 opens and merges, recommending that the Council cancel. | response |
| 2026-09-30 14:49:23 | Council Safe executes [`0x8e7c3e7202f7d84ea4d4c45d6281e06269b893328c98b8786514c7dea7ac758d`](https://etherscan.io/tx/0x8e7c3e7202f7d84ea4d4c45d6281e06269b893328c98b8786514c7dea7ac758d) (block 26090998); the Space emits `ProposalCancelled(5)` in the same block. | response |
| Block 26095502 onward (about 2026-10-01 to 2026-10-04) | Planned voting window. Proposal 5 was already cancelled; no execution. | — |
| After cancellation | Funds: none moved. The recipient of the proceeds was a fresh address printed only in truncated form on the pages opened. | — |

Key addresses:

- Snapshot X space (Shutter DAO 0x36) — [`0x594EB60b35C4E91A06a5df988e0504f7463cB769`](https://etherscan.io/address/0x594EB60b35C4E91A06a5df988e0504f7463cB769)
- Proposer — [`0x61F31C7B10ab421dD45aaC97813286A5Ed8aA880`](https://etherscan.io/address/0x61F31C7B10ab421dD45aaC97813286A5Ed8aA880)
- AvatarExecutionStrategy — [`0x5716a3b2d988Bd7a2D95942ee8a175D27a75E7bB`](https://etherscan.io/address/0x5716a3b2d988Bd7a2D95942ee8a175D27a75E7bB)
- Drainer contract (unverified) — [`0x77B19Bcb9BDad5bB6F9756d085084a1aa03b9fD0`](https://etherscan.io/address/0x77B19Bcb9BDad5bB6F9756d085084a1aa03b9fD0)
- Security Council Safe (5-of-8) — [`0x3ea731dAF66D6A7980549f90152CD9A761B9c0C0`](https://etherscan.io/address/0x3ea731dAF66D6A7980549f90152CD9A761B9c0C0)

The treasury Safe, the sub-DAO, the attacker recipient and the funding hot wallet appear only in truncated form on the pages opened and are not listed.

## Funds (none moved)

Not applicable: no funds left the treasury. The projected recipient of the drain is undisclosed in full on the pages opened.

## Root-cause evidence

- **Technique:** OAK-T16.005
- **Source:** <https://github.com/blockful/dao-proposals/pull/124>; <https://raw.githubusercontent.com/blockful/dao-proposals/main/src/shutter/proposals/snapshotx-5-treasury-drain/README.md>; <https://eth.blockscout.com/api/v2/addresses/0x594EB60b35C4E91A06a5df988e0504f7463cB769/logs>
- **Source type:** independent-researcher
- **Confidence:** reported
- **Evidence:** A DAO security team's review decoded the committed payload and showed with fork tests that the payload hash does not match the description and that execution would drain the Safe. The proposal's existence, author, payload and cancellation are confirmed by on-chain events and the committed calldata JSON. The drainer's behaviour comes from the review's simulation; the contract is unverified and OAK did not decompile it. Shutter's own statement on the incident was not found, so the mechanism rests on one third-party review. The loss figure is a simulation, not an on-chain loss.

## Public references

- `[blockful2026shutter]` — Blockful, "[SHUTTER] Snapshot X proposal 5: malicious treasury drain", PR #124 (2026-09-29): <https://github.com/blockful/dao-proposals/pull/124>
- `[blockful2026shutterreadme]` — Blockful, review README for proposal 5: <https://raw.githubusercontent.com/blockful/dao-proposals/main/src/shutter/proposals/snapshotx-5-treasury-drain/README.md>
- `[blockful2026shuttercalldata]` — Blockful, committed proposal calldata: <https://raw.githubusercontent.com/blockful/dao-proposals/main/src/shutter/proposals/snapshotx-5-treasury-drain/proposalCalldata.json>
- `[blockscout2026shutter]` — Blockscout, Space contract event logs: <https://eth.blockscout.com/api/v2/addresses/0x594EB60b35C4E91A06a5df988e0504f7463cB769/logs>
- `[blockscout2026shuttercancel]` — Blockscout, Council Safe transactions: <https://eth.blockscout.com/api/v2/addresses/0x3ea731dAF66D6A7980549f90152CD9A761B9c0C0/transactions>
