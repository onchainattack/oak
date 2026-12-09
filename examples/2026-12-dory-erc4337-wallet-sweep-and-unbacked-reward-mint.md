# Dory — DORY swept from ~2,250 ERC-4337 user wallets and 1,000,000 unbacked DORY minted through the rewards distributor, then sold for USDC — Dory / Arbitrum — 2026-12-06

**Loss:** **~\$2.31M** (DORY swept from user wallets plus 1,000,000 newly minted DORY, all sold for USDC across about 140 transactions, per Blockaid in [its alert](https://x.com/blockaid_/status/2129544810340180326)). OAK traced \$2,314,163 of USDC leaving the exploiter address (see Fund flow); RektRadar relays the figure 2,314,163.95 USDC. No recovery, freeze or reimbursement was reported in the sources read.

**OAK Techniques observed:** **OAK-T9.004** (Access Control Misconfiguration — *primary, provisional*). The observable effect is that tokens left user wallets without the users signing transfers to the attacker, and a claim on the rewards distributor created supply that no reward entitlement backed. Both look like a missing authorisation check, but **no source discloses the root cause**, so this classification rests on the observed effect and is not an established mechanism. See [`techniques/T9.004-access-control-misconfiguration.md`](../techniques/T9.004-access-control-misconfiguration.md). **OAK-T5.003** (Hidden-Mint Dilution — the mint leg: 1,000,000 DORY created against a prior circulating supply of about 298,555 per RektRadar). See [`techniques/T5.003-hidden-mint-dilution.md`](../techniques/T5.003-hidden-mint-dilution.md). **OAK-T7.007** (DEX Aggregator Routing Laundering) is *not* claimed: the sale was on Uniswap and OAK has no source that it was routed to obscure origin.

**Attribution:** **unattributed** (exploiter address [`0xDD4e2BBcdCF8bE413cC6029b2b4e05267b5DaF39`](https://arbiscan.io/address/0xDD4e2BBcdCF8bE413cC6029b2b4e05267b5DaF39), per Blockaid). RektRadar relays that Nominis traced bridge-funded staging wallets; no addresses are given and OAK has not seen the Nominis report.

**Key teaching point:** **Treat any path that can move a user's tokens, or create new supply, without a fresh user or reward-entitlement authorisation as a critical control, and alert on it.** A balance-diff monitor on a token that sees many holders lose balance to one address in minutes, or a `Transfer` from the zero address far above the documented emission, would have flagged both legs well before the sale finished. What the missing control was in Dory's case is undisclosed.

## Summary

On 2026-12-06 Blockaid reported an exploit on Dory on Arbitrum: the attacker took DORY out of about 2,250 user wallets and minted 1,000,000 unbacked DORY through the rewards distributor, then sold it all for USDC. RektRadar relays that the wallets were ERC-4337 smart-contract wallets and that about 2,251 were swept. As of 2026-12-09 no post-mortem, pause, compensation plan or statement from the Dory team was found. How the wallets could be swept and how the mint was authorised is undisclosed.

## Timeline (UTC)

Stages: **Flaw** (undisclosed) → **Take** (wallet sweeps, then mint) → **Money** (sale to USDC, then onward) → **Response**. Times for the mint and USDC moves are from OAK's on-chain reads; sweep start and sale count are relayed from RektRadar.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-06 (undisclosed) | Entry: whatever let the attacker move DORY out of ~2,250 ERC-4337 wallets without user-signed transfers, and claim an unbacked mint from the rewards distributor, is **undisclosed**. RektRadar relays that secondary reporting suggests a compromised shared signer or wallet module and says this is unconfirmed; OAK does not adopt it. | **T9.004** (provisional) |
| Before 2026-12-06 (undisclosed) | Preparation: RektRadar relays that Nominis traced bridge-funded staging wallets and a later test transfer. No addresses or txs published. | — |
| 2026-12-06, from ~10:35 (relayed) | Sweeps: DORY transferred out of ~2,251 ERC-4337 wallets in batches (RektRadar). | **T9.004** (provisional) |
| 2026-12-06 11:36:28 ([`0x8c3214c12dc7dfd008f69a8394d53bcdd1385e275ded5de770eb60a31566d752`](https://arbiscan.io/tx/0x8c3214c12dc7dfd008f69a8394d53bcdd1385e275ded5de770eb60a31566d752)) | Mint: the exploiter calls the contract [`0x816E7e328F139BF764ca5403c6f6e12ab5c18704`](https://arbiscan.io/address/0x816E7e328F139BF764ca5403c6f6e12ab5c18704) and 1,000,000 DORY is minted from the zero address to the exploiter (traced by OAK). | **T5.003** |
| 2026-12-06, after the mint | Sale: the swept and minted DORY is sold into Uniswap for USDC, about 140 txs per Blockaid; RektRadar relays 14 Uniswap transactions for the combined supply and a price fall above 99%. The two counts differ and OAK did not resolve them. | — |
| 2026-12-06 11:53 | Blockaid posts the alert on X. | response |
| 2026-12-06 11:56:26 | Exploiter sends 100 USDC to [`0x4f54c864f91509b37650b415f3e1cb64d4e4afad`](https://arbiscan.io/address/0x4f54c864f91509b37650b415f3e1cb64d4e4afad) (test transfer, [`0x55a300dae86a8b5bd9daa17bfd409f42a06feff1fb32f9249f38a7e1d93fa4eb`](https://arbiscan.io/tx/0x55a300dae86a8b5bd9daa17bfd409f42a06feff1fb32f9249f38a7e1d93fa4eb), traced by OAK). | — |
| 2026-12-06 13:41:19 to 14:08:48 | 2,000,000 USDC in 2 txs to [`0xfafa69aed175d9d035aec6169ee1569dc2d3c87f`](https://arbiscan.io/address/0xfafa69aed175d9d035aec6169ee1569dc2d3c87f), first tx [`0x74e4f274446d359bf7a97ab664dda1ef9a416bfeafc90d1f744832910c5a4b35`](https://arbiscan.io/tx/0x74e4f274446d359bf7a97ab664dda1ef9a416bfeafc90d1f744832910c5a4b35) (traced by OAK). | — |
| 2026-12-06 14:40:16 | 314,063 USDC to [`0x360e68faccca8ca495c1b759fd9eee466db9fb32`](https://arbiscan.io/address/0x360e68faccca8ca495c1b759fd9eee466db9fb32), tx [`0xed55cb4c6e29020177ce805f305be3360fbd1d765accb3f0e2b5e312525802a9`](https://arbiscan.io/tx/0xed55cb4c6e29020177ce805f305be3360fbd1d765accb3f0e2b5e312525802a9) (traced by OAK). RektRadar relays that 99.86% of the USDC went into a newly deployed AEON/USDC Uniswap v4 pool; OAK did not verify that. | — |
| By 2026-12-09 | No Dory team statement, pause, post-mortem, compensation plan or bounty found in the sources read. | response |

Key addresses:

- Exploiter EOA — [`0xDD4e2BBcdCF8bE413cC6029b2b4e05267b5DaF39`](https://arbiscan.io/address/0xDD4e2BBcdCF8bE413cC6029b2b4e05267b5DaF39)
- DORY token — [`0x33b49f2264e85bB124d2730DC180182717D436Ae`](https://arbiscan.io/address/0x33b49f2264e85bB124d2730DC180182717D436Ae)
- Victim contract named by Blockaid (rewards distributor per the alert text; the follow-up post labels it "Victim contract") — [`0x816E7e328F139BF764ca5403c6f6e12ab5c18704`](https://arbiscan.io/address/0x816E7e328F139BF764ca5403c6f6e12ab5c18704)
- Onward wallets (traced by OAK) — [`0x4f54c864f91509b37650b415f3e1cb64d4e4afad`](https://arbiscan.io/address/0x4f54c864f91509b37650b415f3e1cb64d4e4afad), [`0xfafa69aed175d9d035aec6169ee1569dc2d3c87f`](https://arbiscan.io/address/0xfafa69aed175d9d035aec6169ee1569dc2d3c87f), [`0x360e68faccca8ca495c1b759fd9eee466db9fb32`](https://arbiscan.io/address/0x360e68faccca8ca495c1b759fd9eee466db9fb32)

## Fund flow

```oak-flow
as_of: 2026-12-09T13:54Z
nodes:
  - {id: vic, chain: arbitrum, address: 0x816E7e328F139BF764ca5403c6f6e12ab5c18704, role: vulnerable-contract, label: "Contract named as victim (rewards distributor)"}
  - {id: atk, chain: arbitrum, address: 0xDD4e2BBcdCF8bE413cC6029b2b4e05267b5DaF39, role: attacker-eoa, label: "Exploiter"}
  - {id: w1, chain: arbitrum, address: 0x4f54c864f91509b37650b415f3e1cb64d4e4afad, role: intermediary, label: "Test-transfer wallet"}
  - {id: w2, chain: arbitrum, address: 0xfafa69aed175d9d035aec6169ee1569dc2d3c87f, role: intermediary, label: "Holding wallet (2,000,000 USDC)"}
  - {id: w3, chain: arbitrum, address: 0x360e68faccca8ca495c1b759fd9eee466db9fb32, role: intermediary, label: "Holding wallet (314,063 USDC)"}
edges:
  - {from: vic, to: atk, asset: DORY, amount: 1000000, tx: 0x8c3214c12dc7dfd008f69a8394d53bcdd1385e275ded5de770eb60a31566d752, time: 2026-12-06T11:36:28Z, technique: T5.003, verified: oak}
  - {from: atk, to: w1, asset: USDC, amount: 100, tx: 0x55a300dae86a8b5bd9daa17bfd409f42a06feff1fb32f9249f38a7e1d93fa4eb, time: 2026-12-06T11:56:26Z, verified: oak}
  - {from: atk, to: w2, asset: USDC, amount: 2000000, tx: 0x74e4f274446d359bf7a97ab664dda1ef9a416bfeafc90d1f744832910c5a4b35, time: 2026-12-06T13:41:19Z, tx_count: 2, time_last: 2026-12-06T14:08:48Z, verified: oak}
  - {from: atk, to: w3, asset: USDC, amount: 314063, tx: 0xed55cb4c6e29020177ce805f305be3360fbd1d765accb3f0e2b5e312525802a9, time: 2026-12-06T14:40:16Z, verified: oak}
```

What the trace adds beyond the sources: the mint tx shows 1,000,000 DORY created to the exploiter. The three USDC sends sum to 2,314,163, matching RektRadar's 2,314,163.95 USDC. Limits: the swept-wallet transfers and the DEX sale legs were not traced; the native-ETH sends of the exploiter could not be listed (public RPC lacked state); hop 2 onward from the three holding wallets was not followed; the AEON/USDC pool claim is relayed and unverified.

## Root-cause evidence

- **Technique:** OAK-T9.004 (provisional; mint leg OAK-T5.003)
- **Source:** <https://x.com/blockaid_/status/2129544810340180326>; <https://x.com/blockaid_/status/2129544847216263646>; <https://www.rektradar.xyz/web3-daily-exploits-07-dec-2026-dory-2-31m-wallet-sweep-mint/>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** Blockaid, a same-day third party, states the effect: DORY swept from about 2,250 user wallets and 1,000,000 unbacked DORY minted through the rewards distributor, then sold. RektRadar relays ERC-4337 smart wallets, and that the root cause is undisclosed with an unconfirmed suggestion of a compromised shared signer or wallet module. OAK confirmed the 1,000,000 DORY mint to the exploiter on-chain. **How the wallets could be swept and how the mint was authorised is not established by any source.** The entry step is therefore undisclosed, and the Technique mapping follows the observed effect only.

## Public references

- `[blockaid2026dory]` — Blockaid, alert on Dory exploit (2026-12-06): <https://x.com/blockaid_/status/2129544810340180326>
- `[blockaid2026dory2]` — Blockaid, follow-up with exploiter, example tx, token and victim contract (2026-12-06): <https://x.com/blockaid_/status/2129544847216263646>
- `[rektradar2026dory]` — RektRadar, daily exploits brief 07 Dec 2026 (relayed, read through a summarising fetch): <https://www.rektradar.xyz/web3-daily-exploits-07-dec-2026-dory-2-31m-wallet-sweep-mint/>
