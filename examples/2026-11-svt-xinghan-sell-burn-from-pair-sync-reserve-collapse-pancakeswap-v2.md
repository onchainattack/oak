# SVT (Xinghan, 星瀚) — sell path burned tokens out of the project's own PancakeSwap V2 pair and synced, so a flash-loan buyer sold into a pool with almost no SVT left — SVT token / PancakeSwap V2 / BNB Chain — 2026-11-26

**Loss:** **~\$56.7K** (about 102.4 WBNB after repaying the flash loan, per DefimonAlerts). OAK's trace of the exploit transaction shows 102.43639093 WBNB sent to the attacker EOA. TenArmor, via TokenPost, gives about \$56,700. No recovery or operator statement found.

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting-State Invariant Flaw — *primary*. Each sell made the token burn SVT straight out of its own SVT/WBNB pair, up to a 90K target, and call `sync()`. The pair's recorded SVT reserve fell while its WBNB reserve stayed put, so the contract's own bookkeeping mis-stated the pool. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md)). **OAK-T9.002** (Flash-Loan-Enabled Exploit — 112.49927161 WBNB borrowed and repaid in the same transaction, traced by OAK). Price manipulation of an external oracle is not declared: no lending market or oracle was involved, only the token's own pool.

**Attribution:** **pseudonymous** (attacker EOA [`0x66bc9f35ebd2baa8e24df0e3a86501bfff3499cf`](https://bscscan.com/address/0x66bc9f35ebd2baa8e24df0e3a86501bfff3499cf)).

**Key teaching point:** **A token must not debit its own liquidity pair and call `sync()` from the sell path.** The only guard (`_wbnbAboveReserve`) checked buys, so a buyer could stock up with borrowed WBNB and then run hundreds of tiny sells to burn the pair's SVT reserve to almost nothing. Any burn from a pair belongs outside user-triggered transfers, or must be removed.

## Summary

SVT (星瀚, Xinghan) is a deflationary token on BNB Chain. According to DefimonAlerts, on every sell the token burns SVT directly from its own PancakeSwap V2 liquidity pool (`_burnFromPool`, reached through `_takeFeeAndBurn`) and then calls `sync()`, up to a `BURN_TARGET` of 90K. On 2026-11-26 an attacker contract flash-borrowed 112.5 WBNB from Moolah/Lista, bought a large amount of SVT, and ran about 185 rounds of tiny sells. Each round burned more SVT from the pool, taking its SVT reserve from about 75,085 to about 128 while the WBNB reserve stayed flat. The attacker then sold the pre-bought SVT into the skewed pool, drained its WBNB to about 0.73, repaid the loan and kept about 102.4 WBNB. DefimonAlerts and TenArmor flagged it on 2026-11-26/27, and RektRadar summarised it on 2026-11-27. No project response was found.

## Timeline (UTC)

**Flaw** (token design), **Prep** (attacker contract), **Take** (one transaction), **Money** (loan repayment and profit), **Response**. The attack time is the block time from OAK's lookup.

| When | What happened | OAK |
|---|---|---|
| Before 2026-11-26 (deployment date undisclosed) | SVT ships with a sell-path burn: sells burn SVT out of the V2 pair and call `sync()` up to a 90K target. The anti-flash-buy guard `_wbnbAboveReserve` covers buys only (DefimonAlerts; contract source not reviewed by OAK). | **T9.016** |
| Before 2026-11-26 09:28 (undisclosed) | Attacker EOA prepares attack contract [`0x3600183d08f9fc976a43640ab79b3dcfe8e6ded5`](https://bscscan.com/address/0x3600183d08f9fc976a43640ab79b3dcfe8e6ded5). How the EOA was funded is undisclosed. | — |
| 2026-11-26 09:28:37 | One transaction [`0x5874209ca88a6279a8f6251571f8645405032fc73ad8cb6f532506f0a3234f83`](https://bscscan.com/tx/0x5874209ca88a6279a8f6251571f8645405032fc73ad8cb6f532506f0a3234f83). The contract receives 112.49927161 WBNB from [`0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c`](https://bscscan.com/address/0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c) (the Moolah/Lista flash-loan source per DefimonAlerts; the address is not labelled in the sources), buys SVT with 112.37689472 WBNB, then runs the sell loop. | **T9.002** |
| 2026-11-26 09:28:37 | In the same transaction the sells burn the pair's SVT and the pre-bought SVT is sold back: the pair pays 214.81465963 WBNB to the attack contract. | **T9.016** |
| 2026-11-26 09:28:37 | The attack contract repays 112.49927161 WBNB to the lender and sends 102.43639093 WBNB to the attacker EOA. | — |
| After 2026-11-26 09:28 | RektRadar says the proceeds were mixed through Tornado Cash shortly after the attack. OAK could not trace the EOA after the transaction (no keyless BSC provider), so this is relayed only. | — |
| 2026-11-26/27 | DefimonAlerts publishes the mechanism and loss. TenArmor flags the attack (TokenPost, 2026-11-27). RektRadar notes no official response, pause or compensation. | response |

Key addresses:

- Attacker EOA — [`0x66bc9f35ebd2baa8e24df0e3a86501bfff3499cf`](https://bscscan.com/address/0x66bc9f35ebd2baa8e24df0e3a86501bfff3499cf)
- Attack contract — [`0x3600183d08f9fc976a43640ab79b3dcfe8e6ded5`](https://bscscan.com/address/0x3600183d08f9fc976a43640ab79b3dcfe8e6ded5) (traced by OAK)
- Victim SVT/WBNB pair — [`0x696827a935346a7448f2d6fef502f2e48be54962`](https://bscscan.com/address/0x696827a935346a7448f2d6fef502f2e48be54962)
- SVT token — [`0x8346de321d8a9984d047dbef7110a133f631a074`](https://bscscan.com/address/0x8346de321d8a9984d047dbef7110a133f631a074)
- Flash-loan source — [`0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c`](https://bscscan.com/address/0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c) (traced by OAK; Moolah/Lista per sources)

## Fund flow

```oak-flow
as_of: 2026-11-30T00:00Z
nodes:
  - {id: loan, chain: bsc, address: 0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c, role: lending, label: "Flash-loan source (Moolah/Lista per DefimonAlerts)"}
  - {id: atk, chain: bsc, address: 0x3600183d08f9fc976a43640ab79b3dcfe8e6ded5, role: attack-contract, label: "Attack contract"}
  - {id: pair, chain: bsc, address: 0x696827a935346a7448f2d6fef502f2e48be54962, role: vulnerable-contract, label: "SVT/WBNB PancakeSwap V2 pair (victim)"}
  - {id: eoa, chain: bsc, address: 0x66bc9f35ebd2baa8e24df0e3a86501bfff3499cf, role: attacker-receiver, label: "Attacker EOA"}
edges:
  - {from: loan, to: atk, asset: WBNB, amount: 112.49927161, tx: 0x5874209ca88a6279a8f6251571f8645405032fc73ad8cb6f532506f0a3234f83, time: 2026-11-26T09:28:37Z, verified: oak}
  - {from: atk, to: pair, asset: WBNB, amount: 112.37689472, tx: 0x5874209ca88a6279a8f6251571f8645405032fc73ad8cb6f532506f0a3234f83, time: 2026-11-26T09:28:37Z, technique: T9.016, verified: oak}
  - {from: pair, to: atk, asset: WBNB, amount: 214.81465963, tx: 0x5874209ca88a6279a8f6251571f8645405032fc73ad8cb6f532506f0a3234f83, time: 2026-11-26T09:28:37Z, technique: T9.016, verified: oak}
  - {from: atk, to: loan, asset: WBNB, amount: 112.49927161, tx: 0x5874209ca88a6279a8f6251571f8645405032fc73ad8cb6f532506f0a3234f83, time: 2026-11-26T09:28:37Z, verified: oak}
  - {from: atk, to: eoa, asset: WBNB, amount: 102.43639093, tx: 0x5874209ca88a6279a8f6251571f8645405032fc73ad8cb6f532506f0a3234f83, time: 2026-11-26T09:28:37Z, verified: oak}
```

What the trace adds beyond the sources:

- **The numbers reconcile.** The pair paid out 214.81465963 WBNB against 112.37689472 WBNB paid in, a net of 102.43775491 WBNB. The attacker EOA received 102.43639093 WBNB, matching DefimonAlerts' ~102.4 WBNB. The loan was repaid in full with no fee visible in the WBNB transfers. A further 0.00137399 WBNB went to the burn address 0x000000000000000000000000000000000000dead.
- **Many burn events.** The transaction carries 751 SVT transfer logs, consistent with a long loop of small sells. OAK did not count the rounds, so the "185" figure is DefimonAlerts' and RektRadar's.
- **Contract roles.** The transaction's `to` is the attack contract, not the EOA. SVT transfers are flagged untrusted by the tool, as expected for the victim token.
- **Not traced:** where the 102.43639093 WBNB went after the transaction. The explorer has no keyless BSC provider for native-coin or full history lookups. The Tornado Cash claim is relayed from RektRadar and not checked by OAK.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/DefimonAlerts/status/2126187268402462988>; <https://www.rektradar.xyz/web3-daily-exploits-27-nov-2026-svt-56k-deflationary-burn/>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** DefimonAlerts, a same-day third-party monitor, describes the mechanism: "The token's anti-flash-buy guard (_wbnbAboveReserve) only checked buys, not this reserve-burn manipulation." RektRadar repeats it from the same alert and TenArmor. TenArmor's own text (via TokenPost) gives only the loss. OAK's on-chain check confirms the shape (a 112.5 WBNB flash loan, a 214.8 WBNB payout from the pair, a 102.4 WBNB profit, hundreds of SVT transfers, the pair's SVT burned to the zero address) but OAK did not review contract source. No operator statement, so the mechanism stays `reported`.

## Public references

- `defimon2026svt` — DefimonAlerts, alert (2026-11-26/27): <https://x.com/DefimonAlerts/status/2126187268402462988>
- `rektradar2026svt` — RektRadar, "Web3 Daily Exploits, 27 Nov 2026: SVT" (2026-11-27): <https://www.rektradar.xyz/web3-daily-exploits-27-nov-2026-svt-56k-deflationary-burn/>
- `tokenpost2026svt` — TokenPost, TenArmor alert (2026-11-27): <https://www.tokenpost.com/news/technology/63255>
- `bscscan2026svtTx` — BscScan, exploit transaction: <https://bscscan.com/tx/0x5874209ca88a6279a8f6251571f8645405032fc73ad8cb6f532506f0a3234f83>
