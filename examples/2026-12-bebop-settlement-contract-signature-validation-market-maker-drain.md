# Bebop — settlement contract accepted signatures it should have rejected, letting an attacker pull funds from two market makers — Bebop settlement contract / chain undisclosed — 2026-12-05

**Loss:** **~\$5.3M** from two market makers, of which **\$5.24M was frozen**, per the operator (Bebop X post, 2026-12-06: "Two market makers were affected for about \$5.3M, of which \$5.24M has been frozen."). The assets, the chain and the freezing party are undisclosed. Roughly \$60K (the difference of the two stated figures, OAK's arithmetic, not a published number) is the unfrozen part. No user funds were affected, per the operator.

**OAK Techniques observed:** **OAK-T9.004** (Access-Control Misconfiguration — *primary, provisional*). The operator says the attacker "exploited how Bebop's settlement contract validates signatures" and that the attack "could only target market makers". That places the flaw in the check that decides whether a counterparty signature authorises a settlement, which is the authorisation question T9.004 covers (the contract accepted a signer or message it should have rejected). The post does not say which check failed (for example a replay, a missing field in the signed digest, or a wrong signer). OAK therefore does not map the more specific T9.015 (degenerate-input verification bypass) or any other class. See [`techniques/T9.004-access-control-misconfiguration.md`](../techniques/T9.004-access-control-misconfiguration.md).

**Attribution:** **unattributed** (no attacker address, no analytics-firm attribution found).

**Key teaching point:** **Bind every market-maker signature to the exact maker, taker, token amounts, nonce and expiry it authorises, and have the settlement contract reject any digest that does not cover all of them.** The operator did not publish the exact flaw, so this is the general control for a signed-quote settlement design, not a claim about which field was missing. The operator's own account is that only market makers, who sign quotes and hold balances or approvals to the settlement contract, were exposed, and users were not.

## Summary

On 2026-12-05 an attacker exploited the way Bebop's settlement contract validates signatures. Bebop, an onchain trade execution venue, said on 2026-12-06 that the attack could only target market makers, that two market makers lost about \$5.3M, and that \$5.24M was frozen. It said it paused all services within 20 minutes of the first report and worked with the market makers and SEAL 911 (the Security Alliance emergency channel) through the day. Bebop Options was back online at the time of the post, with bopAMM and RFQA to follow. SlowMist's hack list repeats the operator's text and classes it as a smart-contract vulnerability. No post-mortem, attack transaction, chain or address was found in the sources OAK could reach.

## Timeline (UTC)

Stages: **Flaw** (signature validation in the settlement contract), **Take** (undisclosed), **Money** (frozen, mostly), **Response** (pause, freeze, partial restart). Only the date of the attack and the time of the operator post are public; the other times are undisclosed.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-05 (undisclosed since when) | Bebop's settlement contract validated signatures in a way an attacker could exploit. Exposure was limited to market makers; user wallets and approvals were not exposed, per the operator. Which check failed is undisclosed. | **T9.004** |
| Before 2026-12-05 (undisclosed) | Preparation: funding, contract deployment, any probing of the contract. Not published. | undisclosed |
| 2026-12-05 (time undisclosed) | Exploit of the settlement contract against two market makers, about \$5.3M in total. The transactions, chain and assets are not published. | **T9.004** |
| 2026-12-05 (undisclosed) | Where the funds went: \$5.24M "has been frozen" per the operator; who froze it, where, and the fate of the remainder are not published. | undisclosed |
| 2026-12-05 (undisclosed, "within 20 minutes of the first report") | Bebop paused all services and coordinated with market makers and SEAL 911. Time of the first report is undisclosed. | response |
| 2026-12-06 20:29:23 | Bebop's public statement: scope, loss, freeze. Bebop Options back online; bopAMM and RFQA to follow. | response |

Key addresses:

- Attacker: undisclosed.
- Settlement contract: undisclosed in the sources read (address and chain not published).
- Two affected market makers: undisclosed.

## Fund flow

```oak-flow
as_of: 2026-12-06T20:29Z
nodes:
  - {id: mms, chain: undisclosed, role: victim-hot-wallet, label: "Two market makers (addresses and chain undisclosed)"}
  - {id: atk, chain: undisclosed, role: unknown, label: "Attacker (undisclosed)"}
edges:
  - {from: mms, to: atk, asset: USD-equivalent, amount: 5300000, time: 2026-12-05T00:00:00Z, technique: T9.004, verified: source, source: bebop2026}
```

Both amounts are the operator's rounded USD figures ("about \$5.3M", "\$5.24M has been frozen"). The dates are placeholders (the day of the attack); times, assets, chain, transactions and the identity of the freezing party are undisclosed. Of the \$5.3M, \$5.24M is frozen per the operator; where it was frozen (at the attacker, in transit, by an issuer or by an exchange) is undisclosed, so OAK draws no edge for it. OAK did not trace anything on-chain because no transaction was found.

## Root-cause evidence

- **Technique:** OAK-T9.004
- **Source:** <https://x.com/bebop_dex/status/2129674584764891244>; <https://hacked.slowmist.io/>
- **Source type:** operator
- **Confidence:** reported
- **Evidence:** The operator states that the attacker "exploited how Bebop's settlement contract validates signatures" and that the attack "could only target market makers". That fixes the area of the flaw, but not the specific check, the chain or the transaction. SlowMist's entry repeats the operator's wording and is not independent. No post-mortem or forensic analysis was found, so the Technique mapping is provisional and the confidence stays at reported until a post-mortem names the failed check.

## Public references

- `[bebop2026]` — Bebop (X), incident statement (2026-12-06): <https://x.com/bebop_dex/status/2129674584764891244>
- `[slowmist2026bebop]` — SlowMist, Hacked list entry for Bebop (2026-12-05): <https://hacked.slowmist.io/>
