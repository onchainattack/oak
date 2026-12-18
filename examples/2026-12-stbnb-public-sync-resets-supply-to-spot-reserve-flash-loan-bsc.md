# stBNB — a public `sync()` reset the PancakeSwap pair's stBNB balance to the pair's own, flash-pumped WBNB reserve, and `withdraw` then burned it — stBNB token / PancakeSwap pair / BNB Chain — 2026-12-18

**Loss:** **99.88 BNB (~\$43,166)** per SlowMist's alert ("Loss: 99.88 BNB (~$43,166)"). OAK's trace of the exploit transaction shows the attack contract's net WBNB gain as 99.88177931 WBNB (204,109.85275417 WBNB borrowed and repaid, the rest kept). No recovery and no project statement found.

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting-State Invariant Flaw — *primary, reported by SlowMist*. `stBNB.sync()` was callable by anyone and set the pair's stBNB balance and supply from the pair's current WBNB reserve, with no backing or price check; `withdraw(uint256)` then burned the pair's existing stBNB while paying WBNB to the caller. The token's own bookkeeping, not an outside price feed, was wrong. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md)). **OAK-T9.002** (Flash-Loan-Enabled Exploit — 204,109.85275417 WBNB borrowed and repaid in the same transaction, traced by OAK). T9.001 (Oracle Price Manipulation) is not declared: SlowMist calls the WBNB reserve "manipulable", but the value was read by the token's own `sync()` from its own pair, and no external oracle or lending market was involved. A missing caller restriction also resembles T9.004, but SlowMist's wording ("no independent backing/price check or caller restriction observed") makes the missing value check the root, so T9.016 is kept.

**Attribution:** **pseudonymous** (attacker EOA [`0xE7222D84393499Ccc2e06932cC3C5b7CDadF20B3`](https://bscscan.com/address/0xE7222D84393499Ccc2e06932cC3C5b7CDadF20B3)).

**Key teaching point:** **A token must not let any caller re-derive a pair's balance or supply from that pair's live reserve.** The reserve is the one number a flash loan can set, so a public function that copies it into token state, with no independent backing check, lets the borrower mint the pair a claim that `withdraw` then cashes out. Restrict such functions to a trusted caller and bound or remove the reserve-driven path.

## Summary

On 2026-12-18 an attacker contract flash-borrowed 204,109.85275417 WBNB, pumped the stBNB/WBNB pair with it and called `stBNB.sync()`. According to SlowMist, that function publicly resets the pair's stBNB balance and supply to the spot WBNB reserve divided by 1e6, through a mint/burn path shared with `withdraw`. The contract then called `withdraw(uint256)` repeatedly. OAK's trace shows 65 WBNB transfers out of the pair, each answered by an stBNB transfer back, shrinking each round, and the pair paid out 204,208.73453347 WBNB against 204,108.85275416 WBNB paid in. The loan was repaid in the same transaction and 99.88177931 WBNB stayed with the attack contract. SlowMist's alert was posted at 06:47 UTC, about three hours after the block. Contract source and the project's own account were not reviewed or found.

## Timeline (UTC)

**Flaw** (token design), **Prep** (attack contract), **Take** (one transaction), **Money** (profit), **Response**. The attack time is the block time from OAK's lookup.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-18 (deployment date undisclosed) | The stBNB contract at [`0x84156a38d1eb757fd80f97593c1e05e70c0bd7f1`](https://bscscan.com/address/0x84156a38d1eb757fd80f97593c1e05e70c0bd7f1) (SlowMist: "Vulnerable Contract") ships a `sync()` (selector `0xfff6cae9`) with no caller restriction, and a `withdraw(uint256)` (`0x2e1a7d4d`) that shares its mint/burn path (SlowMist; OAK did not review the source). | **T9.016** |
| Before 2026-12-18 03:44 (undisclosed) | The attacker EOA prepares an attack contract, created in the exploit transaction itself (the transaction has no `to`). How the EOA was funded is undisclosed. | — |
| 2026-12-18 03:44:42 | One transaction [`0xf0d74f840fb8e7b4688613673f16c0bc445617ab50a76d056e46e50d1e579a44`](https://bscscan.com/tx/0xf0d74f840fb8e7b4688613673f16c0bc445617ab50a76d056e46e50d1e579a44). The new contract [`0x1ecb6dfc8c5b09036255ca549927446332c48f4e`](https://bscscan.com/address/0x1ecb6dfc8c5b09036255ca549927446332c48f4e) receives 204,109.85275417 WBNB from [`0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c`](https://bscscan.com/address/0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c) (lender not named in the sources). | **T9.002** |
| 2026-12-18 03:44:42 | The contract sends WBNB into the victim pair [`0x05cee9d44f641586f0c8b2328b8ee52d14a22bc1`](https://bscscan.com/address/0x05cee9d44f641586f0c8b2328b8ee52d14a22bc1) (4,424.84901151, then 199,684.00374265 WBNB), takes and returns 4.41523164 Cake-LP, and `sync()` resets the pair's stBNB (SlowMist: the pump "increased the pair's stBNB by 204,108.84"). | **T9.016** |
| 2026-12-18 03:44:42 | Repeated `withdraw` rounds: the pair sends WBNB to the contract (from 137,199.28667185 down to 5.5376979, then 91.86478304) and receives stBNB back (7,464.16965509 down to 5.8857394, then 62,660.35121849). In total the pair paid out 204,208.73453347 WBNB. | **T9.016** |
| 2026-12-18 03:44:42 | The contract repays 204,109.85275417 WBNB to the lender. Net WBNB kept: 99.88177931. | — |
| After 2026-12-18 03:44 | Where the 99.88 WBNB went afterwards is undisclosed. OAK has no keyless BSC history provider. | — |
| 2026-12-18 06:47:03 | SlowMist publishes a TI alert with the loss, root cause and addresses. | response |
| After 2026-12-18 | No pause, patch or statement from the stBNB project found; no TenArmor or Phalcon post about it found by OAK. | — |

Key addresses:

- Attacker EOA — [`0xE7222D84393499Ccc2e06932cC3C5b7CDadF20B3`](https://bscscan.com/address/0xE7222D84393499Ccc2e06932cC3C5b7CDadF20B3)
- Attack contract (created in the exploit transaction) — [`0x1ecb6dfc8c5b09036255ca549927446332c48f4e`](https://bscscan.com/address/0x1ecb6dfc8c5b09036255ca549927446332c48f4e) (traced by OAK)
- Victim pair — [`0x05cee9d44f641586f0c8b2328b8ee52d14a22bc1`](https://bscscan.com/address/0x05cee9d44f641586f0c8b2328b8ee52d14a22bc1)
- Vulnerable contract (per SlowMist) — [`0x84156a38d1eb757fd80f97593c1e05e70c0bd7f1`](https://bscscan.com/address/0x84156a38d1eb757fd80f97593c1e05e70c0bd7f1)
- stBNB token as it appears in the transfer logs — [`0x00000000000a2940ef2c7422030825133d8836fc`](https://bscscan.com/address/0x00000000000a2940ef2c7422030825133d8836fc) (traced by OAK; relation to the "vulnerable contract" address not established)
- Flash-loan source — [`0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c`](https://bscscan.com/address/0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c) (traced by OAK; not labelled in the sources)

## Fund flow

```oak-flow
as_of: 2026-12-18T12:00Z
nodes:
  - {id: loan, chain: bsc, address: 0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c, role: lending, label: "Flash-loan source (not labelled in sources)"}
  - {id: atk, chain: bsc, address: 0x1ecb6dfc8c5b09036255ca549927446332c48f4e, role: attack-contract, label: "Attack contract"}
  - {id: pair, chain: bsc, address: 0x05cee9d44f641586f0c8b2328b8ee52d14a22bc1, role: vulnerable-contract, label: "stBNB/WBNB pair (victim)"}
  - {id: eoa, chain: bsc, address: 0xE7222D84393499Ccc2e06932cC3C5b7CDadF20B3, role: attacker-eoa, label: "Attacker EOA"}
edges:
  - {from: loan, to: atk, asset: WBNB, amount: 204109.85275417, tx: 0xf0d74f840fb8e7b4688613673f16c0bc445617ab50a76d056e46e50d1e579a44, time: 2026-12-18T03:44:42Z, technique: T9.002, verified: oak}
  - {from: atk, to: pair, asset: WBNB, amount: 204108.85275416, tx: 0xf0d74f840fb8e7b4688613673f16c0bc445617ab50a76d056e46e50d1e579a44, time: 2026-12-18T03:44:42Z, technique: T9.016, verified: oak}
  - {from: pair, to: atk, asset: WBNB, amount: 204208.73453347, tx: 0xf0d74f840fb8e7b4688613673f16c0bc445617ab50a76d056e46e50d1e579a44, time: 2026-12-18T03:44:42Z, technique: T9.016, verified: oak}
  - {from: atk, to: loan, asset: WBNB, amount: 204109.85275417, tx: 0xf0d74f840fb8e7b4688613673f16c0bc445617ab50a76d056e46e50d1e579a44, time: 2026-12-18T03:44:42Z, verified: oak}
```

What the trace adds beyond SlowMist:

- **The numbers reconcile.** WBNB sent to the pair (204,108.85275416) plus the 99.88177931 WBNB net equals the pair's payout (204,208.73453347), and the attack contract's net WBNB across the transaction is 99.88177931, matching SlowMist's 99.88 BNB.
- **Contract roles.** The transaction has no `to`: the attack contract is created in it, and the EOA is only the sender. The 99.88 WBNB sits with the contract after the transaction. OAK did not trace any later move, so no edge to the EOA is drawn.
- **Not traced:** the later movement of the proceeds, and the EOA's funding. The explorer has no keyless BSC history provider. The stBNB token address in the transfer logs is flagged untrusted by the tool, as expected for the victim token.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/SlowMist_Team/status/2133816293187059848>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** SlowMist, a same-day third-party monitor, describes the mechanism: "stBNB.sync() (0xfff6cae9) publicly resets the pair's stBNB balance/supply to the manipulable spot WBNB reserve/1e6 via a shared symmetric mint/burn path (internal 0x14fd, also called from withdraw), with no independent backing/price check or caller restriction observed in the sync path". OAK's on-chain check confirms the shape (a 204,109.85 WBNB flash loan, 65 WBNB payouts from the pair, a net 99.88177931 WBNB gain, loan repaid in one transaction) but OAK did not review contract source or decode the calls. No operator statement and no second independent analysis found, so the mechanism stays `reported`.

## Public references

- `[slowmist2026stbnb]` — SlowMist (X), TI alert on stBNB (2026-12-18 06:47 UTC): <https://x.com/SlowMist_Team/status/2133816293187059848>
- Exploit transaction (BscScan): <https://bscscan.com/tx/0xf0d74f840fb8e7b4688613673f16c0bc445617ab50a76d056e46e50d1e579a44>
- Related, same mechanism family: [`examples/2026-11-svt-xinghan-sell-burn-from-pair-sync-reserve-collapse-pancakeswap-v2.md`](2026-11-svt-xinghan-sell-burn-from-pair-sync-reserve-collapse-pancakeswap-v2.md) (token state moved against its own pair, T9.016).
