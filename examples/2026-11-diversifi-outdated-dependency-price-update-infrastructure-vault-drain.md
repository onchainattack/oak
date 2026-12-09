# DiversiFi — an outdated third-party dependency gave unauthorised access to the off-chain infrastructure that updates vault prices, and certain vaults were drained — DiversiFi / Solana — 2026-11-27

**Loss:** **about \$353,000** from certain vaults, per [SlowMist Hacked](https://hacked.slowmist.io/?page=2) (entry dated 2026-11-27, read by OAK on 2026-12-09: "draining approximately \$353,000 from certain vaults"; the same entry says the team offered a 40% bounty for return of funds). SlowMist cites the DiversiFi thread for it; the operator update OAK could read gives no amount ("the affected vaults", a "recovery plan for the affected vaults and their holders"), so the figure and the bounty are relayed, not read in the operator's own words. Asset list and vault list undisclosed.

**OAK Techniques observed:** **OAK-T11.013** (Legacy-Version Maintenance Attack Surface — *primary, operator-stated cause, weak fit*). The operator says "an outdated third-party dependency allowed unauthorized access to off-chain infrastructure used for price updates." The component was running a version that the operator later replaced ("The issue has been fixed"), which is the T11.013 shape of a superseded component left running, here an off-chain library rather than a deprecated contract. See [`techniques/T11.013-legacy-version-maintenance-attack-surface.md`](../techniques/T11.013-legacy-version-maintenance-attack-surface.md). OAK maps **no** price-manipulation Technique (T9.001) and no key-compromise Technique (T11.014): the operator does not say what the attacker did with the access, whether a signing key was taken, or how the vaults were emptied.

**Attribution:** **unattributed.** No source names an actor, an address or a method.

**Key teaching point:** **An off-chain service that is allowed to move vault prices is part of the vault's trust boundary, so its dependencies need the same patch and review discipline as the on-chain program.** The operator's own words place the entry in an outdated dependency of the price-update path, not in the on-chain code. A scheduled dependency audit of that service, and an on-chain bound on how far one update may move a vault's price, are the controls this statement points at. OAK cannot say whether the second existed.

## Summary

On 2026-11-27 DiversiFi, a Solana protocol offering on-chain baskets and portfolios, disclosed an incident affecting certain vaults and paused the protocol. In an update posted at 20:54 UTC the same day, the operator said it had confirmed the cause: an outdated third-party dependency allowed unauthorized access to off-chain infrastructure used for price updates, and the issue had been fixed. It said it had reported the incident to law enforcement, was finalising a recovery plan for the affected vaults and their holders, and kept the protocol paused. It warned holders that it would never DM them or ask them to connect a wallet to a claim link. The thread ends with a closing graphic that carries a scam warning (text read from the image, paraphrased) The update is the only source OAK read; the incident-opening post, any loss figure, any bounty offer and any on-chain identifiers are not in it.

## Timeline (UTC)

Stages: **Flaw** (the outdated dependency), **Take** (unauthorised access, then vault drain), **Money** (undisclosed), **Response**. The only timestamp is that of the operator's update; the earlier events are undated in the source.

| When | What happened | OAK |
|---|---|---|
| Before 2026-11-27 (undisclosed) | A third-party dependency of the off-chain infrastructure used for price updates was outdated. Which dependency, which version and for how long is undisclosed. | **T11.013** |
| 2026-11-27 (time undisclosed) | Preparation by the attacker: undisclosed. | — |
| 2026-11-27 (time undisclosed) | Unauthorized access to the price-update infrastructure, then certain vaults affected. What the access allowed (price writes, key use, other) and the transactions are undisclosed. | **T11.013** |
| 2026-11-27 (undisclosed) | Where the funds went: undisclosed. No attacker address or transaction is in the source. | — |
| 2026-11-27 20:54 UTC ([post](https://x.com/useDiversiFi/status/2126419522064437475)) | Operator update: cause confirmed, issue fixed, incident reported to law enforcement, recovery plan for affected vaults being finalised, protocol still paused, scam warning. | response |

Key addresses: none published in the source. DiversiFi's vault program IDs and the attacker's addresses are undisclosed.

## Fund flow

OAK could not trace the money: no transaction, vault or attacker address is in the source, so no edge is `verified: oak`. The single edge below only records the operator's statement.

```oak-flow
as_of: 2026-12-09T00:00Z
nodes:
  - {id: vaults, chain: solana, role: victim, label: "Affected DiversiFi vaults (addresses undisclosed)"}
  - {id: atk, chain: solana, role: unknown, label: "Recipient undisclosed"}
edges:
  - {from: vaults, to: atk, asset: undisclosed, verified: source, source: diversifi2026update, technique: T11.013}
```

## Root-cause evidence

- **Technique:** OAK-T11.013
- **Source:** <https://x.com/useDiversiFi/status/2126419522064437475>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** Confirmed only at the level the operator states: one same-day post, with no post-mortem, no dependency name and no on-chain evidence. The mapping to T11.013 is a weak fit and should be revisited when a post-mortem appears. The post says the cause is confirmed: an outdated third-party dependency allowed unauthorized access to off-chain infrastructure used for price updates, and the issue is fixed. Unknown: the dependency, the vulnerability, what the attacker did with the access, the loss, the attacker's addresses, and whether any bounty or return occurred. OAK could not read the thread's earlier posts (the fxtwitter thread endpoint returned only this post and its image; the timeline endpoint was rate-limited) and found no news or forensic-firm coverage.

## Public references

- `[diversifi2026update]` — DiversiFi (@useDiversiFi), "Update on today's incident" (2026-11-27): <https://x.com/useDiversiFi/status/2126419522064437475>
- `[slowmist2026diversifi]` — SlowMist Hacked, DiversiFi entry (2026-11-27; read 2026-12-09): <https://hacked.slowmist.io/?page=2>
- `[diversifi2026end]` — DiversiFi (@useDiversiFi), closing graphic of the same thread (2026-11-27): <https://x.com/useDiversiFi/status/2126419524945576206>
