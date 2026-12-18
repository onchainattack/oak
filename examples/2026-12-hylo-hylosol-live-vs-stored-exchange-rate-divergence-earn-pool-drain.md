# Hylo — a protocol that valued hyloSOL at a live staking-pool rate, which a 25,000 SOL donation pushed 13% above its stored rate, let one wallet sell inflated hyloSOL to it in 11 flash-loan rounds and burn 78% of its Earn Pool — Hylo / Solana — 2026-12-11

**Loss:** **~9.86M hyUSD** burned from the Earn Pool ("a loss of approximately 9.86M hyUSD from the Earn Pool", Hylo). GoPlus put the loss at "approximately \$9.86 million"; Hylo's own split of the 9.86M hyUSD, relayed by Bitquery (read through a summarising fetch, so not quoted), is \$5.19M to the attacker, \$2.68M in fees to Hylo, \$1.61M to hyloSOL holders and \$0.38M in fees, costs and price impact. Bitquery counts 9,863,670 hyUSD, 78% of the Earn Pool (12.66M hyUSD before, 2.89M after). Not recovered as of 2026-12-18: undisclosed in the sources read. Hylo offered a 10% bounty if 90% of the funds came back within 48 hours; Bitquery's last check found nothing returned.

**OAK Techniques observed:** **OAK-T9.001** (Oracle Price Manipulation — *primary, closest fit*. The price Hylo used for hyloSOL came from a live exchange rate read from the staking pool, and the attacker moved that rate by transferring 25,000 SOL into the pool's cash without minting hyloSOL, pushing it from 1.0895 to 1.2309 SOL per token (Bitquery's reading). The control that would have stopped it is a bound between the live and the stored rate. The price source was moved by a donation, not by trading on a venue, so the fit is loose; see `TAXONOMY-GAPS.md` if a Technique for live-versus-stored rate desynchronisation is wanted. See [`techniques/T9.001-oracle-price-manipulation.md`](../techniques/T9.001-oracle-price-manipulation.md)). **OAK-T9.016** (Contract Accounting / State-Invariant Flaw — *secondary*: the protocol kept two rates for one asset and did not reconcile them; GoPlus: "The protocol used two exchange rates: a live rate from the staking pool and a reference rate saved at the beginning of each epoch." See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md)). **OAK-T9.002** (Flash-Loan-Enabled Exploit — *secondary, operator-stated*: "11 flash loan transactions originating from a single wallet over a 12-second period". See [`techniques/T9.002-flash-loan-enabled-exploit.md`](../techniques/T9.002-flash-loan-enabled-exploit.md)).

**Attribution:** **unattributed** (Solana wallet [`7FLVBYpdyw8oXjzRSjAGKwfzumE5GjY6y9WM5xqMFoXE`](https://solscan.io/account/7FLVBYpdyw8oXjzRSjAGKwfzumE5GjY6y9WM5xqMFoXE) and Ethereum consolidation address [`0x076e8513e62c7779f0d6a97b59e6ae10d418b4a3`](https://etherscan.io/address/0x076e8513e62c7779f0d6a97b59e6ae10d418b4a3) are named by GoPlus; no identity is given by any source).

**Key teaching point:** **When a protocol keeps both a live and a stored rate for the same asset, every value-moving path must refuse to run when the two differ by more than a set bound.** Here the live rate could be moved by anyone with SOL to donate, and the stored rate only caught up at the next epoch, so a 13% gap was open to anyone for as long as the epoch ran.

## Summary

On 2026-12-11 an attacker, who had moved about \$875,000 from Ethereum to Solana in the hours before, ran 11 flash-loan transactions from one wallet over 12 seconds. According to Hylo, the attacker exploited "a pricing divergence between the live and stored exchange rates for hyloSOL". GoPlus describes the mechanism as flash-loan deposits and withdrawals in the staking pool that moved the live rate about 13% above the stored one. Bitquery's reading of the transactions adds the step that created the gap: a plain 25,000 SOL transfer into the pool. Hylo then paid for the attacker's hyloSOL at the inflated rate and covered the difference by burning hyUSD from the Earn Pool. Hylo paused the protocol at 22:29 UTC and posted a preliminary report on X. The attacker bridged the proceeds to Ethereum, consolidated 4,169 ETH, and on 2026-12-12 moved 1,428 ETH through a swap to USDS into the Sky savings vault. The Hylo post-mortem, if any, is not in the sources read.

## Timeline (UTC)

**Flaw** (two rates for one asset) → **Preparation** (funding) → **Execution** (donation, 11 rounds) → **Money** (bridge back, consolidation, USDS) → **Response** (pause, bounty). Attack times are from Hylo and from OAK's read of the two transactions below; funding and cash-out times are traced by OAK.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-11 (introduction date undisclosed) | Hylo valued hyloSOL with a live rate from the staking pool and kept a reference rate saved at the start of each epoch. The reference rate was not updated until the next epoch (GoPlus). | **T9.016** |
| 2026-12-11 17:56 to 19:16 | Ethereum address `0x076e8513e62c7779f0d6a97b59e6ae10d418b4a3` swapped DAI for USDT in three steps (traced by OAK: 25,000, 200,000 and 650,000 DAI against USDT, e.g. tx [`0x0a681fa3e1c570eb4739ef8fe94ad33f074bb12724608d01adb12ff237ea325c`](https://etherscan.io/tx/0x0a681fa3e1c570eb4739ef8fe94ad33f074bb12724608d01adb12ff237ea325c)) and sent the USDT to `0x4cd00e387622c35bddb9b4c962c136462338bc31` (traced by OAK; the label of that address is undisclosed). Bitquery: the USDT, about \$875K, was bridged to Solana through Relay. Hylo: the wallet was funded "several hours prior to the incident". | — |
| 2026-12-11 22:16:29, tx [`4dmEz8gnRSzfTBxCioZ7c1jwsA4jVkNqpgNGUPWJkQ2uxcpBhxTUtfmVg5a5dBg43xLJBhiLFCogD7XaeqRzzBtN`](https://solscan.io/tx/4dmEz8gnRSzfTBxCioZ7c1jwsA4jVkNqpgNGUPWJkQ2uxcpBhxTUtfmVg5a5dBg43xLJBhiLFCogD7XaeqRzzBtN) | Step 1 (Bitquery): deposit of 192,486 SOL into the hyloSOL staking pool and withdrawal of its staked SOL, leaving mostly cash in the pool. Traced by OAK: tx is from the attacker wallet, block time 22:16:29. | **T9.002**, T9.016 |
| 2026-12-11 22:16:29, tx [`2WqFMpXzFYpkFyEaimmNz9ZCEhwP5swWQWt63Zs3ftkbvud6BM8XQehZ3a6yVjTrXCD3Vhi4ipgR39QcQQmjtXsk`](https://solscan.io/tx/2WqFMpXzFYpkFyEaimmNz9ZCEhwP5swWQWt63Zs3ftkbvud6BM8XQehZ3a6yVjTrXCD3Vhi4ipgR39QcQQmjtXsk) | Step 2 (Bitquery): a plain transfer of 25,000 SOL into the pool's cash with no hyloSOL minted; the live rate rose from 1.0895 to 1.2309 SOL (+13%). | **T9.001** |
| 2026-12-11 22:16:29 to 22:16:41 | Step 3: eleven rounds in which Hylo bought hyloSOL from the attacker at the inflated live rate; each round burned 0.80M to 1.05M hyUSD from the Earn Pool (Bitquery). One sample round, tx [`51S34kQyDsbYHUWDb3TTdxoNoymUVQRPPtHr8hSTFFR8bMqiybCJ7XXHbfrCRheqpUZcUNEEpHUzt5AMonzdzZZz`](https://solscan.io/tx/51S34kQyDsbYHUWDb3TTdxoNoymUVQRPPtHr8hSTFFR8bMqiybCJ7XXHbfrCRheqpUZcUNEEpHUzt5AMonzdzZZz). The other signatures of the 11 are undisclosed in the sources read. | **T9.001**, T9.002 |
| 2026-12-11 22:21 to 22:42 | The attacker's SOL was converted to ETH and returned to Ethereum over Relay in 36 transfers totalling 105,556 SOL (Bitquery). Traced by OAK: `0x151355702244245a88d00ae2ce6c9d2d1d6b31ae` sent 10 ETH, 1,000 ETH and 3,159.36471014 ETH to `0x076e8513e62c7779f0d6a97b59e6ae10d418b4a3` between 22:40:59 and 22:42:35. | — |
| 2026-12-11 22:29 | Hylo's emergency pause was activated, 13 minutes after the attack began. | response |
| 2026-12-12 03:39 | Hylo offered a 10% white-hat bounty in an on-chain message to the wallet, tx [`RmJ5AgSZvZArboS8oSzopDXuQF3QsaLDdL4hdJwJ2zx5kJDvc2a747N4NKNLWqNz1GiyPgMGfapdMBZwEfz4T2b`](https://solscan.io/tx/RmJ5AgSZvZArboS8oSzopDXuQF3QsaLDdL4hdJwJ2zx5kJDvc2a747N4NKNLWqNz1GiyPgMGfapdMBZwEfz4T2b): no further action if 90% came back within 48 hours, otherwise legal action with law enforcement and centralized exchanges. Time is the post time of the X announcement. | response |
| 2026-12-12 07:58:11 and 08:03:23 | `0x076e8513e62c7779f0d6a97b59e6ae10d418b4a3` sent 1 ETH ([`0x3a8764bc27e46ee1b09b79e07f39bc322cae541479250ccb65ac1407a82aa3a5`](https://etherscan.io/tx/0x3a8764bc27e46ee1b09b79e07f39bc322cae541479250ccb65ac1407a82aa3a5)) and 1,427 ETH ([`0xb69f3799d12958112e9fdd3d70545ecde15a5fa542e7b5731e7a5b288a3d2891`](https://etherscan.io/tx/0xb69f3799d12958112e9fdd3d70545ecde15a5fa542e7b5731e7a5b288a3d2891)) to `0x22280a2c4e20d3c70b934dc37f38e5359cb2e138`. Address-poisoning lookalikes (zero-value and fake-token transfers from addresses ending `e138`) hit the consolidation address in the same hours; not part of the theft. | — |
| 2026-12-12 13:07:35, tx [`0x80d7ae0493063c06a46f91b92690c9fb35c3c03f9388da9af028994394b3baf6`](https://etherscan.io/tx/0x80d7ae0493063c06a46f91b92690c9fb35c3c03f9388da9af028994394b3baf6) | `0x22280a2c4e20d3c70b934dc37f38e5359cb2e138` sent 1,428.01999272 ETH to `0x0000000000bbf5c5fd284e657f01bd000933c96d` (traced by OAK); USDS 2,082,804.39421383 came back in tx [`0x5d1a29f3b823f2c5a4b1c6e43bf0dce4138a4f1dccffcb58fcd1d934d6f889ff`](https://etherscan.io/tx/0x5d1a29f3b823f2c5a4b1c6e43bf0dce4138a4f1dccffcb58fcd1d934d6f889ff). PeckShield: swapped and "deposited into" Sky. | — |
| 2026-12-12 14:00:35, tx [`0xb9fb3bc6181f8af57b3be17201948f47438cdddadc5754beb532683fa0a04d4e`](https://etherscan.io/tx/0xb9fb3bc6181f8af57b3be17201948f47438cdddadc5754beb532683fa0a04d4e) | The 2,082,804.39421383 USDS went to `0xa3931d71877c0e7a3148cb7eb4463524fec27fbd` and 1,860,449.07412874 SUSDS was received (traced by OAK). On 2026-12-14 14:26:59 that SUSDS was burned for 2,083,233.98310967 USDS ([`0xbde46225056ec6820c7883d3d1be40f67c130d9717210b6c405fd55f00c1fe5f`](https://etherscan.io/tx/0xbde46225056ec6820c7883d3d1be40f67c130d9717210b6c405fd55f00c1fe5f)), 10,000 USDS went to `0xf99f08f69f45541222429aec99315630639bd81b`, and on 2026-12-17 21:58:35 2,073,233.98310967 USDS was deposited again ([`0xbeb691cb105afc031a4c6b2e7a6da2e97fbef49cd207a90cdacc0be35e12fc4f`](https://etherscan.io/tx/0xbeb691cb105afc031a4c6b2e7a6da2e97fbef49cd207a90cdacc0be35e12fc4f)). | — |

Key addresses:

- Attacker, Solana — [`7FLVBYpdyw8oXjzRSjAGKwfzumE5GjY6y9WM5xqMFoXE`](https://solscan.io/account/7FLVBYpdyw8oXjzRSjAGKwfzumE5GjY6y9WM5xqMFoXE)
- Attacker consolidation, Ethereum — [`0x076e8513e62c7779f0d6a97b59e6ae10d418b4a3`](https://etherscan.io/address/0x076e8513e62c7779f0d6a97b59e6ae10d418b4a3)
- Bridge receiver, Ethereum (forwarded 4,169.36471014 ETH, traced by OAK) — [`0x151355702244245a88d00ae2ce6c9d2d1d6b31ae`](https://etherscan.io/address/0x151355702244245a88d00ae2ce6c9d2d1d6b31ae)
- Onward holder of the 1,428 ETH — [`0x22280a2c4e20d3c70b934dc37f38e5359cb2e138`](https://etherscan.io/address/0x22280a2c4e20d3c70b934dc37f38e5359cb2e138)
- Vault that received the USDS — [`0xa3931d71877c0e7a3148cb7eb4463524fec27fbd`](https://etherscan.io/address/0xa3931d71877c0e7a3148cb7eb4463524fec27fbd) (identity is OAK's reading of the transfer pattern, not a source label)
- hyUSD mint — [`5YMkXAYccHSGnHn9nob9xEvv6Pvka9DZWH7nTbotTu9E`](https://solscan.io/token/5YMkXAYccHSGnHn9nob9xEvv6Pvka9DZWH7nTbotTu9E)
- Earn Pool vault, Solana (Bitquery) — [`5YrRAQag9BbJkauDtJkd1vsTquXT6N46oU8rJ66GDxHd`](https://solscan.io/account/5YrRAQag9BbJkauDtJkd1vsTquXT6N46oU8rJ66GDxHd)
- hyloSOL pool cash, Solana (Bitquery; as written there) — [`rz5G8P4tMbUS9NjwJbbbWMZqrCWEZGV3VmkNdNSn7s9`](https://solscan.io/account/rz5G8P4tMbUS9NjwJbbbWMZqrCWEZGV3VmkNdNSn7s9)

## Fund flow

Ethereum legs are traced by OAK with `tools/explorer.py` as of 2026-12-18. The Solana attack legs are not drawn: the explorer's public Solana RPC rate-limited OAK's read, and the burned hyUSD is a burn, not a transfer to the attacker.

```oak-flow
as_of: 2026-12-18T00:00Z
nodes:
  - {id: rcv, chain: ethereum, address: 0x151355702244245a88d00ae2ce6c9d2d1d6b31ae, role: bridge, label: "Relay bridge receiver"}
  - {id: atk, chain: ethereum, address: 0x076e8513e62c7779f0d6a97b59e6ae10d418b4a3, role: attacker-holding, label: "Attacker consolidation address"}
  - {id: hld, chain: ethereum, address: 0x22280a2c4e20d3c70b934dc37f38e5359cb2e138, role: attacker-holding, label: "Onward holder"}
  - {id: swp, chain: ethereum, address: 0x0000000000bbf5c5fd284e657f01bd000933c96d, role: dex, label: "Swap counterparty (ETH to USDS)"}
  - {id: vlt, chain: ethereum, address: 0xa3931d71877c0e7a3148cb7eb4463524fec27fbd, role: unknown, label: "USDS savings vault (OAK reading)"}
edges:
  - {from: rcv, to: atk, asset: ETH, amount: 10, tx: 0xc1a6fa66c426727ca74f3b83e1dbf9c0e96a409268129016f1baa059326101e7, time: 2026-12-11T22:40:59Z, verified: oak}
  - {from: rcv, to: atk, asset: ETH, amount: 1000, tx: 0xca80c5c2026d7ac5fbe826a0a869af72489987d96fe67dbb380e2b3ac939b061, time: 2026-12-11T22:41:47Z, verified: oak}
  - {from: rcv, to: atk, asset: ETH, amount: 3159.36471014, tx: 0xda156db115241830bb44117f8d7219bd4ef0286c2d729e6c0fbe48a3bafba238, time: 2026-12-11T22:42:35Z, verified: oak}
  - {from: atk, to: hld, asset: ETH, amount: 1, tx: 0x3a8764bc27e46ee1b09b79e07f39bc322cae541479250ccb65ac1407a82aa3a5, time: 2026-12-12T07:58:11Z, verified: oak}
  - {from: atk, to: hld, asset: ETH, amount: 1427, tx: 0xb69f3799d12958112e9fdd3d70545ecde15a5fa542e7b5731e7a5b288a3d2891, time: 2026-12-12T08:03:23Z, verified: oak}
  - {from: hld, to: swp, asset: ETH, amount: 1428.01999272, tx: 0x80d7ae0493063c06a46f91b92690c9fb35c3c03f9388da9af028994394b3baf6, time: 2026-12-12T13:07:35Z, verified: oak}
  - {from: hld, to: vlt, asset: USDS, amount: 2082804.39421383, tx: 0xb9fb3bc6181f8af57b3be17201948f47438cdddadc5754beb532683fa0a04d4e, time: 2026-12-12T14:00:35Z, verified: oak}
  - {from: vlt, to: hld, asset: USDS, amount: 2083233.98310967, tx: 0xbde46225056ec6820c7883d3d1be40f67c130d9717210b6c405fd55f00c1fe5f, time: 2026-12-14T14:26:59Z, verified: oak}
  - {from: hld, to: vlt, asset: USDS, amount: 2073233.98310967, tx: 0xbeb691cb105afc031a4c6b2e7a6da2e97fbef49cd207a90cdacc0be35e12fc4f, time: 2026-12-17T21:58:35Z, verified: oak}
```

The three inbound legs sum to 4,169.36471014 ETH, which matches PeckShield's figure of about 4.169K ETH. The consolidation address holds the rest of the ETH (about 2,741 ETH per Bitquery, not re-read by OAK). Bitquery also reports related DAI wallets and a Bitcoin path to a Poloniex deposit address from 2026-12-04, which pre-date this incident and are not drawn here. Bitquery attributes later hyUSD sales on Orca to a separate wallet it describes only as a market participant, not to the attacker.

## Root-cause evidence

- **Technique:** OAK-T9.001
- **Source:** <https://x.com/hylo_so/status/2131576253475946896>; <https://x.com/GoPlusSecurity/status/2131644466016706976>; <https://bitquery.io/investigations/hylo-exploit-solana-stablecoin>
- **Source type:** operator
- **Confidence:** corroborated
- **Evidence:** Hylo states the mechanism in one line: "a pricing divergence between the live and stored exchange rates for hyloSOL", executed through 11 flash-loan transactions in 12 seconds. GoPlus gives the same cause with the epoch-start reference rate and a deviation of "approximately 13%". Bitquery supplies the donation and the rates by reading transactions, and says it did not read Hylo's program code. Confirmed here only at the level of the operator's sentence; the exact function and the donation step are one non-operator source. The Technique choice is OAK's: Hylo does not call it oracle manipulation. Preliminary report only: no Hylo post-mortem was found. Not established: the 11 signatures, Hylo's code path, loss recovery, and the attacker's identity.

## Public references

- `[hylox2026]` — Hylo (X), "Preliminary Incident Report" (2026-12-12): <https://x.com/hylo_so/status/2131576253475946896>
- `[hylox22026]` — Hylo (X), bounty offer (2026-12-12): <https://x.com/hylo_so/status/2131594786154881122>
- `[goplus2026]` — GoPlus Security (X), alert (2026-12-12): <https://x.com/GoPlusSecurity/status/2131644466016706976>
- `[peckshield2026]` — PeckShield (X), exploit report and bridge to Ethereum (2026-12-12): <https://x.com/PeckShieldAlert/status/2131654011585761473>
- `[peckshield22026]` — PeckShield (X), 1,428 ETH to Sky (2026-12-13): <https://x.com/PeckShieldAlert/status/2132000318632395259>
- `[bitquery2026]` — Bitquery, "Hylo exploit" investigation (2026-12): <https://bitquery.io/investigations/hylo-exploit-solana-stablecoin>
