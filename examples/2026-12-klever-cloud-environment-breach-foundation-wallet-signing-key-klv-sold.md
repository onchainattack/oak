# Klever — an attacker in part of Klever's cloud environment took the signing key of one Foundation operational wallet and sold ~67.76M KLV — Klever Blockchain / KLV — 2026-12-02

**Loss:** **~\$20,000** per SlowMist's hacked-incident tracker (relayed; the page gives the figure and the method "Private Key Leakage"). Klever's own figure is a token amount: "approximately 67.76 million KLV" moved and "sold it on the market", and it says "final loss accounting is still in progress". Klever gives no dollar figure, and OAK found no source for the KLV price at the time, so the dollar value is SlowMist's only. No recovery, freeze or return is reported. Klever says it found "no evidence of direct impact to user funds or user accounts".

**OAK Techniques observed:** **OAK-T11.014** (Operator Privileged-Key Compromise — *primary, operator-stated*. The attacker held the signing key of one operational Klever Foundation wallet and used it as the chain allows: a valid signature sent a plain KLV transfer. Nothing on the chain was bypassed. The load-bearing defect is that one key, reachable from a cloud environment, could move ~67.76M KLV in one transaction. See [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md)). **OAK-T15.004** (Operator-Side Credential Compromise — the entry: Klever says the attacker "gained access to a portion of our cloud environment" and that "the cloud credentials involved have been disabled". How the access was gained, and how the key was stored there, is undisclosed. See [`techniques/T15.004-operator-credential-compromise.md`](../techniques/T15.004-operator-credential-compromise.md)).

**Attribution:** **unattributed.** Klever names no attacker. OAK's trace gives the receiving address below; no source links it to any person or group.

**Key teaching point:** **A signing key for a wallet that can move tens of millions of tokens must not be readable from a cloud environment that a stolen credential can reach.** Klever's own account is that the protocol and consensus were not at fault; the weak point was where an operational key lived. A per-transaction cap or a second approver enforced outside that cloud account would have turned one stolen key into a blocked transfer.

## Summary

On 2026-12-02 an attacker used access to part of Klever's cloud environment to obtain the signing key of one operational Klever Foundation wallet. Klever says the attacker moved about 67.76 million KLV from that wallet and sold it, and that this selling drove the sharp fall in the KLV price. OAK's trace of the Klever chain (`api.mainnet.klever.org`) finds a single transfer of 67,762,509.794084 KLV at 12:52:16 UTC that matches that amount, from a wallet that had just sent out a run of other tokens. The recipient swapped part of it through a router contract and sent most of the rest to a small set of other addresses. Klever published its statement at 20:31:51 UTC on the same day (post timestamp read by OAK) and says the entry point is closed and the cloud credentials disabled. The entry point, the cloud product, and how the key was stored are undisclosed. SlowMist lists the incident as "Private Key Leakage" at ~\$20,000.

## Timeline (UTC)

Stages: **Entry** (cloud environment, undisclosed) → **Take** (signing key) → **Money** (transfer, swaps, onward addresses) → **Response**. Times for the on-chain rows come from block timestamps on the Klever API, read by OAK on 2026-12-09; the entry time is undisclosed. The wallet identification is OAK's: Klever has not published the wallet address.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-02 (undisclosed) | An attacker gains access to "a portion of our cloud environment" (Klever). The route in, the account used and the time are not published. | **T15.004** |
| Before 2026-12-02 12:49 (undisclosed) | The attacker obtains "the signing key of one operational Klever Foundation wallet" (Klever). Where the key was stored in the environment is not published. | **T11.014** |
| 2026-12-02 12:49:04 | The wallet [`klv1cq5ayj6r7g4mx279jwl34m94l2raxv62wfwe8t24nl6u22te80wqc3fsfc`](https://kleverscan.org/account/klv1cq5ayj6r7g4mx279jwl34m94l2raxv62wfwe8t24nl6u22te80wqc3fsfc) sends 1 KLV ([`ffb2b3adc35530856a6ed1f005e601d39267f0d6551bcff628a3426e5e3d6f96`](https://kleverscan.org/transaction/ffb2b3adc35530856a6ed1f005e601d39267f0d6551bcff628a3426e5e3d6f96)), then one transfer per token of its other holdings from 12:50:32 to 12:51:52 (for example 100,000 CREDIT-KH1Q, 10,611.894801 KFI, 10,467 MOTO-2XES), all to the receiver below. Traced by OAK. | **T11.014** |
| 2026-12-02 12:52:16 | The wallet sends 67,762,509.794084 KLV to [`klv1n8sma7jtxenfy9kumwl4zsveknglkk4qme2hvxh0sur2fmn45t8sedw75j`](https://kleverscan.org/account/klv1n8sma7jtxenfy9kumwl4zsveknglkk4qme2hvxh0sur2fmn45t8sedw75j) in tx [`9c3f853b2bd1f72dde907329ad476d4625e7e121d4f36b3609e6a62399a2dcd3`](https://kleverscan.org/transaction/9c3f853b2bd1f72dde907329ad476d4625e7e121d4f36b3609e6a62399a2dcd3), block 34811603, signed once by the wallet's own key. The amount matches Klever's "approximately 67.76 million KLV"; OAK identifies it as the theft by that match and by the sweep of other tokens in the minutes before. The wallet's KLV balance is now 0. | **T11.014** |
| 2026-12-02 12:55:44 → 16:26:40 | The receiver makes 29 smart-contract calls, each sending KLV (11,261,000 KLV in total) to a router contract ([`klv1qqqqqqqqqqqqqpgqu34l5t0w5qjajuk5w7j9jy4rxxhj974rx04sdw565h`](https://kleverscan.org/account/klv1qqqqqqqqqqqqqpgqu34l5t0w5qjajuk5w7j9jy4rxxhj974rx04sdw565h) and a second contract [`klv1qqqqqqqqqqqqqpgqas5ev8kueyg2vfjd6wplr2kk0fl659353dhs65xpqc`](https://kleverscan.org/account/klv1qqqqqqqqqqqqqpgqas5ev8kueyg2vfjd6wplr2kk0fl659353dhs65xpqc)); the first call, `multiPairSwap`, is tx [`69022ba115e44d96fa20f68bb213516f92ea0040d589ad3cb5cd8102308d1730`](https://kleverscan.org/transaction/69022ba115e44d96fa20f68bb213516f92ea0040d589ad3cb5cd8102308d1730). The receiver got back USDT-23V8, USDC-1LN4, WETH-EFBC and WBTC-3FB5 (raw units 3114935416, 504070072, 16197414, 830931; token decimals not checked). OAK does not know which pools these were or what they paid in dollars. | — |
| 2026-12-02 13:26:48 → 15:41:44 | The receiver sends 26 transfers of 2,000,000 KLV each (52,000,000 KLV) to [`klv1mze8adca3ekcgqr3kr8eswf7g7uhh5e3hlhvdrsnlg8qdy3em5wqy0rue2`](https://kleverscan.org/account/klv1mze8adca3ekcgqr3kr8eswf7g7uhh5e3hlhvdrsnlg8qdy3em5wqy0rue2), first tx [`504237ebd6d2d2b2a209e66bfe3e5fb7849414d18c27ec583c49b59205c329d5`](https://kleverscan.org/transaction/504237ebd6d2d2b2a209e66bfe3e5fb7849414d18c27ec583c49b59205c329d5). That address has 150,147 transactions and is unlabelled. Between 14:13:36 and 14:19:40 it sent four 2,000,000 KLV transfers back to the receiver (8,000,000 KLV; first [`9d4304d40e84106ff11fac59c478668dfd43ce402bb29710673159433d927dec`](https://kleverscan.org/transaction/9d4304d40e84106ff11fac59c478668dfd43ce402bb29710673159433d927dec)). | — |
| 2026-12-02 15:51:00 and 16:09:08 | The receiver sends 2,500,000 KLV ([`ff27e52c1e85a71f7f7a9bea35cb887418b7d0f65677b193f60c60ab991575cc`](https://kleverscan.org/transaction/ff27e52c1e85a71f7f7a9bea35cb887418b7d0f65677b193f60c60ab991575cc)) to [`klv1g5j004z0rz7aef4gught2ryy230rutkl8gxq03ex7de7tqlt72ts8cq0fu`](https://kleverscan.org/account/klv1g5j004z0rz7aef4gught2ryy230rutkl8gxq03ex7de7tqlt72ts8cq0fu) and 10,000,000 KLV ([`ebcaf651cefdcb74796331e0e5c9e52b8b56c6e3512d2c970c5e9c39bd57a53f`](https://kleverscan.org/transaction/ebcaf651cefdcb74796331e0e5c9e52b8b56c6e3512d2c970c5e9c39bd57a53f)) to [`klv1kr7cttjz52fm50fxrkc4h3fchsuwwrx73y0vum9nz3uuswj7se9qdkhtr7`](https://kleverscan.org/account/klv1kr7cttjz52fm50fxrkc4h3fchsuwwrx73y0vum9nz3uuswj7se9qdkhtr7). Each forwards almost the whole amount within minutes to [`klv17f520wyaamzqxm5cu3vaaapspzcwlm6mng48gx3nsftw69pml7mq4wa3us`](https://kleverscan.org/account/klv17f520wyaamzqxm5cu3vaaapspzcwlm6mng48gx3nsftw69pml7mq4wa3us) (tx [`bff97da21d455fbb0440590f4427021fc81c73fb6263ed476094927033368509`](https://kleverscan.org/transaction/bff97da21d455fbb0440590f4427021fc81c73fb6263ed476094927033368509) and [`1ae3c5e22b37acc4a22e880b5a12d536241f83cdbf430e7328142092b6b42758`](https://kleverscan.org/transaction/1ae3c5e22b37acc4a22e880b5a12d536241f83cdbf430e7328142092b6b42758)), an unlabelled address with 34,476 transactions. Whether these are exchange deposit addresses is not established. | — |
| 2026-12-02 20:31:51 | Klever posts its statement on X: it "identified and contained a security incident", says "The entry point has been closed, and the cloud credentials involved have been disabled", and lists forensics, credential rotation, re-keying the affected wallet, tracing the funds, contact with exchanges and law enforcement. | response |

Key addresses:

- Victim wallet (matched by OAK, not published by Klever) — [`klv1cq5ayj6r7g4mx279jwl34m94l2raxv62wfwe8t24nl6u22te80wqc3fsfc`](https://kleverscan.org/account/klv1cq5ayj6r7g4mx279jwl34m94l2raxv62wfwe8t24nl6u22te80wqc3fsfc)
- Receiver of the theft — [`klv1n8sma7jtxenfy9kumwl4zsveknglkk4qme2hvxh0sur2fmn45t8sedw75j`](https://kleverscan.org/account/klv1n8sma7jtxenfy9kumwl4zsveknglkk4qme2hvxh0sur2fmn45t8sedw75j)
- Router contract used for the swaps — [`klv1qqqqqqqqqqqqqpgqu34l5t0w5qjajuk5w7j9jy4rxxhj974rx04sdw565h`](https://kleverscan.org/account/klv1qqqqqqqqqqqqqpgqu34l5t0w5qjajuk5w7j9jy4rxxhj974rx04sdw565h); second contract [`klv1qqqqqqqqqqqqqpgqas5ev8kueyg2vfjd6wplr2kk0fl659353dhs65xpqc`](https://kleverscan.org/account/klv1qqqqqqqqqqqqqpgqas5ev8kueyg2vfjd6wplr2kk0fl659353dhs65xpqc)
- Onward address, 52,000,000 KLV received, 8,000,000 returned — [`klv1mze8adca3ekcgqr3kr8eswf7g7uhh5e3hlhvdrsnlg8qdy3em5wqy0rue2`](https://kleverscan.org/account/klv1mze8adca3ekcgqr3kr8eswf7g7uhh5e3hlhvdrsnlg8qdy3em5wqy0rue2)
- Forwarding addresses — [`klv1g5j004z0rz7aef4gught2ryy230rutkl8gxq03ex7de7tqlt72ts8cq0fu`](https://kleverscan.org/account/klv1g5j004z0rz7aef4gught2ryy230rutkl8gxq03ex7de7tqlt72ts8cq0fu), [`klv1kr7cttjz52fm50fxrkc4h3fchsuwwrx73y0vum9nz3uuswj7se9qdkhtr7`](https://kleverscan.org/account/klv1kr7cttjz52fm50fxrkc4h3fchsuwwrx73y0vum9nz3uuswj7se9qdkhtr7)
- Their shared destination — [`klv17f520wyaamzqxm5cu3vaaapspzcwlm6mng48gx3nsftw69pml7mq4wa3us`](https://kleverscan.org/account/klv17f520wyaamzqxm5cu3vaaapspzcwlm6mng48gx3nsftw69pml7mq4wa3us)

## Fund flow

Traced by OAK on 2026-12-09 with the Klever mainnet API (`api.mainnet.klever.org`, keyless), checked against Kleverscan links. KLV has 6 decimals. The amounts are KLV unless stated. The scan covered transfers of 1,000,000 KLV or more on 2026-12-02 and every transaction sent by the receiver on that day, so smaller transfers and the later movements of `klv17f520wyaamzqxm5cu3vaaapspzcwlm6mng48gx3nsftw69pml7mq4wa3us` are not covered. The receiver's outflows total 75,761,000 KLV, 8,000,000 more than the theft; the four 2,000,000 KLV returns from `klv1mze8adca…` account for the difference.

```oak-flow
as_of: 2026-12-09T12:00Z
nodes:
  - {id: vic, chain: klever, address: klv1cq5ayj6r7g4mx279jwl34m94l2raxv62wfwe8t24nl6u22te80wqc3fsfc, role: victim-hot-wallet, label: "Foundation operational wallet (matched by amount)"}
  - {id: rcv, chain: klever, address: klv1n8sma7jtxenfy9kumwl4zsveknglkk4qme2hvxh0sur2fmn45t8sedw75j, role: attacker-receiver, label: "Receiver"}
  - {id: rtr, chain: klever, address: klv1qqqqqqqqqqqqqpgqu34l5t0w5qjajuk5w7j9jy4rxxhj974rx04sdw565h, role: dex, label: "Swap router contract"}
  - {id: m, chain: klever, address: klv1mze8adca3ekcgqr3kr8eswf7g7uhh5e3hlhvdrsnlg8qdy3em5wqy0rue2, role: unknown, label: "Unlabelled onward address"}
  - {id: g5, chain: klever, address: klv1g5j004z0rz7aef4gught2ryy230rutkl8gxq03ex7de7tqlt72ts8cq0fu, role: intermediary, label: "Forwarder 1"}
  - {id: kr, chain: klever, address: klv1kr7cttjz52fm50fxrkc4h3fchsuwwrx73y0vum9nz3uuswj7se9qdkhtr7, role: intermediary, label: "Forwarder 2"}
  - {id: dst, chain: klever, address: klv17f520wyaamzqxm5cu3vaaapspzcwlm6mng48gx3nsftw69pml7mq4wa3us, role: unknown, label: "Unlabelled destination"}
edges:
  - {from: vic, to: rcv, asset: KLV, amount: 67762509.794084, tx: 9c3f853b2bd1f72dde907329ad476d4625e7e121d4f36b3609e6a62399a2dcd3, time: 2026-12-02T12:52:16Z, technique: T11.014, verified: oak}
  - {from: rcv, to: rtr, asset: KLV, amount: 11261000, tx: 69022ba115e44d96fa20f68bb213516f92ea0040d589ad3cb5cd8102308d1730, time: 2026-12-02T12:55:44Z, verified: oak}
  - {from: rcv, to: m, asset: KLV, amount: 52000000, tx: 504237ebd6d2d2b2a209e66bfe3e5fb7849414d18c27ec583c49b59205c329d5, time: 2026-12-02T13:26:48Z, verified: oak}
  - {from: m, to: rcv, asset: KLV, amount: 8000000, tx: 9d4304d40e84106ff11fac59c478668dfd43ce402bb29710673159433d927dec, time: 2026-12-02T14:13:36Z, verified: oak}
  - {from: rcv, to: g5, asset: KLV, amount: 2500000, tx: ff27e52c1e85a71f7f7a9bea35cb887418b7d0f65677b193f60c60ab991575cc, time: 2026-12-02T15:51:00Z, verified: oak}
  - {from: g5, to: dst, asset: KLV, amount: 2499996.9, tx: bff97da21d455fbb0440590f4427021fc81c73fb6263ed476094927033368509, time: 2026-12-02T15:53:40Z, verified: oak}
  - {from: rcv, to: kr, asset: KLV, amount: 10000000, tx: ebcaf651cefdcb74796331e0e5c9e52b8b56c6e3512d2c970c5e9c39bd57a53f, time: 2026-12-02T16:09:08Z, verified: oak}
  - {from: kr, to: dst, asset: KLV, amount: 9999996.9, tx: 1ae3c5e22b37acc4a22e880b5a12d536241f83cdbf430e7328142092b6b42758, time: 2026-12-02T16:12:40Z, verified: oak}
```

Funds snapshot (read 2026-12-09): the victim wallet holds 0 KLV; the receiver holds 667.856371 KLV and a handful of small token balances. `klv17f520wyaamzqxm5cu3vaaapspzcwlm6mng48gx3nsftw69pml7mq4wa3us` holds 226,211,058.79672 KLV, far more than the theft, so it is a pooled address that mixes other funds; OAK does not treat its balance as stolen funds.

## Root-cause evidence

- **Technique:** OAK-T11.014
- **Source:** <https://x.com/klever_org/status/2128225655435260049>; <https://hacked.slowmist.io/>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** The mechanism rests on Klever's own statement: "An attacker gained access to a portion of our cloud environment and obtained the signing key of one operational Klever Foundation wallet. They transferred approximately 67.76 million KLV from that wallet and sold it on the market." The operator also says "no evidence of an exploit of the Klever Blockchain protocol or its consensus" and "This incident did not involve users' private keys" (OAK reads the post as written; the second quote's apostrophe is dropped). OAK's trace on the Klever chain is consistent with it: one single-signature transfer of 67,762,509.794084 KLV out of a wallet that had just been swept of other tokens. SlowMist's tracker lists the incident as "Private Key Leakage" at ~\$20,000 (read through a summarising fetch, so relayed). Not published: how the cloud access was gained, which cloud product and account, where and how the key was stored, the wallet address, the sale venues, and the final loss. OAK matched the wallet by amount and by the same-hour token sweep; Klever has not confirmed that address.

## Mitigations tied to this case

- **Signing keys outside the cloud account that a stolen credential can reach** (OAK-M37 HSM/MPC custody, OAK-M15 threshold signing with operator separation). Keep the operational wallet key in an HSM or an MPC quorum whose approval policy lives outside the cloud account, so that access to the environment does not yield a usable key. This breaks the step "obtained the signing key" in this incident.
- **Per-transaction and per-day caps on operational wallets** (OAK-M38 time-windowed withdrawal limits, OAK-M11 rate limiting). A cap enforced by the signer would have refused a single 67.76M KLV transfer and forced the attacker to try many small ones, which an alert can catch. This is the control that would have limited the sale that moved the market.
- **Alert on any outflow from a Foundation wallet** (OAK-M39 watcher network). The first transfer was a 1 KLV test at 12:49:04, followed by token transfers, three minutes before the main one. An alert on a first transfer after a long quiet period leaves time to act; Klever's statement came 7 hours 39 minutes after the main transfer.

## Open questions

- The cloud product, the credential or session used, and how long the attacker had access.
- How the signing key was stored (plaintext, a secrets manager, or something else), and why one wallet key could move this amount.
- The address of the affected Foundation wallet, as Klever sees it. OAK's match is by amount.
- Where the 11.261M KLV swap went and what it paid; whether the three destination addresses belong to exchanges.
- The loss in dollars: SlowMist's ~\$20,000 has no price source behind it in the pages OAK could read.
- Whether any funds were frozen or recovered.

## Public references

- `[kleverx2026]` — Klever Blockchain (@klever_org), "Klever Blockchain Security Incident: December 2, 2026" (2026-12-02): <https://x.com/klever_org/status/2128225655435260049>
- `[slowmist2026]` — SlowMist Hacked, Klever (KLV) entry, 2026-12-02: <https://hacked.slowmist.io/>
- `[kleverapi2026]` — Klever mainnet API, transaction and address queries read by OAK on 2026-12-09: <https://api.mainnet.klever.org/v1.0/transaction/9c3f853b2bd1f72dde907329ad476d4625e7e121d4f36b3609e6a62399a2dcd3>
