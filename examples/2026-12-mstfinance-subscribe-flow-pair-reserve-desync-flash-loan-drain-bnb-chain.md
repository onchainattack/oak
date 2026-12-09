# MSTFinance — a flash-loan-funded sequence desynchronised the MST/USDT pair's booked and actual reserves, so the pair paid out far more USDT than it received — MSTFinance (Mobius, MST token) / BNB Chain — 2026-12-07

**Loss:** **~\$1.37M realized USDT** by OAK's trace (the MST/USDT pair's net USDT change in the exploit transaction was -1,371,736.36 USDT, `verified: oak`), which matches DefimonAlerts' "Loss ~\$1.37M". Blockaid gave a higher early figure: "~\$2.6M extracted from the pool so far across 1 tx". OAK could not reconcile the two; the gap may be MST valued at its pre-exploit price (undisclosed). No recovery found. Operator statement: undisclosed (RektRadar says no official project post-mortem was available at cutoff, relayed).

**OAK Techniques observed:** **OAK-T9.016** (Contract Accounting-State Invariant Flaw — *primary*, per DefimonAlerts and Blockaid. MST's custom tax and cost-basis logic relied on the pair's "booked" reserves; direct donations plus `sync()`/`mint()`/`swap()` in tight succession made booked and actual reserves differ, and Blockaid describes MSTFinance's subscribe flow pulling MST out of the pool and resetting its reserves. See [`techniques/T9.016-contract-accounting-state-invariant-flaw.md`](../techniques/T9.016-contract-accounting-state-invariant-flaw.md)). **OAK-T9.002** (Flash-Loan-Enabled Exploit — per Blockaid; OAK sees 1,483,832.69316541 USDT and 43,903.62314122 WBNB, plus 13,552,857.57837748 USDT from a second source, arrive at one contract and 13,552,857.57837748 USDT and 1,483,832.69316541 USDT go back to their senders in the same transaction).

**Attribution:** **unattributed** (the transaction sender is [`0x49161494f91837a5c5f90ecbfb7cc2009900a26f`](https://bscscan.com/address/0x49161494f91837a5c5f90ecbfb7cc2009900a26f), named by DefimonAlerts; no identity attribution by any source).

**Key teaching point:** **A token that keeps its own cost-basis or tax ledger keyed to a DEX pair's reserves must read the pair's real balances at every use, and must reject any state where booked and actual reserves differ.** Here the ledger could be pushed out of step with the pair inside one transaction; an invariant test that booked reserves equal actual balances after any donate, sync, mint or swap sequence is the check that would have failed first.

## Summary

On 2026-12-07 an attacker used flash loans on BNB Chain to run a sequence against the PancakeSwap MST/USDT pair of MSTFinance (Mobius), a custom reflection-style token. Blockaid reported at 14:33 UTC that the attacker "used a flash loan to trigger MSTFinance's subscribe flow, which pulled MST out of the PancakeSwap MST/USDT pool and reset its reserves, then swapped against the distorted pool". DefimonAlerts (15:20 UTC) described repeated donations into the pair followed by `sync()`/`mint()`/`swap()` that desynchronised the reserves MST's `_poolTransfer`, `_purchaseBasis` and `financeEntryCheckpoint` logic relies on, bypassing the buy/sell fee, profit tax and anti-dump burn. OAK read the single exploit transaction: the pair's net USDT change was -1,371,736.36, of which 1,185,474.13803212 USDT went to one address and about 186,262 USDT to five others. The two sources differ on the entry function; the exact flawed function is undisclosed.

## Timeline (UTC)

**Flaw** (undisclosed), **Take** (one transaction), **Money** (split on-chain, not traced further), **Response** (none found). Times come from the chain and from the posts.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-07 (undisclosed) | MST's custom tax and cost-basis logic (`_poolTransfer`, `_purchaseBasis`, `financeEntryCheckpoint`, per DefimonAlerts) depended on the pair's booked reserves and a subscribe flow that could move MST out of the pool (per Blockaid). When this was deployed and whether it was audited: undisclosed. | **T9.016** |
| Before 2026-12-07 14:14:49 (undisclosed) | Attacker deployed a fresh contract (DefimonAlerts). OAK did not trace the deployment or its funding. | — |
| 2026-12-07 14:14:49 | In [`0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea`](https://bscscan.com/tx/0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea), 0x71b3989ba97b6539ab2a81482b9a47e61186b68c received 1,483,832.69316541 USDT and 43,903.62314122 WBNB from 0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c, and 13,552,857.57837748 USDT from 0xfd5840cd36d94d7229439859c0112a4185bc0255 (traced by OAK). The WBNB was deposited into the vWBNB market 0x6bca74586218db34cdb402295796b79663d816e9 for 43,646.69606999 vWBNB; the vWBNB was returned and the WBNB withdrawn before the loans were repaid. | **T9.002** |
| 2026-12-07 14:14:49 | Same transaction: the attacker's contracts drove the pair, sending 14,358,286.46906776 USDT in and taking 16,222,064.40957501 USDT out in the main swap leg, with smaller donate/sync/mint/swap legs through 0x46d44150161fab20e93daef3cdfba3296e562cfa (traced by OAK). Net: the pair [`0xa6efb371bc1411aa791dc66e45a68ad27c6bc7fa`](https://bscscan.com/address/0xa6efb371bc1411aa791dc66e45a68ad27c6bc7fa) lost 1,371,736.36 USDT. The pair also paid 630,176,519.2218046 MST to 0x21e71e23560bf1a99a6b6e607b0672bc1679cef9. | **T9.016** |
| 2026-12-07 14:14:49 | Both flash loans were repaid in full. 1,185,474.13803212 USDT went to [`0x1f4d51aa1ed35510e9a35aa7199c1d37fc56907f`](https://bscscan.com/address/0x1f4d51aa1ed35510e9a35aa7199c1d37fc56907f) (named as the sweep address by DefimonAlerts); 678,203.80247513 USDT went through 0x5ce690da1283a171d61510729bf8619df98f610f and 0x46d44150161fab20e93daef3cdfba3296e562cfa and was split into five wallets (about 61,047 / 6,783 / 81,396 / 33,915 / 3,120 USDT net). Whether those five are attacker-controlled or protocol fee wallets is undisclosed. Later movement of the 1.185M: not traced. | — |
| 2026-12-07 14:33 | Blockaid publicly flagged the exploit as ongoing. DefimonAlerts followed at 15:20. | response |
| After 2026-12-07 (undisclosed) | No MSTFinance statement, pause, fix or refund plan found by OAK or reported by RektRadar. | response |

Key addresses:

- Transaction sender (attacker EOA) — [`0x49161494f91837a5c5f90ecbfb7cc2009900a26f`](https://bscscan.com/address/0x49161494f91837a5c5f90ecbfb7cc2009900a26f)
- Transaction target — [`0x6f3eb9447e45c5cd510c50ba22891e3a44fa16d2`](https://bscscan.com/address/0x6f3eb9447e45c5cd510c50ba22891e3a44fa16d2) (its relation to the fund-holding contract below: undisclosed)
- Contract that held the flash-loaned funds — [`0x71b3989ba97b6539ab2a81482b9a47e61186b68c`](https://bscscan.com/address/0x71b3989ba97b6539ab2a81482b9a47e61186b68c)
- MST/USDT PancakeSwap pair (victim) — [`0xa6efb371bc1411aa791dc66e45a68ad27c6bc7fa`](https://bscscan.com/address/0xa6efb371bc1411aa791dc66e45a68ad27c6bc7fa) (DefimonAlerts' link to it is one hex digit short; this is the full address from the trace)
- MST token — [`0x9734885b8c150ada3a76efcdb75c5c5e2a7f4caf`](https://bscscan.com/address/0x9734885b8c150ada3a76efcdb75c5c5e2a7f4caf) (from the transfer log)
- USDT sweep address — [`0x1f4d51aa1ed35510e9a35aa7199c1d37fc56907f`](https://bscscan.com/address/0x1f4d51aa1ed35510e9a35aa7199c1d37fc56907f)

## Fund flow

```oak-flow
as_of: 2026-12-09T12:00Z
nodes:
  - {id: ls1, chain: bsc, address: 0x8f73b65b4caaf64fba2af91cc5d4a2a1318e5d8c, role: lending, label: "Flash-loan source 1 (USDT + WBNB, unlabelled)"}
  - {id: ls2, chain: bsc, address: 0xfd5840cd36d94d7229439859c0112a4185bc0255, role: lending, label: "Flash-loan source 2 (USDT, unlabelled)"}
  - {id: atkc, chain: bsc, address: 0x71b3989ba97b6539ab2a81482b9a47e61186b68c, role: attack-contract, label: "Contract holding the loans"}
  - {id: pair, chain: bsc, address: 0xa6efb371bc1411aa791dc66e45a68ad27c6bc7fa, role: vulnerable-contract, label: "MST/USDT PancakeSwap pair (victim)"}
  - {id: sweep, chain: bsc, address: 0x1f4d51aa1ed35510e9a35aa7199c1d37fc56907f, role: attacker-holding, label: "USDT sweep address (per DefimonAlerts)"}
  - {id: m1, chain: bsc, address: 0x5ce690da1283a171d61510729bf8619df98f610f, role: intermediary, label: "Intermediary"}
  - {id: m2, chain: bsc, address: 0x46d44150161fab20e93daef3cdfba3296e562cfa, role: intermediary, label: "Splitter (role undisclosed)"}
  - {id: w1, chain: bsc, address: 0xce28d621a9ed8f27f4904b3ab57cc9a1a5c9ff01, role: unknown, label: "Recipient (about 81.4K USDT)"}
  - {id: w2, chain: bsc, address: 0xd3d52f59bdf27d79c89ceaac5971e847995086a5, role: unknown, label: "Recipient (about 61.0K USDT)"}
edges:
  - {from: ls1, to: atkc, asset: USDT, amount: 1483832.69316541, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, technique: T9.002, verified: oak}
  - {from: ls2, to: atkc, asset: USDT, amount: 13552857.57837748, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, technique: T9.002, verified: oak}
  - {from: atkc, to: pair, asset: USDT, amount: 14358286.46906776, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, technique: T9.016, verified: oak}
  - {from: pair, to: atkc, asset: USDT, amount: 16222064.40957501, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, technique: T9.016, verified: oak}
  - {from: atkc, to: ls2, asset: USDT, amount: 13552857.57837748, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, technique: T9.002, verified: oak}
  - {from: atkc, to: ls1, asset: USDT, amount: 1483832.69316541, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, technique: T9.002, verified: oak}
  - {from: atkc, to: sweep, asset: USDT, amount: 1185474.13803212, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, verified: oak}
  - {from: atkc, to: m1, asset: USDT, amount: 678203.80247513, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, verified: oak}
  - {from: m1, to: m2, asset: USDT, amount: 678203.80247513, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, verified: oak}
  - {from: m2, to: w1, asset: USDT, amount: 81384.45629702, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, verified: oak}
  - {from: m2, to: w2, asset: USDT, amount: 61038.34222276, tx: 0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea, time: 2026-12-07T14:14:49Z, verified: oak}
```

What the trace adds beyond the sources:

- **The pair's net loss matches DefimonAlerts.** All USDT transfers in the transaction net the pair at -1,371,736.36 USDT; 1,185,474.13803212 reached the sweep address and the rest reached the five split wallets (the two largest are drawn above; the other three received 33,910.19012376, 6,782.03802475 and 3,119.73749139 USDT in the same split).
- **The 14.4M and 16.2M USDT are loan-sized, not the take.** The flash loans total 15,036,690.27 USDT and were repaid in the transaction.
- **Not traced:** the sweep address's later movements; the five wallets' ownership; MST (about 630M) sent to 0x21e71e23560bf1a99a6b6e607b0672bc1679cef9; native BNB internal transfers (not visible over public RPC); how the contract was funded and deployed.

## Root-cause evidence

- **Technique:** OAK-T9.016
- **Source:** <https://x.com/blockaid_/status/2129947411304910982>; <https://x.com/DefimonAlerts/status/2129959281122324860>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** Blockaid and DefimonAlerts, both same-day, agree on a flash-loan-funded sequence that distorted the MST/USDT pair's reserves and then swapped against it, and OAK's trace of the transaction shows the pair paying out about 1.37M USDT net. They differ on the entry: Blockaid names MSTFinance's subscribe flow pulling MST from the pool and resetting reserves; DefimonAlerts names donations plus `sync()`/`mint()`/`swap()` desynchronising booked and actual reserves in MST's tax logic. Both are same-day third-party analyses, so this is not `confirmed` or `corroborated` at the function level. Contract source and the call trace were not reviewed by OAK. No operator statement found.

## Public references

- `blockaid2026mst` — Blockaid, alert thread (2026-12-07): <https://x.com/blockaid_/status/2129947411304910982>
- `defimon2026mst` — DefimonAlerts, alert (2026-12-07): <https://x.com/DefimonAlerts/status/2129959281122324860>
- `rektradar2026mst` — RektRadar, "Web3 Daily Exploits, 08 Dec 2026: MSTFinance \$2.6M, Xave \$32K" (2026-12-08): <https://www.rektradar.xyz/web3-daily-exploits-08-dec-2026-mstfinance-2-6m-xave-32k/>
- `bscscan2026mstTx` — BscScan, exploit transaction: <https://bscscan.com/tx/0x3ac3421f8ab51bf874173eabfe29c675a844cd79c56478e99ab636cc012318ea>
