# Looputo — a compromised keeper key moved 301.786 WETH out of the wstETH and weETH looping pools to one wallet — Looputo looping vaults / Ethereum — 2026-12-21

**Loss:** **301.786 WETH** from the wstETH and weETH pools, per Looputo's own on-chain message to the attacker ("you took 301.786 WETH of user funds from our wstETH and weETH pools using a compromised keeper key"). OAK's trace of two transactions on 2026-12-21 shows 116.06604432571552 WETH plus 185.72003587624056 WETH reaching one wallet, 301.78608020195608 WETH in total. As of 2026-12-23 20:58 UTC that wallet still held 301.78608020195605 WETH (traced by OAK). No USD figure is quoted by the sources OAK reached. Looputo offered a 10% bounty and has not reported a return.

**OAK Techniques observed:** **OAK-T11.014** (Operator Privileged-Key Compromise — *primary, operator-stated*. Looputo's message says the funds were taken "using a compromised keeper key". The keeper role's calls were accepted as designed; the defect is that one key could move user WETH out of the pools to an outside wallet. How the key left Looputo's control is undisclosed. See [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md)). OAK did not decode the two calls, so no second Technique is declared. Each transaction also repaid a same-transaction WETH loan from `0xbbbbbbbbbb9cc5e90e3b3af64bdaf62c37eeffcb` (traced by OAK, not labelled in the sources); that is plumbing of the keeper's call, not a flash-loan exploit, so T9.002 is not declared.

**Attribution:** **unattributed** (the WETH recipient is [`0x780457E4987F1907D32854591a1650756adc6395`](https://etherscan.io/address/0x780457E4987F1907D32854591a1650756adc6395), addressed by Looputo's message; Looputo says it is tracing a funding path through FixedFloat, with no identity given).

**Key teaching point:** **Limit what a keeper key can do inside the contract, so that its calls cannot send vault assets to an address outside the vault.** Enforce in the pool contract that every keeper-callable path ends with the assets back in the pool (or an allow-listed adapter), cap the value one keeper call may move, and alert on any keeper transaction after which an EOA receives WETH. Here a single keeper key, once compromised, was enough to move 301.786 WETH in two transactions 18 minutes apart.

## Summary

On 2026-12-21, at 23:29 and 23:47 UTC, two transactions from one externally owned account called two Looputo pool contracts. In each, WETH was borrowed and repaid within the transaction, and a share of the pool's WETH went to `0x780457E4987F1907D32854591a1650756adc6395`: 116.06604432571552 WETH in the first, 185.72003587624056 WETH in the second. Looputo posted at 05:30 UTC on 2026-12-22 that it had seen "abnormal activities targeting our contracts", set LTV to 0 and moved the keeper to a dead address. At 17:01 UTC it sent an on-chain message to the recipient, naming a "compromised keeper key", offering a 10% bounty and a 2026-12-25 16:00 UTC deadline. Defimon Alerts relayed that message. The sources OAK reached do not say how the key was obtained.

## Timeline (UTC)

**Flaw** (a keeper key outside Looputo's control) → **Take** (two transactions on 2026-12-21) → **Money** (held, not moved) → **Response** (pause-like controls, bounty). Block times are from OAK's own RPC reads; the response rows are from Looputo's post and message.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-21 23:29 (undisclosed) | The keeper key was compromised. Looputo calls it "a compromised keeper key"; how it was obtained is undisclosed. | **T11.014** |
| Before 2026-12-21 23:29 (undisclosed) | The attacker's funding: Looputo's message says its path ran "through FixedFloat". OAK did not trace it (the tool's public RPC cannot list old transfers). | — |
| 2026-12-21 23:29:47, [`0xc294aad099c783a24a847f714a09a4823fdd56bc74b8d583f165b4ec3a4ebf17`](https://etherscan.io/tx/0xc294aad099c783a24a847f714a09a4823fdd56bc74b8d583f165b4ec3a4ebf17) (block 26682057) | EOA `0x0fe66ec90c87679b6c9005da93437295891b8175` calls pool contract `0xc35a81aaa8cecaa64c0015743205fa3fa3a57935` (selector `0xa4095f72`). The transaction borrows 191.58565745391456 WETH from `0xbbbbbbbbbb9cc5e90e3b3af64bdaf62c37eeffcb`, repays it, and 116.06604432571552 WETH goes to `0x780457E4987F1907D32854591a1650756adc6395`. | **T11.014** |
| 2026-12-21 23:47:35, [`0x8b8de92eb75fe765d9eec051b86c0bfed8124d663189af541ba4637d196bdd8b`](https://etherscan.io/tx/0x8b8de92eb75fe765d9eec051b86c0bfed8124d663189af541ba4637d196bdd8b) (block 26682146) | The same EOA calls pool contract `0x2fcd772c6d9121075fc9c408e989af7ceafb00a6` with the same selector. It borrows and repays 747.0331784943071 WETH, and 185.72003587624056 WETH goes to the same recipient. | **T11.014** |
| 2026-12-21 23:47 to 2026-12-23 20:58 | OAK found no outgoing WETH transfer from the recipient in that window; its WETH balance at 2026-12-23 20:58 UTC was 301.78608020195605. Onward movement: none seen. | — |
| 2026-12-22 05:30:52 | Looputo posts that it detected abnormal activity, set LTV to 0 and updated the keeper to a dead address, and tells users not to use the site or contracts. | response |
| 2026-12-22 17:01:47, [`0xba98f489c532a21c942e2887d7c04cefb6e8635c71408fd818c8c4d4905bf493`](https://etherscan.io/tx/0xba98f489c532a21c942e2887d7c04cefb6e8635c71408fd818c8c4d4905bf493) | From `0xa61587112c4341c17836bb780cb130900bce2776` to the recipient, an on-chain message (read by OAK from the transaction input): 10% whitehat bounty, return 271.61 WETH to `0x857a60BE0Cec6Ca2fFD931437233bcdccF66D9dC` by 2026-12-25 16:00 UTC and keep 30.18 WETH. | response |

Key addresses:

- WETH recipient — [`0x780457E4987F1907D32854591a1650756adc6395`](https://etherscan.io/address/0x780457E4987F1907D32854591a1650756adc6395)
- Transaction sender (EOA) — [`0x0fe66ec90c87679b6c9005da93437295891b8175`](https://etherscan.io/address/0x0fe66ec90c87679b6c9005da93437295891b8175). Whether this is the compromised keeper address is not stated in the sources reached.
- Pool contract, first transaction — [`0xc35a81aaa8cecaa64c0015743205fa3fa3a57935`](https://etherscan.io/address/0xc35a81aaa8cecaa64c0015743205fa3fa3a57935). Which pool is wstETH and which is weETH is not labelled in the sources.
- Pool contract, second transaction — [`0x2fcd772c6d9121075fc9c408e989af7ceafb00a6`](https://etherscan.io/address/0x2fcd772c6d9121075fc9c408e989af7ceafb00a6)
- Bounty return address (Looputo) — [`0x857a60BE0Cec6Ca2fFD931437233bcdccF66D9dC`](https://etherscan.io/address/0x857a60BE0Cec6Ca2fFD931437233bcdccF66D9dC)
- Message sender (Looputo) — [`0xa61587112c4341c17836bb780cb130900bce2776`](https://etherscan.io/address/0xa61587112c4341c17836bb780cb130900bce2776). Presumed to be Looputo's; the sources do not name it.

## Fund flow

```oak-flow
as_of: 2026-12-23T20:58Z
nodes:
  - {id: snd, chain: ethereum, address: 0x0fe66ec90c87679b6c9005da93437295891b8175, role: unknown, label: "Sender of both exploit transactions (keeper status not stated)"}
  - {id: p1, chain: ethereum, address: 0xc35a81aaa8cecaa64c0015743205fa3fa3a57935, role: vulnerable-contract, label: "Pool contract, first transaction"}
  - {id: p2, chain: ethereum, address: 0x2fcd772c6d9121075fc9c408e989af7ceafb00a6, role: vulnerable-contract, label: "Pool contract, second transaction"}
  - {id: i1, chain: ethereum, address: 0x4d5cc3734a4164de8237063fb7bf77f4296e10e1, role: intermediary, label: "Intermediate holder paying the recipient, tx 1 (not labelled)"}
  - {id: i2, chain: ethereum, address: 0xf30dd715c622ee069cd7fb21a58a212cdb136cf9, role: intermediary, label: "Intermediate holder paying the recipient, tx 2 (not labelled)"}
  - {id: atk, chain: ethereum, address: 0x780457E4987F1907D32854591a1650756adc6395, role: attacker-holding, label: "WETH recipient (holding 301.78608020195605 WETH)"}
edges:
  - {from: snd, to: p1, asset: ETH, amount: 0, tx: 0xc294aad099c783a24a847f714a09a4823fdd56bc74b8d583f165b4ec3a4ebf17, time: 2026-12-21T23:29:47Z, technique: T11.014, verified: oak}
  - {from: i1, to: atk, asset: WETH, amount: 116.06604432571552, tx: 0xc294aad099c783a24a847f714a09a4823fdd56bc74b8d583f165b4ec3a4ebf17, time: 2026-12-21T23:29:47Z, technique: T11.014, verified: oak}
  - {from: snd, to: p2, asset: ETH, amount: 0, tx: 0x8b8de92eb75fe765d9eec051b86c0bfed8124d663189af541ba4637d196bdd8b, time: 2026-12-21T23:47:35Z, technique: T11.014, verified: oak}
  - {from: i2, to: atk, asset: WETH, amount: 185.72003587624056, tx: 0x8b8de92eb75fe765d9eec051b86c0bfed8124d663189af541ba4637d196bdd8b, time: 2026-12-21T23:47:35Z, technique: T11.014, verified: oak}
```

What the trace adds:

- **The figures reconcile.** The two WETH transfers to the recipient sum to 301.78608020195608 WETH against Looputo's "301.786 WETH", and the recipient's balance is 301.78608020195605. The bounty split also reconciles: 10% of 301.786 is 30.18, and 301.786 minus 30.18 is the 271.61 WETH Looputo asks back (Looputo's figures).
- **Not decoded.** OAK did not decode the calls or the internal routing. The two intermediate holders `0x4d5cc3734a4164de8237063fb7bf77f4296e10e1` and `0xf30dd715c622ee069cd7fb21a58a212cdb136cf9` are the `from` of the WETH transfers to the recipient; their link to the pools is not mapped. The edges from the sender to the pools are the calls, with no value moved.
- **Not traced:** the recipient's and the sender's funding (Looputo names FixedFloat), and the recipient's ETH balance (0.3177577797733077 ETH, nonce 2, at the same time).

## Root-cause evidence

- **Technique:** OAK-T11.014
- **Source:** <https://x.com/looputo_fi/status/2135246674704371888>; <https://etherscan.io/tx/0xba98f489c532a21c942e2887d7c04cefb6e8635c71408fd818c8c4d4905bf493>; <https://x.com/DefimonAlerts/status/2135420580841091204>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** The operator's own on-chain message, which OAK read from the transaction input and which Defimon Alerts relayed, says the WETH was taken "using a compromised keeper key". The operator's 2026-12-22 post says it set LTV to 0 and updated the keeper address to a dead address, which fits a keeper-role compromise. No contract bug is claimed in the sources reached. Not established: how the key was obtained (undisclosed), whether `0x0fe66ec90c87679b6c9005da93437295891b8175` is the keeper, what the call `0xa4095f72` does, and which pool is which asset. The thread's replies and any later post-mortem could not be reached (X's timelines were not readable), so a fuller account may exist.

## Public references

- `[looputo2026post]` — Looputo (X), "We have detected abnormal activities targeting our contracts" (2026-12-22 05:30 UTC): <https://x.com/looputo_fi/status/2135246674704371888>
- `[defimon2026looputo]` — Defimon Alerts (X), relay of Looputo's on-chain message (2026-12-22 17:01 UTC): <https://x.com/DefimonAlerts/status/2135420580841091204>
- On-chain message (Etherscan): <https://etherscan.io/tx/0xba98f489c532a21c942e2887d7c04cefb6e8635c71408fd818c8c4d4905bf493>
- Exploit transactions (Etherscan): <https://etherscan.io/tx/0xc294aad099c783a24a847f714a09a4823fdd56bc74b8d583f165b4ec3a4ebf17>, <https://etherscan.io/tx/0x8b8de92eb75fe765d9eec051b86c0bfed8124d663189af541ba4637d196bdd8b>
