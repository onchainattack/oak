# MYTH — treasury contract priced pre-signed sell orders from live PancakeSwap spot reserves, so a flash-loan-pumped price drained its USDT — MYTH/USDT treasury / BNB Chain — 2026-12-20

**Loss:** **~\$777,349** (777,349.39 USDT, per SlowMist: "$MYTH Loss: 777,349.39 USDT"). OAK's trace of the exploit transaction shows the treasury's net USDT change as -777,349.39909390 USDT. SlowMist says the attacker "repaid 701,670.16 USDT and kept 75,679.23 USDT"; the rest of the USDT left the treasury to the pair and other addresses (see Fund flow). No recovery and no project statement found.

**OAK Techniques observed:** **OAK-T9.001** (Oracle Price Manipulation — *primary, reported by SlowMist*. The treasury's `sell(bytes,bytes)` priced each order from the current `PancakeRouter.getAmountsOut` reserves of the MYTH/USDT pair. The signed order covered only maker, amount and deadline, with no price cap or TWAP, so a price pushed up inside the same transaction was honoured. The treasury's own `buy(bytes,bytes)` was the lever that pushed it. See [`techniques/T9.001-oracle-price-manipulation.md`](../techniques/T9.001-oracle-price-manipulation.md)). **OAK-T9.002** (Flash-Loan-Enabled Exploit — 701,600 USDT borrowed and repaid in the same transaction, traced by OAK).

**Attribution:** **pseudonymous** (attacker EOA [`0x8578F62437EdBf5B37159EBdc7776B9a672a36B7`](https://bscscan.com/address/0x8578F62437EdBf5B37159EBdc7776B9a672a36B7), named by SlowMist).

**Key teaching point:** **A contract that pays out against a signed order must price it from a bounded reference, not from the live reserves of a pool it can itself move.** Put a price cap or a TWAP, or a limit inside the signed order, in the contract that executes the order. Otherwise a flash loan raises the spot price, and every pre-signed order then fills at the inflated rate.

## Summary

On 2026-12-20 an attacker flash-borrowed 701,600 USDT and, per SlowMist, called the MYTH/USDT treasury's own `buy(bytes,bytes)` to push the pair's spot price from 1.760045 to 3.370237 USDT per MYTH. It then ran 36 pre-signed sells in slices at the inflated price. SlowMist says only the roughly 10% fee portion of each sell was sold into the pair. The treasury's USDT reserve drained, and the loan was repaid in the same transaction. OAK's check of the transaction confirms the 701,600 USDT loan, a 701,670.16 USDT repayment, and a treasury net USDT change of -777,349.39909390. SlowMist's alert was posted 2026-12-21 06:14 UTC, about 12 hours after the block. The project's own account was not found.

## Timeline (UTC)

**Flaw** (treasury design), **Take** (one transaction), **Money** (profit), **Response**. The attack time is the block time from OAK's lookup. No separate preparation transaction was identified.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-20 (deployment date undisclosed) | The treasury [`0x6bbc93b627c1b66f62f175bd907f9222f6fe6335`](https://bscscan.com/address/0x6bbc93b627c1b66f62f175bd907f9222f6fe6335) (implementation [`0x502bb2fbe55a182855c45db1684feb47692364c3`](https://bscscan.com/address/0x502bb2fbe55a182855c45db1684feb47692364c3), per SlowMist) prices `sell(bytes,bytes)` from live pair reserves. The signer-signed 84-byte order covers only maker, amount and deadline (SlowMist). OAK did not review the source. | **T9.001** |
| Before 2026-12-20 18:21 (undisclosed) | The attacker EOA is set up; its funding and the signer's orders' origin are undisclosed. | — |
| 2026-12-20 18:21:45 | Transaction [`0x883f46ed6861f07b3b69b646f7e6ac60d805b5cfc75aebe1fd28b0fd6db80262`](https://bscscan.com/tx/0x883f46ed6861f07b3b69b646f7e6ac60d805b5cfc75aebe1fd28b0fd6db80262) (sender and `to` are the same EOA). The EOA receives 701,600 USDT from [`0x92b7807bf19b7dddf89b706143896d05228f3121`](https://bscscan.com/address/0x92b7807bf19b7dddf89b706143896d05228f3121) (lender not named in the sources). | **T9.002** |
| 2026-12-20 18:21:45 | The 701,600 USDT goes into the treasury and on to the pair [`0xba279a8a9afd0e92a8372a7e300cd25c3dc1f78f`](https://bscscan.com/address/0xba279a8a9afd0e92a8372a7e300cd25c3dc1f78f); the pair returns 280,950.67499781 MYTH to the treasury (SlowMist: the spot price rises from 1.760045 to 3.370237). | **T9.001** |
| 2026-12-20 18:21:45 | Repeated sells: the EOA sends MYTH to the treasury (16 transfers of 7,500 MYTH among others) and the treasury pays USDT out. The treasury's net USDT change is -777,349.39909390. | **T9.001** |
| 2026-12-20 18:21:45 | The EOA repays 701,670.16 USDT to the lender and keeps 75,679.23909390 USDT. Where it went afterwards is undisclosed. OAK has no keyless BSC history provider. | — |
| 2026-12-21 06:14:35 | SlowMist publishes a TI alert with the root cause and addresses. | response |
| After 2026-12-21 | No pause, patch or statement from the MYTH project found. | — |

Key addresses:

- Attacker EOA — [`0x8578F62437EdBf5B37159EBdc7776B9a672a36B7`](https://bscscan.com/address/0x8578F62437EdBf5B37159EBdc7776B9a672a36B7)
- Victim treasury — [`0x6bbc93b627c1b66f62f175bd907f9222f6fe6335`](https://bscscan.com/address/0x6bbc93b627c1b66f62f175bd907f9222f6fe6335)
- Vulnerable implementation (per SlowMist) — [`0x502bb2fbe55a182855c45db1684feb47692364c3`](https://bscscan.com/address/0x502bb2fbe55a182855c45db1684feb47692364c3)
- MYTH/USDT pair — [`0xba279a8a9afd0e92a8372a7e300cd25c3dc1f78f`](https://bscscan.com/address/0xba279a8a9afd0e92a8372a7e300cd25c3dc1f78f)
- MYTH token — [`0x85d81efa50ed3d0aa3d3c3eee3ca633333333333`](https://bscscan.com/address/0x85d81efa50ed3d0aa3d3c3eee3ca633333333333) (traced by OAK; flagged untrusted by the tool, as expected for the victim token)
- Flash-loan source — [`0x92b7807bf19b7dddf89b706143896d05228f3121`](https://bscscan.com/address/0x92b7807bf19b7dddf89b706143896d05228f3121) (traced by OAK; not labelled in the sources)

## Fund flow

```oak-flow
as_of: 2026-12-23T12:00Z
nodes:
  - {id: loan, chain: bsc, address: 0x92b7807bf19b7dddf89b706143896d05228f3121, role: lending, label: "Flash-loan source (not labelled in sources)"}
  - {id: atk, chain: bsc, address: 0x8578F62437EdBf5B37159EBdc7776B9a672a36B7, role: attacker-eoa, label: "Attacker EOA"}
  - {id: vic, chain: bsc, address: 0x6bbc93b627c1b66f62f175bd907f9222f6fe6335, role: vulnerable-contract, label: "MYTH/USDT treasury (victim)"}
  - {id: pair, chain: bsc, address: 0xba279a8a9afd0e92a8372a7e300cd25c3dc1f78f, role: dex, label: "MYTH/USDT pair"}
edges:
  - {from: loan, to: atk, asset: USDT, amount: 701600, tx: 0x883f46ed6861f07b3b69b646f7e6ac60d805b5cfc75aebe1fd28b0fd6db80262, time: 2026-12-20T18:21:45Z, technique: T9.002, verified: oak}
  - {from: atk, to: vic, asset: USDT, amount: 701600, tx: 0x883f46ed6861f07b3b69b646f7e6ac60d805b5cfc75aebe1fd28b0fd6db80262, time: 2026-12-20T18:21:45Z, technique: T9.001, verified: oak}
  - {from: vic, to: pair, asset: USDT, amount: 701600, tx: 0x883f46ed6861f07b3b69b646f7e6ac60d805b5cfc75aebe1fd28b0fd6db80262, time: 2026-12-20T18:21:45Z, technique: T9.001, verified: oak}
  - {from: atk, to: loan, asset: USDT, amount: 701670.16, tx: 0x883f46ed6861f07b3b69b646f7e6ac60d805b5cfc75aebe1fd28b0fd6db80262, time: 2026-12-20T18:21:45Z, verified: oak}
```

What the trace adds beyond SlowMist:

- **The loss reconciles.** Summing the USDT transfers in the transaction, the treasury's net change is -777,349.39909390, the EOA's is +75,679.23909390 and the lender's is +70.16 (the loan fee). This matches SlowMist's 777,349.39 and 75,679.23.
- **Where the rest went.** The pair net-received 570,188.59508387 USDT. Other addresses also received USDT from the treasury or pair in the same transaction (for example [`0xffbf8283d32268ed5e3eecf8998ab5f33363c98f`](https://bscscan.com/address/0xffbf8283d32268ed5e3eecf8998ab5f33363c98f) net 64,212.74807658 and [`0x7aca125505ba416eb64e26b1ffa5fd8ddc112e36`](https://bscscan.com/address/0x7aca125505ba416eb64e26b1ffa5fd8ddc112e36) net 43,359.9772718). OAK did not identify these; they may be fee or routing recipients. They are not drawn as edges.
- **Not traced:** the 75,679.23909390 USDT after the transaction, and the EOA's funding.

## Root-cause evidence

- **Technique:** OAK-T9.001
- **Source:** <https://x.com/SlowMist_Team/status/2134895287760269679>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** SlowMist, a third-party monitor, describes the mechanism: the treasury "prices sell(bytes,bytes) (0x36cca485) from the current PancakeRouter.getAmountsOut reserves of pair 0xba279..." and the signed order "covers only (maker, amount, deadline), with no price cap/TWAP". OAK's on-chain check confirms the shape (a 701,600 USDT loan, repayment of 701,670.16 USDT, treasury net change -777,349.39909390 USDT in one transaction) but OAK did not review contract source or decode the calls. No operator statement and no second independent analysis found, so the mechanism stays `reported`.

## Public references

- `[slowmist2026myth]` — SlowMist (X), TI alert on MYTH (2026-12-21 06:14 UTC): <https://x.com/SlowMist_Team/status/2134895287760269679>
- Exploit transaction (BscScan): <https://bscscan.com/tx/0x883f46ed6861f07b3b69b646f7e6ac60d805b5cfc75aebe1fd28b0fd6db80262>
