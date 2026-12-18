# Cosmic Signature — a bid placed after the round deadline had passed only moved the deadline forward by one increment, so the deadline stayed in the past and the new last bidder claimed the main prize at once — CosmicSignatureGameV3 / Arbitrum — 2026-12-17

**Loss:** **12.39 ETH** per SlowMist ("CosmicSignatureGameV3 Loss: 12.39 ETH"). OAK's own read of Arbitrum balances agrees: the attacker's address gained **12.387246587648805 ETH** net in the exploit block, while the game contract's balance fell **33.361816218947645 ETH** (see Fund flow). A US-dollar figure is not given in the source. Recovery or reimbursement: undisclosed. No Cosmic Signature statement was found.

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *primary, per SlowMist (reported)*. `bidWithEth(int256,string,uint256)` calls `_extendMainPrizeTime()`, which adds one increment to `mainPrizeTime` even when that time is already past, and does not set it from `block.timestamp`; nothing checks afterwards that `mainPrizeTime > block.timestamp`. The caller was entitled to bid and to claim; the contract's time-window state was wrong after the bid. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md)). No narrower Technique exists for time-window or deadline state, and no access-control check failed, so T9.004 does not fit. T9.016 is the closest class, not a perfect one: the broken value is a deadline, not a balance or share price. No secondary Technique is stated by any source.

**Attribution:** **unattributed** (SlowMist names the attacker address [`0x194Ed91AF11A0884bcd0Ae8B66BF75572726F7fC`](https://arbiscan.io/address/0x194Ed91AF11A0884bcd0Ae8B66BF75572726F7fC) but gives no identity).

**Key teaching point:** **After every state change that sets a deadline, assert the invariant the rest of the contract relies on, here `mainPrizeTime > block.timestamp`, or set the deadline from `block.timestamp` when the old one has expired.** The code extended an old deadline by one step. Once a round was already past its deadline, one more bid could not reopen it, so the bidder who triggered it could claim straight away.

## Summary

On 2026-12-17 an attacker used one transaction on Arbitrum to bid on a Cosmic Signature round whose main-prize deadline had already passed and then claim the main prize. SlowMist's account is that the contract extended the expired deadline by one increment instead of resetting it from the current time, so the deadline was still in the past and the new last bidder passed the claim check at once. The attacker's address ended up 12.387 ETH richer; the game contract paid out 33.36 ETH in total, of which three other addresses received the rest (roles undisclosed). Four minutes later the attacker sent 12.400903963185968 ETH to a contract with swap-style calldata; where it went next is undisclosed. SlowMist's alert is the only source found; no operator statement was found.

**Who the "victim" is.** SlowMist labels as victim [`0x6a714ae7b5b6ea520f6bca23d2e609c4fd5863f2`](https://arbiscan.io/address/0x6a714ae7b5b6ea520f6bca23d2e609c4fd5863f2), the game contract that holds the prize pool. OAK read its EIP-1967 implementation slot: it points to the "Vulnerable Contract" [`0xc1b97e1b0bac86248653b18706dbc5c8898c5c06`](https://arbiscan.io/address/0xc1b97e1b0bac86248653b18706dbc5c8898c5c06), so the victim address is the proxy and the vulnerable code is its implementation (traced by OAK). The money lost came out of the pool. Which earlier bidder would have won had the deadline held, and whether they lost anything, is undisclosed.

## Timeline (UTC)

**Flaw** (deadline logic) → **Preparation** (attack contract, not separately visible) → **Take** (bid and claim in one transaction) → **Money** (swap-style transfer) → **Response** (none found). Times are from the block timestamps of OAK's Arbitrum reads.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-17 (deployment date undisclosed) | `_extendMainPrizeTime()` in CosmicSignatureGameV3 added one increment to an already-expired `mainPrizeTime` without rebasing to `block.timestamp`, and nothing checked `mainPrizeTime > block.timestamp` after a bid (SlowMist). | **T9.016** |
| 2026-12-17 01:35:17 (preparation not separately visible; the attacker address had nonce 0 before this transaction, traced by OAK) | Attacker address [`0x194Ed91AF11A0884bcd0Ae8B66BF75572726F7fC`](https://arbiscan.io/address/0x194Ed91AF11A0884bcd0Ae8B66BF75572726F7fC) sent tx [`0x4316456f1cd6a3ec9cc52c7360f9d7641ef55f15debaf07774498da975529f28`](https://arbiscan.io/tx/0x4316456f1cd6a3ec9cc52c7360f9d7641ef55f15debaf07774498da975529f28) (block 534012455), which created contract [`0x9a07229bc15fc5452ba31632952f2bf4c4f80c10`](https://arbiscan.io/address/0x9a07229bc15fc5452ba31632952f2bf4c4f80c10). SlowMist: a post-expiry bid leaves the deadline in the past and the new last bidder claims. The receipt carries 115 logs, 26 of them CST token mints; the game contract's balance fell 33.361816218947645 ETH and the attacker's rose 12.387246587648805 ETH in the block. OAK has not decoded the call sequence inside the transaction. | **T9.016** |
| 2026-12-17 01:39:19 (funds moved) | Tx [`0x917131cc4c1ced7170d4d0e6bb4eecbc2b45b505778983f60355539f2785cadf`](https://arbiscan.io/tx/0x917131cc4c1ced7170d4d0e6bb4eecbc2b45b505778983f60355539f2785cadf): the attacker sent 12.400903963185968 ETH to contract [`0xba3cb449bd2b4adddbc894d8697f5170800eadec`](https://arbiscan.io/address/0xba3cb449bd2b4adddbc894d8697f5170800eadec) with selector `0x322bba21` and the native-ETH placeholder `0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee` in the calldata, a swap-style call. What the contract is and the output asset and destination are undisclosed; the funds were moved on within four minutes, which is not by itself a laundering Technique. | — |
| 2026-12-17 03:58 | SlowMist posted its alert. | — |
| After 2026-12-17 | Pause, statement, fix, compensation: none found. | response |

Key addresses:

- Attacker — [`0x194Ed91AF11A0884bcd0Ae8B66BF75572726F7fC`](https://arbiscan.io/address/0x194Ed91AF11A0884bcd0Ae8B66BF75572726F7fC)
- Attack contract (created in the exploit transaction, traced by OAK) — [`0x9a07229bc15fc5452ba31632952f2bf4c4f80c10`](https://arbiscan.io/address/0x9a07229bc15fc5452ba31632952f2bf4c4f80c10)
- Victim: game contract holding the prize pool, an EIP-1967 proxy — [`0x6a714ae7b5b6ea520f6bca23d2e609c4fd5863f2`](https://arbiscan.io/address/0x6a714ae7b5b6ea520f6bca23d2e609c4fd5863f2)
- Vulnerable implementation behind the proxy — [`0xc1b97e1b0bac86248653b18706dbc5c8898c5c06`](https://arbiscan.io/address/0xc1b97e1b0bac86248653b18706dbc5c8898c5c06)
- Recipient of the attacker's 12.4 ETH, role undisclosed — [`0xba3cb449bd2b4adddbc894d8697f5170800eadec`](https://arbiscan.io/address/0xba3cb449bd2b4adddbc894d8697f5170800eadec)
- Other recipients of game-contract ETH in the exploit block, roles undisclosed — [`0xe1b619e9b39ea4109d2f429ea5eaa307759b0011`](https://arbiscan.io/address/0xe1b619e9b39ea4109d2f429ea5eaa307759b0011), [`0x6308a405b4ff1ea890870efe2a6d036750b81f7c`](https://arbiscan.io/address/0x6308a405b4ff1ea890870efe2a6d036750b81f7c), [`0x96bb0adb414d5350f435e52f94946b6c7a0760a9`](https://arbiscan.io/address/0x96bb0adb414d5350f435e52f94946b6c7a0760a9)

## Fund flow

Traced by OAK from Arbitrum public RPC (`verified: oak`). Public RPC does not show internal ETH transfers, so the first edge is the net balance change of the attacker address across the exploit block (block 534012454 to 534012455), not a single transfer, and it is net of whatever the attacker paid in bids. The game contract's balance fell 33.361816218947645 ETH in the same block; the attacker (12.387246587648805), [`0xe1b619e9b39ea4109d2f429ea5eaa307759b0011`](https://arbiscan.io/address/0xe1b619e9b39ea4109d2f429ea5eaa307759b0011) (13.982973931727342), [`0x6308a405b4ff1ea890870efe2a6d036750b81f7c`](https://arbiscan.io/address/0x6308a405b4ff1ea890870efe2a6d036750b81f7c) (3.4957434829318355) and [`0x96bb0adb414d5350f435e52f94946b6c7a0760a9`](https://arbiscan.io/address/0x96bb0adb414d5350f435e52f94946b6c7a0760a9) (3.4957434829318355) gained the same total. Only the attacker's share is a loss attributed to the exploit by SlowMist; what the others are is undisclosed, and OAK has not read the game's code.

```oak-flow
as_of: 2026-12-18T00:00Z
nodes:
  - {id: vic, chain: arbitrum, address: 0x6a714ae7b5b6ea520f6bca23d2e609c4fd5863f2, role: vulnerable-contract, label: "Game contract (prize pool, EIP-1967 proxy)"}
  - {id: atk, chain: arbitrum, address: 0x194ed91af11a0884bcd0ae8b66bf75572726f7fc, role: attacker-eoa, label: "Attacker"}
  - {id: rtr, chain: arbitrum, address: 0xba3cb449bd2b4adddbc894d8697f5170800eadec, role: unknown, label: "Swap-style contract, undisclosed"}
edges:
  - {from: vic, to: atk, asset: ETH, amount: 12.387246587648805, tx: 0x4316456f1cd6a3ec9cc52c7360f9d7641ef55f15debaf07774498da975529f28, time: 2026-12-17T01:35:17Z, technique: T9.016, verified: oak}
  - {from: atk, to: rtr, asset: ETH, amount: 12.400903963185968, tx: 0x917131cc4c1ced7170d4d0e6bb4eecbc2b45b505778983f60355539f2785cadf, time: 2026-12-17T01:39:19Z, verified: oak}
```

The attacker address held 0.000998860378216 ETH at the latest block OAK read. What happened after the second transaction is undisclosed. The 12.400903963185968 ETH sent is the attacker's balance at that time minus 0.001 ETH, which is why it is slightly above the net gain.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/SlowMist_Team/status/2133411401456853314>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** One same-day alert from SlowMist names the function path, the missing rebase and the missing post-bid check, and gives the attacker, victim, vulnerable contract and a transaction. OAK confirmed on-chain that the transaction exists, that the victim address is a proxy to the named implementation, and that the ETH balance moved as the loss figure implies. OAK has not read the implementation's source or decoded the call sequence. Not established: the operator's own account, whether the bidder before the attacker was affected, what the other three recipients are, and whether a fix or reimbursement followed.

## Public references

- `[slowmistx2026]` — SlowMist (X), TI alert on CosmicSignatureGameV3 (2026-12-17): <https://x.com/SlowMist_Team/status/2133411401456853314>
- `[arbiscantx2026]` — Arbiscan, exploit transaction (2026-12-17): <https://arbiscan.io/tx/0x4316456f1cd6a3ec9cc52c7360f9d7641ef55f15debaf07774498da975529f28>
