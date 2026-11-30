# Eye On The Sky (EOS) — a public burn() mixed raw token units with reflection-scaled balances, so the attacker deflated the PancakeSwap pair's EOS reserve and swapped out the WBNB — EOS reflection token / BNB Chain — 2026-11-29

**Loss:** **~124.7 WBNB (~\$68.7K to ~\$69K)**. The WBNB figure is from OAK's own read of the exploit transaction (124.70254807 WBNB leaving the pair). Dollar figures: ~\$68.7K per the [SlowMist alert](https://x.com/SlowMist_Team/status/2127310099010236492), \$68.89K per the [Defimon alert](https://x.com/DefimonAlerts/status/2127310960738119698), and ~\$69K per [RektRadar](https://www.rektradar.xyz/web3-daily-exploits-30-nov-2026-eos-eyeonthesky-69k-burn-flaw/) (relayed through a summarising fetch). No recovery, freeze or reimbursement is reported. This token has nothing to do with the EOS blockchain; it is a small BNB Chain token named Eye On The Sky with the ticker EOS.

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *primary*, per SlowMist and Defimon). The token's `_burn()` subtracted a raw token amount from a reflection-scaled balance and from total supply without keeping the reflection total consistent, so the contract's own balance bookkeeping (and with it the pair's "balance") could be moved by a caller with a tiny real balance. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md). No flash loan was used (RektRadar), so no flash-loan Technique is declared.

**Attribution:** **unattributed** (SlowMist and Defimon name the sending address [`0x0afCc6720f438907Ca3bEfc24df9036984AE7311`](https://bscscan.com/address/0x0afcc6720f438907ca3befc24df9036984ae7311); no source names an actor behind it).

**Key teaching point:** **A reflection (rebasing) token must keep one unit system inside every balance-changing function, and a pair must not be able to have its token balance changed by anyone's `burn()`.** Here a public `burn()` changed supply-side state while the PancakeSwap pair held the token, so the pair's reported reserve could be cut to about one base unit and re-inflated without any token being sent to it. A test that burns from a small account and then asserts every other holder's balance is unchanged would have caught it.

## Summary

On 2026-11-29 at 23:31:42 UTC (block time read by OAK), one transaction from `0x0afCc6720f438907Ca3bEfc24df9036984AE7311` created a contract on BNB Chain and took 124.70254807 WBNB out of the EOS/WBNB PancakeSwap pair `0x8835e92544313abdbd80d3fcd09239c7ddfc4b36` to the address `0xa69f137aa810f1872c1a5bcd0b0cac8560fdd371`. SlowMist and Defimon, both posting at about 07:53 to 07:57 UTC on 2026-11-30, say the cause was the token's `_burn()`: it deducted a token-unit amount from the reflection-unit balance (`_rOwned`) and from total supply (`_tTotal`) without adjusting the reflection total (`_rTotal`). After a first burn and a `sync()`, the pair's recorded EOS reserve was 1 base unit; a second burn raised the pair's reported balance without any EOS transfer, so `swap()` read it as input and released the WBNB. RektRadar's write-up says no flash loan was used and that the project team has not responded. Neither source publishes a source-code audit of the token beyond these descriptions; the two alerts describe the final steps slightly differently (see Root-cause evidence).

## Timeline (UTC)

Stages: **Flaw** (token deployed with the faulty `_burn()`) → **Execution** (one transaction) → **Money** (WBNB to a receiving address) → **Response**. The transaction time is from the block read by OAK; alert times are from the posts.

| When | What happened | OAK |
|---|---|---|
| Before 2026-11-29 (deployment date undisclosed in the pages opened) | EOS token [`0x6b9fb752ac6b37c20e975b2f5ffb38806be16a7e`](https://bscscan.com/address/0x6b9fb752ac6b37c20e975b2f5ffb38806be16a7e) is live with a public `burn(uint256)` that calls `_burn(address,uint256)`; the burn mixes raw token units with reflection-scaled balances (Defimon, SlowMist). RektRadar says the token had been inactive for years. | **T9.016** |
| 2026-11-29 (before 23:31:42) | Preparation: none public. The attack contract is created inside the exploit transaction itself, so no separate funding or deployment step is shown. | — |
| 2026-11-29 23:31:42 | Exploit transaction [`0xd5a678978cfece2a1a6d31696d2e92af4be6a0e57e29f12000d138296a8679fd`](https://bscscan.com/tx/0xd5a678978cfece2a1a6d31696d2e92af4be6a0e57e29f12000d138296a8679fd) (block 0x822fdab, success), sent by `0x0afCc6720f438907Ca3bEfc24df9036984AE7311`, creates contract `0x3d2f7ab391860277f4d74fe8c9f7ada68701042b`. In the same transaction EOS is burned from `0xc716052513ee76914f63d1cb983c881b6f6090a7` to the zero address (692,849,680,681,943.4 EOS in one transfer log), the pair's EOS reserve is deflated and re-inflated per the two alerts, and the pair sends 124.70254807 WBNB out. | **T9.016** |
| 2026-11-29 23:31:42 | The 124.70254807 WBNB goes from the pair to `0xa69f137aa810f1872c1a5bcd0b0cac8560fdd371` (an address with no contract code at the time OAK checked). Onward movement of the WBNB: not traced, see Fund flow. RektRadar says the funds sit in attacker-controlled wallets with later consolidation observed (relayed, not quoted). | — |
| 2026-11-30 07:53 / 07:57 | SlowMist (07:53) and Defimon (07:57) publish alerts with loss, addresses and cause. | response |
| 2026-11-30 | RektRadar lists the incident and says there was no project team response. No pause, freeze, fix or post-mortem is reported. | response |

Key addresses:

- Sending address (named by SlowMist and Defimon as the attacker) — [`0x0afCc6720f438907Ca3bEfc24df9036984AE7311`](https://bscscan.com/address/0x0afcc6720f438907ca3befc24df9036984ae7311)
- Attack contract (created in the exploit tx, traced by OAK) — [`0x3d2f7ab391860277f4d74fe8c9f7ada68701042b`](https://bscscan.com/address/0x3d2f7ab391860277f4d74fe8c9f7ada68701042b)
- Vulnerable EOS token — [`0x6b9fb752ac6b37c20e975b2f5ffb38806be16a7e`](https://bscscan.com/address/0x6b9fb752ac6b37c20e975b2f5ffb38806be16a7e)
- EOS/WBNB PancakeSwap pair (the pool drained; SlowMist calls it "Victim") — [`0x8835e92544313abdbd80d3fcd09239c7ddfc4b36`](https://bscscan.com/address/0x8835e92544313abdbd80d3fcd09239c7ddfc4b36)
- WBNB receiver (traced by OAK) — [`0xa69f137aa810f1872c1a5bcd0b0cac8560fdd371`](https://bscscan.com/address/0xa69f137aa810f1872c1a5bcd0b0cac8560fdd371)
- Address from which EOS was burned in the exploit tx (role not established) — [`0xc716052513ee76914f63d1cb983c881b6f6090a7`](https://bscscan.com/address/0xc716052513ee76914f63d1cb983c881b6f6090a7)

## Fund flow

```oak-flow
as_of: 2026-11-30T16:30Z
nodes:
  - {id: pair, chain: bsc, address: 0x8835e92544313abdbd80d3fcd09239c7ddfc4b36, role: vulnerable-contract, label: "EOS/WBNB PancakeSwap pair"}
  - {id: rcv, chain: bsc, address: 0xa69f137aa810f1872c1a5bcd0b0cac8560fdd371, role: attacker-receiver, label: "WBNB receiver"}
edges:
  - {from: pair, to: rcv, asset: WBNB, amount: 124.70254807, tx: 0xd5a678978cfece2a1a6d31696d2e92af4be6a0e57e29f12000d138296a8679fd, time: 2026-11-29T23:31:42Z, technique: T9.016, verified: oak}
```

What the trace adds beyond the sources:

- The exploit transaction is a contract creation by `0x0afCc6720f438907Ca3bEfc24df9036984AE7311`; the created contract is `0x3d2f7ab391860277f4d74fe8c9f7ada68701042b`. The WBNB did not go to that sender or to the created contract but to `0xa69f137aa810f1872c1a5bcd0b0cac8560fdd371`, which neither alert names.
- 124.70254807 WBNB matches the roughly 124.7 BNB Defimon states and the roughly 124.7 WBNB RektRadar states.
- Limits: BNB Chain is read over public RPC, which shows only token logs inside a known transaction and allowlisted tokens outside it. Native BNB sends and any onward movement from `0xa69f137aa810f1872c1a5bcd0b0cac8560fdd371` were not visible, so where the WBNB went after the exploit is undisclosed here.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/SlowMist_Team/status/2127310099010236492>; <https://x.com/DefimonAlerts/status/2127310960738119698>; <https://www.rektradar.xyz/web3-daily-exploits-30-nov-2026-eos-eyeonthesky-69k-burn-flaw/>
- **Source type:** security-firm
- **Confidence:** corroborated
- **Evidence:** Two independent same-day security-firm alerts (SlowMist and Defimon) both trace the loss to `_burn()` mixing token units with reflection units, and RektRadar summarises the same cause. OAK confirmed the exploit transaction, the contract creation, the burn log and the 124.70254807 WBNB leaving the pair, but did not decompile the token or replay the call sequence. The alerts differ in detail: SlowMist says a burn plus `sync()` cut the pair's EOS reserve to 1 base unit and a second burn raised the reported balance so `swap()` counted it as input; Defimon says the burn cut total supply and spiked the reflection rate, shrinking the pair's reserve from about 681,556 EOS to about 1 wei, then `sync()` and a swap of a negligible amount took the pair's WBNB. Both agree on the unit mix, the reserve deflation, `sync()` and the swap. No operator statement, post-mortem or audit exists, so this is not `confirmed`.

## Public references

- `[slowmist2026eos]` — SlowMist (X), "SlowMist TI Alert" (2026-11-30): <https://x.com/SlowMist_Team/status/2127310099010236492>
- `[defimon2026eos]` — DefimonAlerts (X), "@EyeOnTheSkyBSC - Loss \$68.89K (2026-11-29)" (2026-11-30): <https://x.com/DefimonAlerts/status/2127310960738119698>
- `[rektradar2026eos]` — RektRadar, "Web3 daily exploits 30 Nov 2026: EOS / Eye On The Sky, \$69K burn flaw" (2026-11-30): <https://www.rektradar.xyz/web3-daily-exploits-30-nov-2026-eos-eyeonthesky-69k-burn-flaw/>
- Exploit transaction: <https://bscscan.com/tx/0xd5a678978cfece2a1a6d31696d2e92af4be6a0e57e29f12000d138296a8679fd>
