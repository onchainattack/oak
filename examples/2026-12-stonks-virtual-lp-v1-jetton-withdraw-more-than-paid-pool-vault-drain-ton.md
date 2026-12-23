# sTONks — legacy Virtual LP v1 jetton contracts let a buyer withdraw far more tokens from the pool vault than they paid for, then sell them for TON — sTONks Virtual LP v1 / DeDust / TON — 2026-12-21

**Loss:** **undisclosed.** Neither sTONks nor SlowMist (as relayed to OAK) states a figure. sTONks says "the pools are being drained" and lists $MTONGA as one affected token; a full post-mortem with the list of affected tokens was announced but not found. No recovery reported; sTONks addressed the attacker in its post: "funds are traced. Contact us to arrange a return under a whitehat bounty."

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *primary, mechanism only partly disclosed*. sTONks says the flaw "lets an attacker withdraw far more tokens from the pool vault than they paid for and sell them back for TON". The contract's own accounting of what a buyer paid versus what it releases was wrong; the exact function and arithmetic are undisclosed. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md)). T11.013 (Legacy-Version Maintenance Attack Surface) was considered, because the exploited code is the operator's own superseded v1 and cannot be patched, but it is not declared: sources do not say the flaw was a missed maintenance fix, so the flaw is filed on the accounting mechanism alone.

**Attribution:** **unattributed** (no attacker address published in the sources OAK read).

**Key teaching point:** **Before a bonding-curve or virtual-liquidity token contract is deployed with ownership renounced, test that the tokens it releases for a buy can never exceed what the buyer's payment entitles them to, across repeated and partial buys and sells.** A renounced, immutable contract cannot be patched, so the only fix after the fact is migrating holders to a new contract. Here sTONks could only relaunch affected tokens on Virtual LP v2.

## Summary

At 07:37 UTC on 2026-12-21, according to sTONks, an attacker began exploiting old Virtual LP v1 jetton contracts, which are tokens launched with virtual liquidity on DeDust. sTONks says the flaw let the attacker withdraw far more tokens from the pool vault than they paid for and sell them back for TON, and that multiple pools were drained. SlowMist's alert, relayed to OAK in the task brief (post URL not retrieved), says the v1 contracts are immutable and that v2 and Seed LP are unaffected. sTONks posted its notice at 10:19 UTC. Contract code, the exact function, the affected-token list, addresses and the loss were not found.

## Timeline (UTC)

**Flaw** (v1 contract design), **Take** (repeated over-withdrawals and sales), **Money** (undisclosed), **Response** (sTONks notice). Times come from the sTONks post; its metadata gives the post time.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-21 (deployment dates undisclosed) | Virtual LP v1 jetton contracts are live. Ownership is renounced, so they cannot be patched (sTONks). The flaw lets a buyer take more tokens from the pool vault than paid for (sTONks); the function and arithmetic are undisclosed. | **T9.016** |
| Before 2026-12-21 07:37 (undisclosed) | Attacker preparation, funding and any attack contract are undisclosed. | — |
| 2026-12-21 07:37 | Exploitation begins on v1 jetton contracts, including $MTONGA (sTONks). The attacker withdraws more tokens than paid for and sells them for TON, draining multiple pools. Transaction hashes are undisclosed. | **T9.016** |
| After 2026-12-21 07:37 | Where the TON went is undisclosed. sTONks says "funds are traced" and offers a whitehat bounty. | — |
| 2026-12-21 10:19:42 | sTONks posts the incident notice: do not buy any Virtual LP v1 token, buys are failing, pools are being drained, v2 and Seed LP unaffected, a relaunch on Virtual LP v2 is planned, and a full post-mortem is coming. | response |

Key addresses: none published. The sTONks notice names no contract, token address, attacker wallet or transaction. View TON addresses once published on [tonviewer.com](https://tonviewer.com).

## Fund flow

No addresses or transactions were published, and OAK's explorer tool has no TON support, so the block records only that the loss came from the pools and went to an unknown party.

```oak-flow
as_of: 2026-12-23T00:00Z
nodes:
  - {id: pools, chain: ton, role: vulnerable-contract, label: "Virtual LP v1 pool vaults, incl. $MTONGA (addresses undisclosed)"}
  - {id: atk, chain: ton, role: unknown, label: "Attacker (address undisclosed)"}
edges:
  - {from: pools, to: atk, asset: TON, time: 2026-12-21T07:37:00Z, technique: T9.016, verified: source, source: stonks2026}
```

The edge carries no amount because none is published. Not traced: the exploit transactions, the attacker wallet, and any onward movement.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/stonksbots/status/2134956970633282033>
- **Source type:** operator
- **Confidence:** reported
- **Evidence:** The operator says the flaw lets an attacker withdraw far more tokens from the pool vault than they paid for and sell them back for TON, that the v1 contracts are immutable, and that Seed LP and Virtual LP v2 "run on different code". That fixes the class (accounting of tokens released against payment) but not the function, the arithmetic or the call sequence. SlowMist's alert, relayed in the task brief and not retrieved by OAK, repeats the same description. The operator's statement is a same-day first notice without a post-mortem, so the mechanism is held at `reported`, not `confirmed`. Undisclosed: affected contract addresses, exact flaw, transactions, loss, attacker address.

## Public references

- `[stonks2026]` — sTONks (X), "Security incident: Old Virtual LP v1 token contracts are compromised" (2026-12-21 10:19 UTC): <https://x.com/stonksbots/status/2134956970633282033>
- SlowMist alert on the same incident: relayed in the task brief, original post URL not retrieved.
