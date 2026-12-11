# Astroport — a deposit into a concentrated-liquidity pool could record a price 300,000 times too high, which a quiet pool absorbed into its oracle an hour later, and the attacker then traded against the mispriced pool — Astroport PCL pools / Terra — 2026-12-08

**Loss:** **~\$6,850** by the operator's rounded figure ("Liquidity providers in those two pools lost about \$6,850 in total"). The post-mortem puts it at **260,286 LUNA (≈ \$6,854)** across LUNA/arbLUNA and ampLUNA/arbLUNA: 240,618 LUNA (≈ \$6,336) taken by the attacker, 18,510 LUNA (≈ \$487) taken by other addresses arbitraging the broken pools, and 1,158 LUNA (≈ \$30) in maker fees. The attacker's realised proceeds were **5,174.86 USDC** net. Not recovered as of the sources: the post-mortem says the reset of the two pools "doesn't return the value the attack took". Astroport: "Affected LPs will be compensated", funded by LUNA buybacks of the upcoming native ASTRO on Terra, based on a snapshot.

**OAK Techniques observed:** **OAK-T9.001** (Oracle Price Manipulation — *primary, operator-stated*. In Astroport's concentrated-liquidity (PCL) pools, a deposit recorded a `last_price` computed from the leftovers of the deposit against a perfectly balanced one. For a nearly balanced deposit that ratio is whatever the depositor tunes it to; the attacker got 971,424 recorded against a real price of about 3.10. The pool's oracle, an exponential moving average of `last_price`, took the value without bounds at the next action, and each swap then ran another repeg step that moved `price_scale` 10% of the way toward the oracle. See [`techniques/T9.001-oracle-price-manipulation.md`](../techniques/T9.001-oracle-price-manipulation.md)). The price was planted in the pool's own state, not on an outside venue; no closer sub-technique exists, so T9.001 is used for the oracle-side flaw. **OAK-T9.002** (Flash-Loan-Enabled Exploit — *secondary, closest fit*: the extraction ran with about 115,000 LUNA of capital obtained from a public flash mint of 2,975 SOLID with no collateral, repaid in the same transaction. It is a flash mint, not a flash loan; the control (same-transaction capital) is the same). See [`techniques/T9.002-flash-loan-enabled-exploit.md`](../techniques/T9.002-flash-loan-enabled-exploit.md).

**Attribution:** **unattributed** (the post-mortem names the attacker's wallet [`terra1a7q0rfxacpv5w3gsnda25uxfhgm7wf30lt5y8m`](https://chainsco.pe/terra2/address/terra1a7q0rfxacpv5w3gsnda25uxfhgm7wf30lt5y8m) but gives no identity or link to any known actor).

**Key teaching point:** **A pool's price oracle must never take its input from a value the caller can tune; record the pool's own marginal price from its balances and cap what the oracle will accept.** Astroport's fix does both: `last_price` is now the fee-free marginal price of the curve at its new balances, and the value blended into the oracle is capped at twice the price scale. The flaw sat in every PCL release since 1.0.0 and only quiet pools were exploitable, so a pool that nobody exploited was protected by trading activity, not by design.

## Summary

On 2026-12-08 an attacker planted an arbitrary `last_price` in two quiet Astroport PCL pools on Terra, LUNA/arbLUNA and ampLUNA/arbLUNA, by depositing and withdrawing in one transaction. Nobody acted on either pool for the next hour, so the first action, the attacker's own swap, blended the planted price into the oracle in one jump. Using capital from a flash mint, the attacker bought arbLUNA, walked each pool's `price_scale` up with a series of tiny swaps, and sold back into the re-centred pools. Astroport published the account on X on 2026-12-09 with a link to a full technical post-mortem. A third, much larger pool (LUNA/ampLUNA) was also targeted three times but was protected because an arbitrage trade replaced the planted price in the same block each time. All 166 PCL pools on Terra were upgraded on 2026-12-09.

## Timeline (UTC)

**Flaw** (in every PCL release since 1.0.0) → **Preparation** (funding, proxy) → **Plant** (price recorded) → **Take** (oracle absorbed, pools re-centred, traded) → **Money** (cash-out) → **Response** (fix and reset). Times are from the Astroport post-mortem, which reads them from on-chain data.

| When | What happened | OAK |
|---|---|---|
| Since PCL 1.0.0 (release date undisclosed) | `update_price` recorded `last_price` from the leftovers of a deposit against a balanced one and from a swap's average execution price; the oracle accepted any value; the repeg profit check measured profit at the new price scale. | **T9.001** |
| 2026-12-07 (time undisclosed) | The attacker's wallet received 211.67 LUNA from `terra1u3nwanzplnw0amhwyqn5e8gzudfmlumcx33gkh`, sent 2 LUNA to `terra1gfpldmt9aztlt6rz8lvm5d5y5au9andjpzzqp4` and received 2,224.34 USDC back from it. | — |
| 2026-12-08 (time undisclosed) | The wallet received 309.74 USDC over IBC. The attacker deployed a `cw1-whitelist` proxy contract (labelled `capa-cw1-proxy`) with Capapult's public flash-mint contract as co-admin. | T9.002 |
| 2026-12-08 14:15:07, tx [`16FCD657D6B29161815F864942E4774839B3AA2BBF6DA24006B1AA6511D5DCE2`](https://chainsco.pe/terra2/tx/16FCD657D6B29161815F864942E4774839B3AA2BBF6DA24006B1AA6511D5DCE2) | In one transaction the attacker deposited into and withdrew from three pools. LUNA/arbLUNA recorded `last_price` 971,424 (≈ 313,000× real); ampLUNA/arbLUNA recorded 466,226 (≈ 367,000×). In LUNA/ampLUNA the plant was overwritten in the same block by an arbitrage contract. | **T9.001** |
| 2026-12-08 14:15 to 15:16 | Nobody acted on either target pool for 3,674 seconds, so the planted price waited in `last_price`. | **T9.001** |
| 2026-12-08 15:16:21, tx [`9785BA2E4E106A5444E5CAC47100434F687389A82570E78A0D2DC709AF8FF35D`](https://chainsco.pe/terra2/tx/9785BA2E4E106A5444E5CAC47100434F687389A82570E78A0D2DC709AF8FF35D) | With about 115,000 LUNA from the flash mint, the attacker bought arbLUNA in LUNA/arbLUNA; that swap blended the planted price into the oracle (≈ 957,489). Six tiny swaps each ran another repeg step, moving the price scale to about 499,526. The attacker sold back for 255,178.49 LUNA. The same pattern ran over 31 swaps in ampLUNA/arbLUNA, taking its price scale to 442,006. | **T9.001**, T9.002 |
| 2026-12-08 15:16 to 16:16 | Further rounds: a second and third flash-mint round (txs in the post-mortem) cycled USDC through LUNA/USDC and returned less than they used; more deposits and withdrawals at 15:32:30 and 16:10:23 planted prices in LUNA/ampLUNA again and were erased within their block by the same arbitrage contract. | T9.001 |
| 2026-12-08 16:48:10, tx [`5F7488802B5783C035F37EDF2BACB99157635E29AE18DA20C96411F49334C6AE`](https://chainsco.pe/terra2/tx/5F7488802B5783C035F37EDF2BACB99157635E29AE18DA20C96411F49334C6AE) | The attacker redeemed 41,867.20 arbLUNA for 125,706.42 LUNA and swapped to USDC. | — |
| 2026-12-08 16:52:35 and 16:52:42 | 7,708.93 USDC ([`4E69873A2BA9D5ADDBB1BA04F21847CCDE7D0EEE96EC21EC45239BB373D55DF1`](https://chainsco.pe/terra2/tx/4E69873A2BA9D5ADDBB1BA04F21847CCDE7D0EEE96EC21EC45239BB373D55DF1)) and 9.95 LUNA ([`02AF9229ED91F36B0A80C3424058C031448037D4A249C13F1670D799C0676307`](https://chainsco.pe/terra2/tx/02AF9229ED91F36B0A80C3424058C031448037D4A249C13F1670D799C0676307)) went to `terra1gfpldmt9aztlt6rz8lvm5d5y5au9andjpzzqp4`, the address that had sent the wallet USDC on 2026-12-07. What that address is: undisclosed. | — |
| 2026-12-08 18:37 and 18:51 | The price scales stopped moving, at 165.4 (LUNA/arbLUNA) and 3.0 (ampLUNA/arbLUNA). Until the upgrade other addresses arbitraged the pools and took 18,510 LUNA. | — |
| 2026-12-08 22:02 | Fix merged ([astroport-core#505](https://github.com/astroport-fi/astroport-core/pull/505), PCL 1.2.18); code 4101 uploaded at 22:03. | response |
| 2026-12-09 08:09 to 08:10 | Contributors DAO proposals A14 (tx [`C831DABD3DA7FE03471D62E082819415A352B369B7223399A3CF12E88F89EBDF`](https://chainsco.pe/terra2/tx/C831DABD3DA7FE03471D62E082819415A352B369B7223399A3CF12E88F89EBDF), 75 pools including both damaged ones) and A15 (tx [`84460C72949D594465640D357F5004DBD1226308D6C25EF3330026AA3723EB56`](https://chainsco.pe/terra2/tx/84460C72949D594465640D357F5004DBD1226308D6C25EF3330026AA3723EB56), remaining 91) migrated all 166 PCL pools. | response |
| 2026-12-09 10:37 | Astroport published the account and compensation plan on X, and the post-mortem. | response |
| 2026-12-09 10:45 | A16 (tx [`F04E94CC1C62D1486A2326636189D39A97ECF71E6ADE4B29822960B457017751`](https://chainsco.pe/terra2/tx/F04E94CC1C62D1486A2326636189D39A97ECF71E6ADE4B29822960B457017751)) reset both damaged pools to market prices. | response |

Key addresses:

- Attacker wallet — [`terra1a7q0rfxacpv5w3gsnda25uxfhgm7wf30lt5y8m`](https://chainsco.pe/terra2/address/terra1a7q0rfxacpv5w3gsnda25uxfhgm7wf30lt5y8m)
- Attacker proxy contract (`capa-cw1-proxy`, code 80) — [`terra1xj7yq3tm20j37f0d2uzqdaku6jq64mly039gew0sjy7dfwjt8gvss2nlj2`](https://chainsco.pe/terra2/address/terra1xj7yq3tm20j37f0d2uzqdaku6jq64mly039gew0sjy7dfwjt8gvss2nlj2)
- Capapult flash-mint contract (public; co-admin of the proxy) — [`terra1h4cknjl5k0aysdhv0h4eqcaka620g8h69k8h0pjjccxvf9esfhws3cyqnc`](https://chainsco.pe/terra2/address/terra1h4cknjl5k0aysdhv0h4eqcaka620g8h69k8h0pjjccxvf9esfhws3cyqnc)
- Sender of the wallet's first LUNA (2026-12-07) — [`terra1u3nwanzplnw0amhwyqn5e8gzudfmlumcx33gkh`](https://chainsco.pe/terra2/address/terra1u3nwanzplnw0amhwyqn5e8gzudfmlumcx33gkh)
- Counterparty that sent 2,224.34 USDC and received 7,708.93 USDC — [`terra1gfpldmt9aztlt6rz8lvm5d5y5au9andjpzzqp4`](https://chainsco.pe/terra2/address/terra1gfpldmt9aztlt6rz8lvm5d5y5au9andjpzzqp4)
- Arbitrage contract that erased the plants in LUNA/ampLUNA — [`terra1e2zpdpfjh32cy0glm0l2djr78xe53pphljgj3psag2h4ypleejjqqecyus`](https://chainsco.pe/terra2/address/terra1e2zpdpfjh32cy0glm0l2djr78xe53pphljgj3psag2h4ypleejjqqecyus)
- LUNA/arbLUNA and ampLUNA/arbLUNA pool contracts — undisclosed (not given in the post-mortem text read)

## Fund flow

Amounts for the two pools are in LUNA-equivalent at pre-attack redemption rates, as the post-mortem states them. Taken from the post-mortem (`verified: source`); OAK has not traced Terra transactions itself.

```oak-flow
as_of: 2026-12-11T00:00Z
nodes:
  - {id: pla, chain: terra, role: vulnerable-contract, label: "LUNA/arbLUNA PCL pool (address undisclosed)"}
  - {id: plb, chain: terra, role: vulnerable-contract, label: "ampLUNA/arbLUNA PCL pool (address undisclosed)"}
  - {id: cap, chain: terra, address: terra1h4cknjl5k0aysdhv0h4eqcaka620g8h69k8h0pjjccxvf9esfhws3cyqnc, role: lending, label: "Capapult flash-mint contract"}
  - {id: prx, chain: terra, address: terra1xj7yq3tm20j37f0d2uzqdaku6jq64mly039gew0sjy7dfwjt8gvss2nlj2, role: attack-contract, label: "capa-cw1-proxy"}
  - {id: atk, chain: terra, address: terra1a7q0rfxacpv5w3gsnda25uxfhgm7wf30lt5y8m, role: attacker-eoa, label: "Attacker wallet"}
  - {id: gfp, chain: terra, address: terra1gfpldmt9aztlt6rz8lvm5d5y5au9andjpzzqp4, role: unknown, label: "Counterparty, funded and received from the wallet"}
edges:
  - {from: gfp, to: atk, asset: USDC, amount: 2224.34, time: 2026-12-07T00:00:00Z, verified: source, source: astroportpm2026}
  - {from: cap, to: prx, asset: SOLID, amount: 2975, tx: 9785BA2E4E106A5444E5CAC47100434F687389A82570E78A0D2DC709AF8FF35D, time: 2026-12-08T15:16:21Z, technique: T9.002, verified: source, source: astroportpm2026}
  - {from: pla, to: atk, asset: LUNA-equivalent, amount: 139816, tx: 9785BA2E4E106A5444E5CAC47100434F687389A82570E78A0D2DC709AF8FF35D, time: 2026-12-08T15:16:21Z, technique: T9.001, verified: source, source: astroportpm2026}
  - {from: plb, to: atk, asset: LUNA-equivalent, amount: 103015, tx: 9785BA2E4E106A5444E5CAC47100434F687389A82570E78A0D2DC709AF8FF35D, time: 2026-12-08T15:16:21Z, technique: T9.001, verified: source, source: astroportpm2026}
  - {from: prx, to: atk, asset: USDC, amount: 6217.80, tx: F04AEF2A9CE96D8CC5FB03805C46566371C4D590EE7828303FC91875CB01E45D, time: 2026-12-08T15:16:21Z, verified: source, source: astroportpm2026}
  - {from: atk, to: gfp, asset: USDC, amount: 7708.93, tx: 4E69873A2BA9D5ADDBB1BA04F21847CCDE7D0EEE96EC21EC45239BB373D55DF1, time: 2026-12-08T16:52:35Z, verified: source, source: astroportpm2026}
  - {from: atk, to: gfp, asset: LUNA, amount: 9.95, tx: 02AF9229ED91F36B0A80C3424058C031448037D4A249C13F1670D799C0676307, time: 2026-12-08T16:52:42Z, verified: source, source: astroportpm2026}
```

The 139,816 and 103,015 figures are what the post-mortem attributes to the attacker in the extraction transaction; its 240,618 LUNA total is net of the attacker's own deposit rounds, so the two edges do not sum to it. The 6,217.80 USDC transfer is dated only by its place after the extraction in the post-mortem and carries the extraction's time as an upper bound. The 2,224.34 USDC inflow has no transaction or time in the post-mortem; 2026-12-07 is the date it gives. The attacker's realised proceeds are 7,708.93 USDC sent out minus 2,224.34 and 309.74 USDC received, which is **5,174.86 USDC**. The counterparty's onward movements are undisclosed. The wallet and proxy ended with nothing but dust and 2 to 3 leftover LP tokens in each of three pools.

## Root-cause evidence

- **Technique:** OAK-T9.001
- **Source:** <https://github.com/astroport-fi/post-mortems/blob/main/2026-12-08-terra-pcl-oracle/README.md>; <https://x.com/astroport_fi/status/2130612801957999075>; <https://x.com/astroport_fi/status/2130612813722988779>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** The operator published a detailed technical post-mortem naming the code path (`update_price` in `contracts/pair_concentrated/src/state.rs`), the arithmetic of the plant with a worked example, every transaction, the fix and scripts that reproduce the figures from archive-node data. OAK has read it but not re-run the scripts or queried Terra itself. Not established: who the attacker is, what the counterparty address `terra1gfpldmt9aztlt6rz8lvm5d5y5au9andjpzzqp4` is, the pool contract addresses, and the exact funding path of the first LUNA. A second independent source is not cited here.

## Public references

- `[astroportx2026]` — Astroport (X), incident announcement (2026-12-09): <https://x.com/astroport_fi/status/2130612790134292860>
- `[astroportx22026]` — Astroport (X), thread 2/8, the bug: <https://x.com/astroport_fi/status/2130612801957999075>
- `[astroportx32026]` — Astroport (X), thread 3/8, plant then wait an hour: <https://x.com/astroport_fi/status/2130612813722988779>
- `[astroportx52026]` — Astroport (X), thread 5/8, the fix and the upgrade of 166 pools: <https://x.com/astroport_fi/status/2130612836951052354>
- `[astroportx62026]` — Astroport (X), thread 6/8, compensation: <https://x.com/astroport_fi/status/2130612848699338999>
- `[astroportpm2026]` — Astroport Protocol Foundation, "Price-oracle manipulation attack", post-mortem of the 2026-12-08 attack on two Terra PCL pools (2026-12-09): <https://github.com/astroport-fi/post-mortems/blob/main/2026-12-08-terra-pcl-oracle/README.md>
- Related, different incident: [`examples/2026-09-neutron-governance-proposal-contract-admin-takeover-astroport-drop.md`](2026-09-neutron-governance-proposal-contract-admin-takeover-astroport-drop.md) (Neutron governance, same ecosystem).
