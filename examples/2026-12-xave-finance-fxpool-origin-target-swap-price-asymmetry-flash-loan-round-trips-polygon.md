# Xave Finance — FX pools quoted the same trade differently on the buy and sell paths, so flash-loaned round trips paid out the spread — Xave Finance FXPools / Polygon — 2026-12-07

**Loss:** **~\$49.5K across two pools in two transactions**: ~\$16,978.26 from the HLP-tagPHP-USDC pool (per SlowMist) and ~\$32,476 (32,476.193011 USDC.e on OAK's trace; "\$32,476" per DefimonAlerts) from the XSGD:USDC FXPool. The sum is OAK's, not a figure any source published. No recovery, freeze or return has been reported. No operator statement was found.

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *primary*, per SlowMist for the PHP pool). On the PHP pool, `originSwap` and `targetSwap` priced the same 2,000,000 PHP at different USDC amounts, with no bid/ask consistency check, so every buy-then-sell round trip returned more USDC than it cost. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md). **OAK-T9.002** (Flash-Loan-Enabled Exploit — both transactions borrowed USDC.e from the Balancer Vault to fund the round trips, traced by OAK). **OAK-T9.001** (Oracle Price Manipulation) is *not* applied: SlowMist says prices came from pool instant balances, and Defimon calls the XSGD case "Oracle/Invariant Manipulation", but neither shows an external price being moved.

**Attribution:** **unattributed**. SlowMist names [`0x2323cd8e8fd329374e79299d69fe76fc62ccff9d`](https://polygonscan.com/address/0x2323cd8e8fd329374e79299d69fe76fc62ccff9d) as attacker for the PHP pool and DefimonAlerts names [`0x10cFF32d2BA1Aaf35BBa335038cD6E04d9eBaA3d`](https://polygonscan.com/address/0x10cFF32d2BA1Aaf35BBa335038cD6E04d9eBaA3d) for the XSGD pool. No source links the two or names a person. Whether they are one operator is undisclosed.

**Key teaching point:** **A pool that quotes a buy and a sell must be tested so that buy-then-sell never returns more than was put in.** A one-line invariant test (round trip on any size returns at most the input, fees included), or a per-transaction cap on net outflow, would have stopped both drains at the first loop. Both pools lost money to repetition of one small error, not to a single large trade.

## Summary

On 2026-12-07, two Xave Finance pools on Polygon were drained by flash-loan-funded round trips through `originSwap` and `targetSwap`. SlowMist reported the PHP pool drain on 2026-12-08 07:21 UTC and DefimonAlerts reported the XSGD:USDC pool drain at 07:41 UTC the same day. SlowMist says the PHP pool's two swap paths used non-inverse curves: `originSwap` paid at the oracle parity ceiling while `targetSwap` charged about 92.9% of parity, and the round trip was repeated 20 times. DefimonAlerts describes the XSGD case as hundreds of `originSwap`/`targetSwap` round trips netting zero XSGD but extracting USDC each time. Whether the same code defect explains the XSGD pool is not stated by any source; OAK only confirms the same pattern of repeated swaps in one flash-loan transaction. The root cause for the XSGD pool is therefore `reported` from one source, and no Xave statement was found.

## Timeline (UTC)

**Flaw**, **Take (XSGD pool)**, **Take (PHP pool)**, **Money**, **Response**. Times are block times from OAK's reads of the two transactions on a public Polygon RPC.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-07 (deployment date undisclosed) | Both FX pools were live with swap functions that could be round-tripped for profit. For the PHP pool, SlowMist says `originSwap` (selector `0x0b2583c8`) paid 31,186.54 USDC for 2,000,000 PHP while `targetSwap` (selector `0x72b4129a`) charged 28,973.01 USDC for the same amount, with no bid/ask consistency check. The XSGD pool's flawed step is undisclosed. | **T9.016** |
| 2026-12-07 18:53:11 | XSGD:USDC pool: [`0xcf5a82bbdb34b732d1fbd5f4944e211da73992eaf5346c0bd2516d3cf12cff19`](https://polygonscan.com/tx/0xcf5a82bbdb34b732d1fbd5f4944e211da73992eaf5346c0bd2516d3cf12cff19). The attacker EOA called contract `0x91cf3803740fb8bb745f6d823773f8edb3b0d73b`, which borrowed 25,000 USDC.e from the Balancer Vault, ran repeated swaps against pool `0x8123c64d6607412c7ac9e880f12245ef22558b14` (343 token transfers in the transaction), repaid the loan and sent 32,476.193011 USDC.e to the EOA. Traced by OAK. | **T9.002**, **T9.016** |
| 2026-12-07 19:06:44 | PHP pool: [`0x815a363ba0bf95cbce1634dd5b7e611e26696d2b6ed5ba92d19e2bde8c79d116`](https://polygonscan.com/tx/0x815a363ba0bf95cbce1634dd5b7e611e26696d2b6ed5ba92d19e2bde8c79d116). A contract created in the transaction took 300,000 USDC.e from the Balancer Vault, round-tripped 2,000,000 PHP at a time against pool `0x6156f030b877344470bac075a708d7e27602cc17` (83 token transfers), repaid the loan and sent 16,979.541156 USDC.e to `0x0a55543d19a8bc66b72c669d355930ed37e4b26e`. Traced by OAK. | **T9.002**, **T9.016** |
| 2026-12-07 19:15:45 | The 16,979.541156 USDC.e moved on in one transfer to [`0x4cd00e387622c35bddb9b4c962c136462338bc31`](https://polygonscan.com/address/0x4cd00e387622c35bddb9b4c962c136462338bc31), tx [`0x65c83550868ef61ddafea6961c2cfd46bbaf1f91339e75d591250291c1b8304c`](https://polygonscan.com/tx/0x65c83550868ef61ddafea6961c2cfd46bbaf1f91339e75d591250291c1b8304c). What the destination is, and what happened after, is undisclosed. The XSGD proceeds' onward path was not traced (the public RPC query timed out). | — |
| 2026-12-08 07:21 and 07:41 | SlowMist and DefimonAlerts publish alerts. | response |
| As of 2026-12-09 | No Xave Finance statement, pause, post-mortem or recovery found. | response |

Key addresses:

- Attacker EOA, PHP pool (per SlowMist) — [`0x2323cd8e8fd329374e79299d69fe76fc62ccff9d`](https://polygonscan.com/address/0x2323cd8e8fd329374e79299d69fe76fc62ccff9d)
- Attack contract, PHP pool (created in the transaction) — [`0xbe4edb44ba34b84f256c76e8b65b1c74649c72d0`](https://polygonscan.com/address/0xbe4edb44ba34b84f256c76e8b65b1c74649c72d0)
- Proceeds receiver, PHP pool — [`0x0a55543d19a8bc66b72c669d355930ed37e4b26e`](https://polygonscan.com/address/0x0a55543d19a8bc66b72c669d355930ed37e4b26e)
- Onward destination, PHP proceeds — [`0x4cd00e387622c35bddb9b4c962c136462338bc31`](https://polygonscan.com/address/0x4cd00e387622c35bddb9b4c962c136462338bc31)
- Victim pool, HLP-tagPHP-USDC — [`0x6156f030b877344470bac075a708d7e27602cc17`](https://polygonscan.com/address/0x6156f030b877344470bac075a708d7e27602cc17)
- Attacker EOA, XSGD pool (per DefimonAlerts) — [`0x10cFF32d2BA1Aaf35BBa335038cD6E04d9eBaA3d`](https://polygonscan.com/address/0x10cFF32d2BA1Aaf35BBa335038cD6E04d9eBaA3d)
- Attack contract, XSGD pool (per DefimonAlerts) — [`0x91cf3803740fb8bb745f6d823773f8edb3b0d73b`](https://polygonscan.com/address/0x91cf3803740fb8bb745f6d823773f8edb3b0d73b)
- Flash-loan receiver inside the XSGD transaction — [`0x3f3ef0b59627b7080deaf69b9f0e62e7a11b0670`](https://polygonscan.com/address/0x3f3ef0b59627b7080deaf69b9f0e62e7a11b0670)
- Victim pool, XSGD:USDC — [`0x8123c64d6607412c7ac9e880f12245ef22558b14`](https://polygonscan.com/address/0x8123c64d6607412c7ac9e880f12245ef22558b14) (unverified, per DefimonAlerts)
- Flash-loan source, Balancer Vault — [`0xba12222222228d8ba445958a75a0704d566bf2c8`](https://polygonscan.com/address/0xba12222222228d8ba445958a75a0704d566bf2c8)

## Fund flow

Flash-loan legs and the pool-to-attacker proceeds are traced by OAK from the two transactions. Gross per-loop pool flows are not listed; only the net proceeds are. The XSGD proceeds' onward path and the PHP destination's identity are undisclosed.

```oak-flow
as_of: 2026-12-09T12:00Z
nodes:
  - {id: bal, chain: polygon, address: 0xba12222222228d8ba445958a75a0704d566bf2c8, role: lending, label: "Balancer Vault (flash-loan source)"}
  - {id: xpool, chain: polygon, address: 0x8123c64d6607412c7ac9e880f12245ef22558b14, role: vulnerable-contract, label: "Xave XSGD:USDC FXPool"}
  - {id: xrcv, chain: polygon, address: 0x3f3ef0b59627b7080deaf69b9f0e62e7a11b0670, role: attack-contract, label: "Flash-loan receiver (XSGD tx)"}
  - {id: xatk, chain: polygon, address: 0x10cFF32d2BA1Aaf35BBa335038cD6E04d9eBaA3d, role: attacker-eoa, label: "Attacker EOA, XSGD pool (per Defimon)"}
  - {id: ppool, chain: polygon, address: 0x6156f030b877344470bac075a708d7e27602cc17, role: vulnerable-contract, label: "Xave HLP-tagPHP-USDC pool"}
  - {id: patk, chain: polygon, address: 0xbe4edb44ba34b84f256c76e8b65b1c74649c72d0, role: attack-contract, label: "Attack contract (PHP tx)"}
  - {id: prcv, chain: polygon, address: 0x0a55543d19a8bc66b72c669d355930ed37e4b26e, role: intermediary, label: "Proceeds receiver (PHP tx)"}
  - {id: pdst, chain: polygon, address: 0x4cd00e387622c35bddb9b4c962c136462338bc31, role: intermediary, label: "Next hop (identity undisclosed)"}
edges:
  - {from: bal, to: xrcv, asset: USDC.e, amount: 25000, tx: 0xcf5a82bbdb34b732d1fbd5f4944e211da73992eaf5346c0bd2516d3cf12cff19, time: 2026-12-07T18:53:11Z, technique: T9.002, verified: oak}
  - {from: xrcv, to: bal, asset: USDC.e, amount: 25000, tx: 0xcf5a82bbdb34b732d1fbd5f4944e211da73992eaf5346c0bd2516d3cf12cff19, time: 2026-12-07T18:53:11Z, technique: T9.002, verified: oak}
  - {from: xrcv, to: xatk, asset: USDC.e, amount: 32476.193011, tx: 0xcf5a82bbdb34b732d1fbd5f4944e211da73992eaf5346c0bd2516d3cf12cff19, time: 2026-12-07T18:53:11Z, technique: T9.016, verified: oak}
  - {from: bal, to: patk, asset: USDC.e, amount: 300000, tx: 0x815a363ba0bf95cbce1634dd5b7e611e26696d2b6ed5ba92d19e2bde8c79d116, time: 2026-12-07T19:06:44Z, technique: T9.002, verified: oak}
  - {from: patk, to: bal, asset: USDC.e, amount: 300000, tx: 0x815a363ba0bf95cbce1634dd5b7e611e26696d2b6ed5ba92d19e2bde8c79d116, time: 2026-12-07T19:06:44Z, technique: T9.002, verified: oak}
  - {from: patk, to: prcv, asset: USDC.e, amount: 16979.541156, tx: 0x815a363ba0bf95cbce1634dd5b7e611e26696d2b6ed5ba92d19e2bde8c79d116, time: 2026-12-07T19:06:44Z, technique: T9.016, verified: oak}
  - {from: prcv, to: pdst, asset: USDC.e, amount: 16979.541156, tx: 0x65c83550868ef61ddafea6961c2cfd46bbaf1f91339e75d591250291c1b8304c, time: 2026-12-07T19:15:45Z, technique: T9.016, verified: oak}
```

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/SlowMist_Team/status/2130201109184790959>; <https://x.com/DefimonAlerts/status/2130206086015713312>; <https://www.rektradar.xyz/web3-daily-exploits-08-dec-2026-mstfinance-2-6m-xave-32k/>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** For the PHP pool, SlowMist states the pricing asymmetry between `originSwap` and `targetSwap` with figures (31,186.54 USDC against 28,973.01 USDC for 2,000,000 PHP). OAK's trace of [`0x815a363ba0bf95cbce1634dd5b7e611e26696d2b6ed5ba92d19e2bde8c79d116`](https://polygonscan.com/tx/0x815a363ba0bf95cbce1634dd5b7e611e26696d2b6ed5ba92d19e2bde8c79d116) shows a 300,000 USDC.e Balancer loan, a 28,973.011871 USDC.e transfer into the pool and a net 16,979.541156 USDC.e sent out, consistent with the SlowMist figures; OAK did not review contract source or the call trace. For the XSGD pool, only DefimonAlerts describes the mechanism (repeated round trips, "Oracle/Invariant Manipulation"); OAK's trace confirms the flash loan and the 32,476.193011 USDC.e payout but not why the pool paid more than it received. Both are same-day third-party analyses, so this is not `confirmed`. Whether the XSGD pool has the same flaw as the PHP pool is unknown. The pools are unverified or their source was not read. No Xave Finance statement or post-mortem was found.

## Public references

- `slowmist2026xave` — SlowMist TI Alert (2026-12-08): <https://x.com/SlowMist_Team/status/2130201109184790959>
- `defimon2026xave` — DefimonAlerts, alert (2026-12-08): <https://x.com/DefimonAlerts/status/2130206086015713312>
- `rektradar2026xave` — RektRadar, "Web3 Daily Exploits, 08 Dec 2026: MST Finance \$2.6M, Xave \$32K" (2026-12-08): <https://www.rektradar.xyz/web3-daily-exploits-08-dec-2026-mstfinance-2-6m-xave-32k/>
- `polygonscan2026xavePhpTx` — Polygonscan, PHP pool exploit transaction: <https://polygonscan.com/tx/0x815a363ba0bf95cbce1634dd5b7e611e26696d2b6ed5ba92d19e2bde8c79d116>
- `polygonscan2026xaveXsgdTx` — Polygonscan, XSGD pool exploit transaction: <https://polygonscan.com/tx/0xcf5a82bbdb34b732d1fbd5f4944e211da73992eaf5346c0bd2516d3cf12cff19>
