# Drift v1 (legacy) — a refund claim never cleared the account's trading balance, so the same balance was moved to a fresh account and claimed again about 54,000 times — Drift v1 / Solana — 2026-12-16/17

**Loss:** **~\$540K USDC** by the analyst's account ("hacked for \$540k"). The drained vault went from 540,258 to 162 USDC, so the difference is **540,096 USDC** (OAK arithmetic on those two quoted figures). Recovery: undisclosed. The money was unclaimed refunds owed to former v1 users ("The ones paying for it: former v1 users who never claimed their refund").

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting / State-Invariant Flaw, *primary*). The claim path paid out a refund but left the account's trading balance in place, and that balance could be moved to another account, so one balance backed many claims. This is the state-not-cleared-after-payout sub-shape: the callers were entitled to call, and the record that should have been consumed stayed live. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md). No sub-technique fits better. OAK does not add T9.004: nothing about *who* could call was wrong.

**Attribution:** **unattributed** (two Solana wallets are named by the analyst; no identity or link to a known actor is given anywhere in the sources read).

**Key teaching point:** **A wind-down is not finished until the program can no longer move money.** Drift v1 shut down in May 2022; its program stayed live for 4.5 years with 540K USDC in the vault, and the refund claim consumed a "can claim once" flag but not the balance that earned the claim. The controls are to withdraw or sweep the residual vault into a custodian-controlled account and to close or freeze the program (remove its upgrade and execute paths) at wind-down, so that a forgotten program holds nothing.

## Summary

Per the single source (a third-party analyst, Circular), Drift v1 on Solana was shut down in May 2022 after the LUNA crash, every account was settled and refunded, and 540K USDC went unclaimed and stayed in the v1 vault. The program was never switched off. Anyone could still open a v1 account, deposit USDC and "settle" it onto the refund list. A claim paid out once per account but did not clear the account's trading balance, and that balance could be transferred to another account by an order-expiry fee. The attacker ran a deposit, settle, claim, move-balance loop about 54,000 times at roughly \$10 a round. The first failed attempts were at 23:58 UTC on 2026-12-16 and the vault was down to \$162 at 19:30 UTC on 2026-12-17. The analyst warned v1 users to withdraw hours earlier. This is a different incident from the 2026-04 [Drift durable-nonce admin takeover](2026-04-drift-protocol-durable-nonces-dprk.md); no official Drift statement, post-mortem or SlowMist row could be reached or found.

## Timeline (UTC)

**Flaw** (since the 2022 wind-down) → **Preparation** (failed attempts, test) → **Execution** (loop) → **Money** → **Response**. Times are the analyst's; OAK sampled transactions on Solana (traced by OAK).

| When | What happened | OAK |
|---|---|---|
| 2022-05 | Drift v1 shut down after the LUNA crash; accounts settled and refunded. 540K USDC stayed unclaimed in the v1 vault and the program was never switched off. | T9.016 |
| 2022-05 to 2026-12 | Anyone could still open a v1 account, deposit USDC and settle it onto the refund list; a claim did not clear the trading balance, which could be moved to another account. | T9.016 |
| 2026-12-16 23:58 | First failed attempts, seen by the analyst. | T9.016 |
| 2026-12-17 00:50 | A \$0.30 test. | T9.016 |
| 2026-12-17 07:13 | "Full industrial mode", up to about 190 transactions per block. Each round: deposit \$10, settle, claim it back; place about 1,000 orders and let a fresh account expire them, which moves the balance via the expiry fee; the new account settles and claims \$10 from the vault. | T9.016 |
| 2026-12-17 16:41 | The analyst posted that v1 users had "a few hours left to withdraw them" ([post](https://x.com/bencirc/status/2133603439007666499)). | response |
| 2026-12-17 18:10 to 19:30 | Wallet [`7rNoUxJ8cfqV8L83fE9URPXVzUoqGC2BtokHe2AnULL1`](https://solscan.io/account/7rNoUxJ8cfqV8L83fE9URPXVzUoqGC2BtokHe2AnULL1) fans USDC out in batches, e.g. 3,000 USDC to `8FnX3xo2yYw3EUE6w3nQA4GfXGS9wpK6oj3veJpbFzLo` at 18:50:09 ([tx](https://solscan.io/tx/3reweG9UskJaFDUnAqc1f6VVfh86BJy1ZkpeFrfRfNsdKKZNCF8zv8PG48fwXNpcdvVZgpPQxsdqYc1aRiUQsXih)), and 93,982.6901 USDC to `4qLEcDmTc4cm7P2LmYzYNkuZGisCz68HY5amPVXGqVrs` at 19:30:52 ([tx](https://solscan.io/tx/EBvrbTVhgd7EY36RWTBvnxMq7swgKxZq1bSNeRYZV9E5VeEnbNX6XNDpmDw8jxowxywFfYbDyzfgsynbFpkjCs5)). | — |
| 2026-12-17 19:30 | Vault down to \$162. | T9.016 |
| 2026-12-17 19:58 | `8FnX3xo2yYw3EUE6w3nQA4GfXGS9wpK6oj3veJpbFzLo` sends 5,909.689304 USDC to wallet [`9ZmkAjchWmsX6gbGzHCf1uqVF47vpjAyHacsq1SsggRe`](https://solscan.io/account/9ZmkAjchWmsX6gbGzHCf1uqVF47vpjAyHacsq1SsggRe) ([tx](https://solscan.io/tx/5ezKZQ69rRjcAKdypWehRTmD5kbH38nvNAMk45vbk15wSpzf93AzTR7Y18H5FHSZoa637AUSanDoWVHZQTy1m8Yf)); at 19:58:45 that wallet sends 8,486.589304 USDC to `5isGCbHbbfT3N26qUazNwkK2tRGnGEKfL8n12TzTj62w` ([tx](https://solscan.io/tx/hV6zXEKQqFzwSrt2i4xV1gfTHSTZ7WhyDGYcnxSMeWRFiCvMop9e8g3ANPCTvhgtbV3cNNHkxGFo595H4z4iaVE)). | — |
| After 2026-12-17 | Drift or Drift Foundation statement, program shutdown, user compensation: undisclosed (not found). | response |

Key addresses:

- Drift v1 program — [`dammHkt7jmytvbS3nHTxQNEcP59aE57nxwV21YdqEDN`](https://solscan.io/account/dammHkt7jmytvbS3nHTxQNEcP59aE57nxwV21YdqEDN)
- Drained vault — `6W9yiHDCW9EpropkFV8R3rPiL8LVWUHSiys3` as the source gives it; **it is rejected by the Solana RPC as a malformed address (36 characters), so the full address is not published and cannot be linked**
- Attacker wallet collecting claims — [`9ZmkAjchWmsX6gbGzHCf1uqVF47vpjAyHacsq1SsggRe`](https://solscan.io/account/9ZmkAjchWmsX6gbGzHCf1uqVF47vpjAyHacsq1SsggRe)
- Attacker wallet collecting claims — [`7rNoUxJ8cfqV8L83fE9URPXVzUoqGC2BtokHe2AnULL1`](https://solscan.io/account/7rNoUxJ8cfqV8L83fE9URPXVzUoqGC2BtokHe2AnULL1)
- Intermediate wallet — [`8FnX3xo2yYw3EUE6w3nQA4GfXGS9wpK6oj3veJpbFzLo`](https://solscan.io/account/8FnX3xo2yYw3EUE6w3nQA4GfXGS9wpK6oj3veJpbFzLo)
- Recipient of 93,982.6901 USDC — [`4qLEcDmTc4cm7P2LmYzYNkuZGisCz68HY5amPVXGqVrs`](https://solscan.io/account/4qLEcDmTc4cm7P2LmYzYNkuZGisCz68HY5amPVXGqVrs); what it is: undisclosed
- Recipient of 8,486.589304 USDC — [`5isGCbHbbfT3N26qUazNwkK2tRGnGEKfL8n12TzTj62w`](https://solscan.io/account/5isGCbHbbfT3N26qUazNwkK2tRGnGEKfL8n12TzTj62w); what it is: undisclosed

## Fund flow

Partial. OAK read the latest transfers of the two attacker wallets through public Solana RPC, which was rate-limited, so only a sample of hops is traced (`verified: oak`); the vault-to-attacker total is the analyst's two figures (`verified: source`). The vault address as published does not resolve, so the vault node uses the program address as a placeholder for the flaw's location.

```oak-flow
as_of: 2026-12-18T00:00Z
nodes:
  - {id: prg, chain: solana, address: dammHkt7jmytvbS3nHTxQNEcP59aE57nxwV21YdqEDN, role: vulnerable-contract, label: "Drift v1 program (vault address as published does not resolve)"}
  - {id: a72, chain: solana, address: 7rNoUxJ8cfqV8L83fE9URPXVzUoqGC2BtokHe2AnULL1, role: attacker-eoa, label: "Attacker wallet 7rNo"}
  - {id: a9z, chain: solana, address: 9ZmkAjchWmsX6gbGzHCf1uqVF47vpjAyHacsq1SsggRe, role: attacker-eoa, label: "Attacker wallet 9Zmk"}
  - {id: m8f, chain: solana, address: 8FnX3xo2yYw3EUE6w3nQA4GfXGS9wpK6oj3veJpbFzLo, role: intermediary, label: "Intermediate wallet 8FnX"}
  - {id: r4q, chain: solana, address: 4qLEcDmTc4cm7P2LmYzYNkuZGisCz68HY5amPVXGqVrs, role: unknown, label: "Recipient of 93,982.69 USDC"}
  - {id: r5i, chain: solana, address: 5isGCbHbbfT3N26qUazNwkK2tRGnGEKfL8n12TzTj62w, role: unknown, label: "Recipient of 8,486.59 USDC"}
edges:
  - {from: prg, to: a9z, asset: USDC, amount: 540096, time: 2026-12-17T19:30:00Z, technique: T9.016, verified: source, source: bencirc2026}
  - {from: a72, to: m8f, asset: USDC, amount: 3000, tx: 3reweG9UskJaFDUnAqc1f6VVfh86BJy1ZkpeFrfRfNsdKKZNCF8zv8PG48fwXNpcdvVZgpPQxsdqYc1aRiUQsXih, time: 2026-12-17T18:50:09Z, verified: oak}
  - {from: a72, to: r4q, asset: USDC, amount: 93982.6901, tx: EBvrbTVhgd7EY36RWTBvnxMq7swgKxZq1bSNeRYZV9E5VeEnbNX6XNDpmDw8jxowxywFfYbDyzfgsynbFpkjCs5, time: 2026-12-17T19:30:52Z, verified: oak}
  - {from: m8f, to: a9z, asset: USDC, amount: 5909.689304, tx: 5ezKZQ69rRjcAKdypWehRTmD5kbH38nvNAMk45vbk15wSpzf93AzTR7Y18H5FHSZoa637AUSanDoWVHZQTy1m8Yf, time: 2026-12-17T19:58:21Z, verified: oak}
  - {from: a9z, to: r5i, asset: USDC, amount: 8486.589304, tx: hV6zXEKQqFzwSrt2i4xV1gfTHSTZ7WhyDGYcnxSMeWRFiCvMop9e8g3ANPCTvhgtbV3cNNHkxGFo595H4z4iaVE, time: 2026-12-17T19:58:45Z, verified: oak}
```

The vault-to-attacker edge is dated to the analyst's "vault was down to \$162 at 19:30 UTC" and its time is an upper bound; the drain ran over about 36 hours of transactions. The 7rNo and 9Zmk wallets also send USDC to many other addresses that OAK did not follow. The sampled outflows (about 103K USDC) are a small part of the total. Where the rest went: undisclosed.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/bencirc/status/2133651105376796874>
- **Source type:** independent-researcher
- **Confidence:** reported
- **Evidence:** One post by the CEO of an on-chain monitoring company (Circular), published the same day, describes the mechanism and gives the program, vault and wallet addresses. OAK has not decompiled the v1 program, so the order-expiry fee path that moves the balance rests on the analyst's account. OAK confirmed on-chain that the two named wallets moved USDC at the stated times. Not established: the vault address in full, the program's source-level cause, any official Drift statement, total USDC taken by each wallet, and the attacker's identity. No second source is cited.

## Public references

- `[bencirc2026]` — Circular CEO (X), "Drift protocol has just been hacked for \$540k on @solana" (2026-12-17): <https://x.com/bencirc/status/2133651105376796874>
- `[bencirc22026]` — same author (X), warning to v1 users (2026-12-17): <https://x.com/bencirc/status/2133603439007666499>
- Related, different incident: [`examples/2026-04-drift-protocol-durable-nonces-dprk.md`](2026-04-drift-protocol-durable-nonces-dprk.md) (Drift v2 admin takeover).
