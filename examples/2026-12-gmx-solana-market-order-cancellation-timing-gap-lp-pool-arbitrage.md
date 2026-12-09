# GMX Solana — market orders could be cancelled after the price was set, so 105 addresses took a risk-free arbitrage out of the liquidity pools — GMX / Solana — 2026-12-05

**Loss:** **\$420,067.30 net** (\$832,735.96 gross loss to the affected liquidity pools, less \$412,668.66 in trading fees collected), per GMX ([`gmxreport2026`]). Markets: BTC/USD, ETH/USD and SOL/USD. Compensation: the Treasury's 99% share of the relevant fees, 408,541.97 USDC, was redistributed to the affected pools; GT rewards earned by the attackers were frozen, and an equal amount of GT will be airdropped to affected LPs ([`gmxreport2026`]).

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *primary, operator-stated; mechanism detail undisclosed*. GMX describes "abnormal arbitrage activity exploiting a timing gap between order execution and cancellation". OAK's reading, not stated by GMX: the callers were entitled to place and cancel orders, and the order lifecycle let a trader cancel a market order inside that gap, so the pools carried the losing side. The report gives no function names, so this mapping is OAK's reading of a one-sentence mechanism. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md)). No better-fitting Technique was found: T17.001 and T17.003 need an attacker-made spread or fake resting orders, which GMX does not describe.

**Attribution:** **unattributed** (GMX identified 105 attacker addresses and published none).

**Key teaching point:** **A market order should be uncancellable once it is submitted, or its price should be fixed only at execution time.** GMX's EVM deployments already could not cancel market orders before expiry and needed no change; Solana allowed cancellation, and that is the gap that was used.

## Summary

On 2026-12-05 and 2026-12-06 (UTC) GMX's Solana deployment saw abnormal arbitrage that exploited a timing gap between order execution and cancellation, causing losses to some liquidity pools. GMX identified 105 attacker addresses and the BTC/USD, ETH/USD and SOL/USD markets as affected. It paused those markets, disabled market-order cancellation, reopened them, and added execution safeguards for limit orders on Solana and all EVM deployments after finding a similar risk there. GMX states no private keys were compromised and no unauthorized asset transfers occurred ([`gmxreport2026`]). The report was posted on 2026-12-08 at 16:18 UTC (X post timestamp). No transaction hash, program address or attacker address has been published.

## Timeline (UTC)

Stages: **Flaw** (cancellable market orders on Solana), **Take** (arbitrage by 105 addresses), **Money** (pool losses, fees, GT rewards), **Response** (pause, cancellation disabled, safeguards, compensation). Times other than the report date are undisclosed; GMX gives only the two dates.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-05 (undisclosed) | Solana market orders could be cancelled; EVM market orders cannot be cancelled before they expire. Preparation by the attackers (funding, account setup) is undisclosed. | **T9.016** |
| 2026-12-05 to 2026-12-06 (exact times undisclosed) | 105 addresses ran arbitrage that exploited the gap between order execution and cancellation in the BTC/USD, ETH/USD and SOL/USD markets. Gross loss to the pools \$832,735.96, trading fees collected \$412,668.66, net \$420,067.30. Transactions undisclosed. | **T9.016** |
| 2026-12-05 to 2026-12-06 (undisclosed) | Proceeds: the attackers earned GT rewards, now frozen. Where any trading profit went is undisclosed; no unauthorized transfers occurred per GMX. | — |
| Undisclosed | Response: affected markets paused, then reopened once market-order cancellation was disabled. Temporary execution safeguards added for limit orders on Solana and all EVM deployments, so some new limit orders may not execute at once. | response |
| Undisclosed, before 2026-12-08 | Compensation: Treasury's 99% fee share, 408,541.97 USDC, redistributed to affected pools; attackers' GT rewards frozen, equal GT to be airdropped to affected LPs; GT sale proceeds for 2026-12-05 withheld. | response |
| 2026-12-08 16:18 | GMX publishes the incident report; planned work: faster keeper execution, contract upgrades to limit this arbitrage, better monitoring and incident response. | response |

Key addresses: none published. The 105 attacker addresses and the GMX Solana program and pool addresses are undisclosed.

## Fund flow

No address, transaction or destination has been published, so no edge can be traced by OAK. The block records the known endpoints without addresses and marks the loss as relayed from GMX.

```oak-flow
as_of: 2026-12-09T00:00Z
nodes:
  - {id: vic, chain: solana, role: victim, label: "GMX Solana BTC/USD, ETH/USD, SOL/USD liquidity pools (addresses undisclosed)"}
  - {id: atk, chain: solana, role: attacker-eoa, label: "105 attacker addresses (undisclosed)"}
edges:
  - {from: vic, to: atk, asset: "net pool loss after fees (USD)", amount: 420067.30, time: 2026-12-05T00:00:00Z, technique: T9.016, verified: source, source: gmxreport2026}
```

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/GMX_IO/status/2130336259910533240>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** Confirmed by the operator for the cancellation-timing gap and the figures; the exact code path and price mechanics are undisclosed, so the Technique mapping is OAK's inference. GMX says the abnormal arbitrage exploited "a timing gap between order execution and cancellation" and that disabling market-order cancellation, with the markets paused and reopened, was the fix on Solana. EVM market orders cannot be cancelled before expiry, so no market-order change was needed there. A similar risk through limit orders led to extra execution safeguards on Solana and all EVM deployments. No independent analysis (BlockSec, SlowMist, Rekt, news) was found. Unknown: the program instruction involved, how the attackers learned the favourable price, and whether the 105 addresses are one operator.

## Public references

- `[gmxreport2026]` — GMX team, "GMX Incident Report and Remediation Measures" (X article, 2026-12-08): <https://x.com/GMX_IO/status/2130336259910533240>
