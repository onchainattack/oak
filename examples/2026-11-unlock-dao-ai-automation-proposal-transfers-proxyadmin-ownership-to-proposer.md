# Unlock DAO — a proposal presented as an AI and automation plan carried three transferOwnership calls that hand the DAO's ProxyAdmins to the proposer; it passed and is queued, outcome pending — Unlock Protocol / Base — 2026-11-19 (proposed) to 2026-11-29 (passed and queued)

**Loss:** **None reported as of 2026-11-30.** No funds had been taken when Unlock Labs filed its request on 2026-11-29, and [Revoke](https://revoke.cash/exploits/unlock-protocol) repeats that no funds were taken when its entry was written. **The outcome is pending**: the queued proposal can be executed by anyone from 2026-12-01 02:27:06 UTC, and this file records the state as of 2026-11-30 16:22 UTC. Exposure named by the sources: 57 locks holding a non-zero USDC allowance from at least one wallet, 34 of them unlimited ([Unlock Labs' request](https://github.com/RevokeCash/revoke.cash/issues/326)); Revoke's page, as of 2026-11-30, says about 130 wallets had active approvals to 64 locks, mostly for USDC.

**OAK Techniques observed:** **OAK-T16.005** (Malicious Proposal Snowballing — *primary*. The proposal text read as a plan for a governance AI assistant and DAO automation, while the committed on-chain calls are three `transferOwnership` calls to the proposer's address, read by OAK from the proposal transaction. The mismatch between description and payload is the defining shape. See [`techniques/T16.005-malicious-proposal-snowballing.md`](../techniques/T16.005-malicious-proposal-snowballing.md)). The sources also say the vote was cast in a burst shortly before the close; where the 12.5M votes of the twelve wallets came from (delegation, purchase) is undisclosed in the pages opened, so no vote-acquisition Technique is declared. The attack had not yet produced a theft, so no laundering Technique applies.

**Attribution:** **unattributed** (the proposer and beneficiary address is [`0xbFb24cC7fF41b42C371f42e299bFa7Ba0394Bc18`](https://basescan.org/address/0xbFb24cC7fF41b42C371f42e299bFa7Ba0394Bc18); no source opened names an actor).

**Key teaching point:** **Decode the calldata of every proposal against its text before voting closes, and keep a cancel role on the timelock.** The payload is three plain `transferOwnership` calls visible in the proposal transaction. The timelock had no canceller, so once the proposal passed nothing on-chain could stop it, and the project could only warn users and tell them to pull their approvals. A defeated September 2026 proposal on the same governor, "Introduce and Assign the Governance Cancel Role", had proposed such a role ([Unlock governance list](https://governance.unlock-protocol.com/proposals)). Compare the Security Council cancel that stopped [the Shutter DAO proposal](2026-09-shutter-dao-snapshot-x-proposal-5-hidden-delegatecall-treasury-drain-cancelled.md).

## Summary

On 2026-11-19 the address `0xbFb24cC7fF41b42C371f42e299bFa7Ba0394Bc18` submitted a proposal to the Unlock DAO governor on Base titled "Unlock Protocol AI Integration & Automation Initiative Proposal". Its text describes a governance AI assistant, DAO operations automation, AI-written newsletters and AI-agent integration. The calls in the transaction are three `transferOwnership(proposer)` calls on three contracts owned by the DAO timelock. [Revoke](https://revoke.cash/exploits/unlock-protocol) describes these as the contracts that control upgrades of the timelock, the governor and the UP token; Unlock Labs calls them "the DAO's ProxyAdmins". The vote closed on 2026-11-29. Twelve wallets voted For in one block about 96 seconds before the close; the list page shows 12,793,316.03 UP For and 8,246,711.79 UP Against. The proposal was queued in the timelock at 2026-11-29 02:27:06 UTC with a two-day delay. The project posted its warning at 22:44 UTC on 2026-11-29 and Unlock Labs asked Revoke to list the affected locks. If the ownership transfers execute, the proposer controls the upgrade path of every lock on Base and could upgrade locks to code that pulls tokens from wallets that approved them ([Unlock Labs](https://github.com/RevokeCash/revoke.cash/issues/326), a statement of risk, not an observed theft).

## Timeline (UTC)

Stages: **Entry** (proposal submitted with a benign description) → **Preparation** (twelve votes in one block) → **Execution** (queued; ownership transfer pending) → **Money** (nothing moved) → **Response** (warnings, approval-revoke list). Times of on-chain events were read by OAK from Base block timestamps; response times are from the posts cited.

| When | What happened | OAK |
|---|---|---|
| 2026-11-19 02:22:35 | Proposer submits the proposal in [`0xb6544f35cc4bfe448006a474a1ef5d6dc1d20426287cf86bcd00c90cefb0da41`](https://basescan.org/tx/0xb6544f35cc4bfe448006a474a1ef5d6dc1d20426287cf86bcd00c90cefb0da41) (block 59322897) to the governor. Three targets, each with `transferOwnership` to the proposer address; description text is the AI and automation plan. | **T16.005** |
| 2026-11-19 to 2026-11-29 | Voting period. Whether the project saw or discussed the proposal in this window: undisclosed. A third party says it warned the project on Discord "last month" with no reply; the screenshot behind that post was not readable as text ([post](https://x.com/ItsSunshineXD/status/2127248672950047170)). | — |
| 2026-11-29 02:20:59 | Twelve wallets cast For votes in block 63642418 (weights below), about 96 seconds before the 02:22:35 close implied by the 10-day period; Unlock Labs says the votes were sniped 2 minutes before close. Where the voting power came from: undisclosed. | **T16.005** |
| 2026-11-29 02:27:06 | Proposal queued in the timelock in [`0x06d95cde0d5e1e232f3b09d7ae6f91bd497f4c935b3cc3c05810cdfeb47cdf7c`](https://basescan.org/tx/0x06d95cde0d5e1e232f3b09d7ae6f91bd497f4c935b3cc3c05810cdfeb47cdf7c) (block 63644254), sent by the proposer, eta 2026-12-01 02:27:06 (delay 172800 s). | **T16.005** |
| 2026-11-29 20:39 | Unlock Labs files a request with Revoke to list 57 locks, saying the timelock has no canceller. | response |
| 2026-11-29 22:44 | [@UnlockProtocol](https://x.com/UnlockProtocol/status/2127171810395574642) posts its critical alert and asks users to act no later than November 30. | response |
| 2026-11-30 05:36 | Revoke posts an urgent warning and publishes its exploit checker. | response |
| 2026-11-30 16:22 | OAK reads the three target contracts: each still reports the timelock as owner. Ownership not yet transferred. | — |
| 2026-12-01 02:27:06 | Earliest execution time; anyone may execute. Outcome: pending at the date of this file. | **T16.005** |

Voters (all For, block 63642418, weights in UP, read from the governor's vote events; addresses in full):

- [`0x0afa856aae58ad15224f7793cff688ecae7278aa`](https://basescan.org/address/0x0afa856aae58ad15224f7793cff688ecae7278aa) 4,052,376.98
- [`0xfc910bd1d90a4276f64b54e87307579bd5c37c56`](https://basescan.org/address/0xfc910bd1d90a4276f64b54e87307579bd5c37c56) 3,089,356.08
- [`0xe5ed80086bc148de98d8524281fffc56504a84a2`](https://basescan.org/address/0xe5ed80086bc148de98d8524281fffc56504a84a2) 825,077.32
- [`0x1cbe7e45307df0b28bd52f5c12ca93e66c5cee0c`](https://basescan.org/address/0x1cbe7e45307df0b28bd52f5c12ca93e66c5cee0c) 797,658.09
- [`0xf4c5b6352a855578340377fcfddc12aa46e23dd3`](https://basescan.org/address/0xf4c5b6352a855578340377fcfddc12aa46e23dd3) 723,371.13
- [`0x9ed67ddff607813264b044d75525731e6daba654`](https://basescan.org/address/0x9ed67ddff607813264b044d75525731e6daba654) 593,149.39
- [`0x355b9a4b71e679740d4c3c33b5fb9d6243d6ccdc`](https://basescan.org/address/0x355b9a4b71e679740d4c3c33b5fb9d6243d6ccdc) 514,859.72
- [`0xc08aa91a18af375c2896247f58e92c738141ab49`](https://basescan.org/address/0xc08aa91a18af375c2896247f58e92c738141ab49) 494,643.51
- [`0xb6b2692b6513f2f0a702c3af2dc120db169fce69`](https://basescan.org/address/0xb6b2692b6513f2f0a702c3af2dc120db169fce69) 453,181.59
- [`0x8aa47916776cdc3706ca643cc8a5bb4f71bdedba`](https://basescan.org/address/0x8aa47916776cdc3706ca643cc8a5bb4f71bdedba) 403,239.53
- [`0x1ed86bfbf91e2932c0138af486e255f2cdf2858f`](https://basescan.org/address/0x1ed86bfbf91e2932c0138af486e255f2cdf2858f) 320,615.52
- [`0x7e1d5f039a5cb53f1ce0b99a887b3df817fcb675`](https://basescan.org/address/0x7e1d5f039a5cb53f1ce0b99a887b3df817fcb675) 249,415.40

These twelve total about 12.52M UP of the 12.79M For shown on the governance list; the rest came from votes outside the block range OAK read. Against votes total 8.25M UP (list page), so the twelve wallets decided the result.

Key addresses:

- Proposer and new-owner address — [`0xbFb24cC7fF41b42C371f42e299bFa7Ba0394Bc18`](https://basescan.org/address/0xbFb24cC7fF41b42C371f42e299bFa7Ba0394Bc18)
- Governor (target of propose and queue) — [`0x65ba0624403fc5ca2b20479e9f626ed4d78e0ad9`](https://basescan.org/address/0x65ba0624403fc5ca2b20479e9f626ed4d78e0ad9)
- Timelock — [`0xB34567C4cA697b39F72e1a8478f285329A98ed1b`](https://basescan.org/address/0xB34567C4cA697b39F72e1a8478f285329A98ed1b)
- Contract to be transferred (owner: timelock as of 2026-11-30 16:22) — [`0x5f41928f52ed75db7f53237809b65be2c9c949d8`](https://basescan.org/address/0x5f41928f52ed75db7f53237809b65be2c9c949d8)
- Contract to be transferred (same) — [`0x5c17f89e0b54938f5252d0a34ad2c82da5643671`](https://basescan.org/address/0x5c17f89e0b54938f5252d0a34ad2c82da5643671)
- Contract to be transferred (same) — [`0xf7521e34233b8a450b002f302bd34a88fa456063`](https://basescan.org/address/0xf7521e34233b8a450b002f302bd34a88fa456063)
- USDC on Base (the token behind most approvals) — [`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`](https://basescan.org/address/0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913)
- Locks with live USDC allowances: 57 addresses, listed in full in [Unlock Labs' request](https://github.com/RevokeCash/revoke.cash/issues/326) and on [Revoke's checker](https://revoke.cash/exploits/unlock-protocol); not repeated here.

What is not known yet: whether the proposal is executed or blocked; who controls the twelve voting wallets and how they got their power; what the project did between 2026-11-19 and 2026-11-29; whether the team has a way to stop execution (Unlock Labs says none exists on-chain); the identity of the proposer. [DefimonAlerts](https://x.com/DefimonAlerts/status/2127325604684947784) says one of its subscribers reported the proposal to the project, which "failed to act in time"; this is a security monitor's claim and the report date is not given.

## Fund flow

No funds have moved. No funds have moved: the loss is zero and the only pending transfer is of contract ownership, as of 2026-11-30 16:22 UTC (checked by OAK on Base). The block below has one zero-value edge, the queue call, only because the format needs an edge; it is a control step, not money. Re-trace after 2026-12-01 02:27:06 UTC.

```oak-flow
as_of: 2026-11-30T16:30Z
nodes:
  - {id: prop, chain: base, address: 0xbFb24cC7fF41b42C371f42e299bFa7Ba0394Bc18, role: attacker-eoa, label: "Proposer / new owner"}
  - {id: gov, chain: base, address: 0x65ba0624403fc5ca2b20479e9f626ed4d78e0ad9, role: victim, label: "Unlock DAO governor (queue call; the timelock 0xB34567C4cA697b39F72e1a8478f285329A98ed1b holds the queued transfers)"}
edges:
  - {from: prop, to: gov, asset: none-queue-call, amount: 0, tx: 0x06d95cde0d5e1e232f3b09d7ae6f91bd497f4c935b3cc3c05810cdfeb47cdf7c, time: 2026-11-29T02:27:06Z, technique: T16.005, verified: oak}
```

## Root-cause evidence

- **Technique:** OAK-T16.005
- **Source:** <https://github.com/RevokeCash/revoke.cash/issues/326>; <https://x.com/UnlockProtocol/status/2127171810395574642>; <https://revoke.cash/exploits/unlock-protocol>; on-chain reads by OAK of Base transactions `0xb6544f35cc4bfe448006a474a1ef5d6dc1d20426287cf86bcd00c90cefb0da41` and `0x06d95cde0d5e1e232f3b09d7ae6f91bd497f4c935b3cc3c05810cdfeb47cdf7c`
- **Source type:** operator
- **Confidence:** corroborated
- **Evidence:** Unlock Labs states the mechanism (ProxyAdmin ownership to the proposer, queued in the timelock, executable from 2026-12-01 02:27:06 UTC, no canceller). OAK confirmed from the chain that the proposal transaction carries three `transferOwnership` calls to the proposer address, that the queue transaction set the same eta, and that the targets still reported the timelock as owner on 2026-11-30. Not settled: the consequence (upgrade of locks and use of approvals) is the operator's stated risk and has not happened; the claim that no canceller exists is Unlock Labs', not checked by OAK; vote-acquisition is unknown. The Techniques page for T16.005 centres on text-versus-payload divergence, which fits here because the description does not mention ownership transfer.

## Public references

- `[unlocklabs2026]` — Unlock Labs (core team), request to Revoke, "Exploit list request: Unlock Protocol DAO governance takeover on Base" (2026-11-29, updated 2026-11-30): <https://github.com/RevokeCash/revoke.cash/issues/326>
- `[unlockprotocol2026]` — Unlock Protocol on X, critical security alert (2026-11-29): <https://x.com/UnlockProtocol/status/2127171810395574642>
- `[revoke2026unlock]` — Revoke, Unlock Protocol governance attack (Base) exploit checker (version of 2026-11-30): <https://revoke.cash/exploits/unlock-protocol>
- `[revoketweet2026]` — Revoke on X (2026-11-30): <https://x.com/RevokeCash/status/2127275645445021821>
- `[unlockgov2026]` — Unlock DAO governance proposals list (read 2026-11-30): <https://governance.unlock-protocol.com/proposals>
- `[goplus2026unlock]` — GoPlus Security on X (2026-11-30): <https://x.com/GoPlusSecurity/status/2127329529215750352>
- `[defimon2026unlock]` — DefimonAlerts on X (2026-11-30): <https://x.com/DefimonAlerts/status/2127325604684947784>
- `[tokenpost2026unlock]` — TokenPost, "Unlock Protocol Warns Malicious Base Proposal Could Put Funds at Risk" (2026-11-29): <https://www.tokenpost.com/news/technology/64679>
- `[rektradar2026nov30]` — Rekt Radar, daily exploits 30 Nov 2026: <https://www.rektradar.xyz/web3-daily-exploits-30-nov-2026-eos-eyeonthesky-69k-burn-flaw/>
