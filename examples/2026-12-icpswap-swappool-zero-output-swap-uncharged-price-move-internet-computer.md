# ICPSwap — a swap that returned zero output still moved pool price and was never charged for its input — ICPSwap SwapPool canisters / Internet Computer — 2026-12-02

**Loss:** **slightly over 6,000 ICP**, from multiple pools, per the operator's own estimate (ICPSwap post, 2026-12-04: "an estimated loss of slightly over 6,000 ICP"). Recovery: none reported. The team stated it "is prepared to cover the losses". No USD figure is published; OAK does not convert it.

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *primary*, per the operator's fix commit). In the `SwapPool` canister (Motoko), a swap computed against the pool could end with a zero output amount. `_executeSwap` charges the caller's input only when the output is above zero, but the swap step had already written the new price, tick and fee growth. A zero-output swap therefore changed pool state and charged nobody. The commit adds a check that rejects the swap when the output is zero. The caller was entitled to call `swap`; the pool's bookkeeping was wrong. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md). No other Technique is stated by a source.

**Attribution:** **unattributed** (the operator published no attacker principal, and no analytics firm attribution was found).

**Key teaching point:** **Reject any swap whose output is zero before it writes pool state, and fuzz the swap path for the invariant that pool state moves only if the caller was debited.** The flaw sat on a rarely exercised branch. The fix also puts pools in withdraw-only mode by default, so the next unknown bug cannot be used to trade while liquidity can still leave.

## Summary

ICPSwap, a DEX on the Internet Computer built on Uniswap-V3-style pools, said on 2026-12-04 that it "experienced an exploit the day before yesterday", that is 2026-12-02, with an estimated loss of slightly over 6,000 ICP. The fix commit in the public `icpswap-v3-service` repository is stamped 2026-12-02T13:58:06Z. Its message is "fix: reject zero-output swaps and default pools to withdraw-only". The post says the vulnerability was "promptly identified and fixed", that liquidity withdrawals would reopen within 48-72 hours, and that swaps stay suspended until the code has had another audit. The post does not say how the attacker turned the bug into ICP, which pools were hit, or which principals were involved. Those steps are undisclosed.

## Timeline (UTC)

Stages: **Flaw** (zero-output swap commits state), **Take** (undisclosed), **Money** (undisclosed), **Response** (fix, suspension, reimbursement). The exploit time is not published; the fix commit time and post time come from GitHub and X.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-02 (undisclosed since when) | `SwapPool` v3.7.5 let a swap with zero output commit its price, tick and fee-growth updates. `_executeSwap` debits the caller's input only when the output is above zero, so such a swap charged no one. | **T9.016** |
| Before 2026-12-02 (undisclosed) | Preparation by the attacker (funding, positions, choice of pools): not published. | undisclosed |
| 2026-12-02 (exact time undisclosed; before 13:58) | Exploit against multiple SwapPool canisters; total "slightly over 6,000 ICP". The transactions are not published. | **T9.016** |
| 2026-12-02 and after (undisclosed) | Where the ICP went and whether it moved on: not published. | undisclosed |
| 2026-12-02 13:58:06 | Fix committed (v3.7.5 to v3.7.6): swaps with zero output return the error "Swap output is zero"; a new pool mode `#WithdrawOnly` is the default and blocks `swap`, `mint`, `depositFrom`, `depositAndSwap`, `depositFromAndSwap`, `increaseLiquidity`, `addLimitOrder`, `depositAllAndMint` and the quote methods for non-privileged callers. | response |
| 2026-12-04 08:48:50 | ICPSwap post: loss estimate, team to cover losses, withdrawals to reopen in 48-72 hours, swaps suspended pending another audit. | response |

Key addresses:

- Attacker principal: undisclosed.
- Affected SwapPool canister ids: undisclosed ("multiple pools" per the operator).
- Source repository: [`ICPSwap-Labs/icpswap-v3-service`](https://github.com/ICPSwap-Labs/icpswap-v3-service), fix commit [`f840997c9849e395dd135fa267b7ff53938840f3`](https://github.com/ICPSwap-Labs/icpswap-v3-service/commit/f840997c9849e395dd135fa267b7ff53938840f3).

## Fund flow

No transfer ids, canister ids or principals are published, and `tools/explorer.py` does not cover the Internet Computer, so OAK traced nothing. The one edge below rests on the operator's statement of the total.

```oak-flow
as_of: 2026-12-09T00:00Z
nodes:
  - {id: pools, chain: icp, role: vulnerable-contract, label: "ICPSwap SwapPool canisters (ids undisclosed)"}
  - {id: atk, chain: icp, role: unknown, label: "Attacker principal (undisclosed)"}
edges:
  - {from: pools, to: atk, asset: ICP, amount: 6000, time: 2026-12-02T00:00:00Z, technique: T9.016, verified: source, source: icpswap2026}
```

The edge amount is a floor ("slightly over 6,000 ICP"), the time is the date only, and the recipient is not confirmed by the source; the node is a placeholder. Later hops are undisclosed.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/ICPSwap/status/2128773512446017705>; <https://github.com/ICPSwap-Labs/icpswap-v3-service/commit/f840997c9849e395dd135fa267b7ff53938840f3>
- **Source type:** operator
- **Confidence:** corroborated
- **Evidence:** The operator's post states an exploit and links the fix commit as "the corresponding code changes". The commit's code comment says, in relayed form, that `_executeSwap` debits the caller's input only when the output is above zero, so committing a zero-output swap moves price, tick and fee growth without charging anyone. These are two operator artifacts, not independent sources. The post does not itself say that this exact bug was the one exploited. OAK read the diff but did not run it, and has no transaction. How a free price move was converted into 6,000 ICP is undisclosed, so the full attack path is not confirmed.

## Public references

- `[icpswap2026]` — ICPSwap (X), "ICPSwap Security Incident Update & Next Steps" (2026-12-04): <https://x.com/ICPSwap/status/2128773512446017705>
- `[icpswapfix2026]` — ICPSwap-Labs, commit "fix: reject zero-output swaps and default pools to withdraw-only" (2026-12-02): <https://github.com/ICPSwap-Labs/icpswap-v3-service/commit/f840997c9849e395dd135fa267b7ff53938840f3>
