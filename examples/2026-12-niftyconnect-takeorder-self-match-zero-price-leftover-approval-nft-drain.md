# NiftyConnect — the old exchange never checked that the NFT's owner was the seller who signed the order, so a self-matched zero-price order spent anyone's leftover approval — NiftyConnect Exchange / Ethereum — 2026-12-14

**Loss:** **372 NFTs from 78 users, ~\$12.9K**, per SlowMist's hack list, which describes the platform as offline for about four years and gives \$12,900 (relayed through a summarising fetch; the 372 / 78 / \$12,900 figures are not independently confirmed by OAK). OAK's own count of `takeOrder_` calls to the exchange contract on 2026-12-14 is lower: **74 transactions, each moving one NFT, from 28 distinct owners** (traced by OAK; the gap to 372 / 78 is unexplained, see Open questions). No operator statement, compensation or recovery was found.

**OAK Techniques observed:** **OAK-T9.004** (Access-Control Misconfiguration — *primary, reported*. The exchange's `takeOrder_` accepted an order in which one party was both buyer and seller at price 0, and moved a token without checking that the token's owner was the seller who signed the order. That is the *misvalidated authorisation* sub-pattern: the check is made against the wrong subject. See [`techniques/T9.004-access-control-misconfiguration.md`](../techniques/T9.004-access-control-misconfiguration.md)). **OAK-T4.005** (`setApprovalForAll` NFT Drainer — *secondary, closest fit and a boundary case*: the exposure was the standing `setApprovalForAll`-style approvals victims had granted the exchange years earlier; unlike a T4.005 drainer, no victim was tricked into a new signature). See [`techniques/T4.005-setapprovalforall-nft-drainer.md`](../techniques/T4.005-setapprovalforall-nft-drainer.md).

**Attribution:** **unattributed**. Five externally owned accounts called `takeOrder_` on the day; whether they are one actor is not established (no common funder was traced).

**Key teaching point:** **An exchange that holds standing approvals must check, inside the contract, that the owner of the asset is the party who signed the order. Users must revoke approvals to marketplaces that are no longer maintained.** Both halves failed here: the contract trusted the order's own description of who was selling, and thousands of wallets still pointed an approval at a contract nobody had touched for years. A product that is switched off stays a live spender until every approval to it is revoked.

## Summary

On 2026-12-14 a series of callers used NiftyConnect's old Ethereum exchange contract, [`0xaD7Ce050E176fDF23520330f0E7F342276b3c891`](https://etherscan.io/address/0xaD7Ce050E176fDF23520330f0E7F342276b3c891), to take NFTs from wallets that had approved it. The analysis that SlowMist cites says the attacker sends `takeOrder_` with an order in which they are both buyer and seller at price 0, and the instructions embedded in the order transfer the victim's token to the attacker. OAK's trace shows the pattern: 74 `takeOrder_` transactions between 03:39:35 and 23:33:47 UTC, each calling the contract with no ETH, each moving one NFT from some other wallet to the calling account. At least one of the five accounts then sold the NFTs it took through the Seaport contract (a Bored Ape, an Azuki and two Invisible Friends in the first batch), unwrapped the WETH proceeds and sent about 8.77 ETH on. The other four accounts' onward movements were not traced. NiftyConnect's operator made no statement that OAK could find.

## Timeline (UTC)

**Entry** (standing approvals, exchange flaw) → **Preparation** (undisclosed) → **Execution** (`takeOrder_` self-match) → **Money** (sale on Seaport, unwrap, onward) → **Response** (revoke warning). Times are from the block timestamps of the transactions, traced by OAK.

| When | What happened | OAK |
|---|---|---|
| Years before 2026-12-14 (dates undisclosed) | Users approved the NiftyConnect exchange to move their NFTs so they could list or buy; the approvals were never revoked. SlowMist describes the platform as offline for about four years. | — |
| Before 2026-12-14 (undisclosed) | The `takeOrder_` flaw existed in the deployed exchange. How and when the attacker found it is undisclosed. | T9.004 |
| 2026-12-14 03:39:35, tx [`0x41a054a75ed693b9fd96bf2f37ffe9060f30cd1ff13ddfc1e20e6f76d0ad1263`](https://etherscan.io/tx/0x41a054a75ed693b9fd96bf2f37ffe9060f30cd1ff13ddfc1e20e6f76d0ad1263) | First observed `takeOrder_` from [`0x3b56568b1633E2593A166F23729334c828C9Cfb6`](https://etherscan.io/address/0x3b56568b1633E2593A166F23729334c828C9Cfb6): Bored Ape Yacht Club #6866 moves from [`0xC46c7b6b9f8369E61531e6ffb223217fdBC59BD9`](https://etherscan.io/address/0xC46c7b6b9f8369E61531e6ffb223217fdBC59BD9) to the caller. | T9.004 |
| 2026-12-14 03:41:35 to 04:19:23 | 29 `takeOrder_` transactions from the same account in total, taking Azuki, Invisible Friends, Rarible, VAPES and 17 Blades of Valor Hero NFTs; the last is [`0x40e4817f1c5f6d769e998cca688c49fbe198140077b53a651e2de42a2bc4cf85`](https://etherscan.io/tx/0x40e4817f1c5f6d769e998cca688c49fbe198140077b53a651e2de42a2bc4cf85) (VAPE #2665 from [`0xB2917A33d9a920ffbDeF0984e273C787EF25AB46`](https://etherscan.io/address/0xB2917A33d9a920ffbDeF0984e273C787EF25AB46)). | T9.004, T4.005 |
| 2026-12-14 03:50:47, tx [`0x8bfec5886836e59d70a65544b9d15574c7ef6e99016eaa9fd9ad838d1bdebc80`](https://etherscan.io/tx/0x8bfec5886836e59d70a65544b9d15574c7ef6e99016eaa9fd9ad838d1bdebc80) | After a `setApprovalForAll` on the BAYC contract, `matchAdvancedOrders` on Seaport sends BAYC #6866 to [`0x7eB662B4630aB3c45F8A140d13749EE141334ea2`](https://etherscan.io/address/0x7eB662B4630aB3c45F8A140d13749EE141334ea2); the attacker account receives 7.8408 WETH and [`0x0000a26b00c1F0DF003000390027140000fAa719`](https://etherscan.io/address/0x0000a26b00c1F0DF003000390027140000fAa719) receives 0.0792 WETH. | — |
| 2026-12-14 03:51:59, 04:21:11 and 04:23:11 | Three more Seaport sales: Azuki #3949 (tx [`0xcbf1d1a5651eb6790990c77278509638f7d1d5bbdc357a4f854d71e2911351a1`](https://etherscan.io/tx/0xcbf1d1a5651eb6790990c77278509638f7d1d5bbdc357a4f854d71e2911351a1), 0.48807 WETH to the attacker), Invisible Friends #1006 (tx [`0xb38a5af85acf5777bd107af00ca41700951c8b7b575473d3124a46f51453d908`](https://etherscan.io/tx/0xb38a5af85acf5777bd107af00ca41700951c8b7b575473d3124a46f51453d908), 0.2178 WETH) and #1601 (tx [`0x44c5703472c1de3f5f27fb7de9bbb27289a99cc88db79b8a5d2aad57e6fd34ef`](https://etherscan.io/tx/0x44c5703472c1de3f5f27fb7de9bbb27289a99cc88db79b8a5d2aad57e6fd34ef), 0.21681 WETH). | — |
| 2026-12-14 04:00:35 and 04:24:35 | The account sends 8.32887 WETH (tx [`0xf10425a12c086914834b01773d272f1c6e51277cd7c6a63fb28130f29c39ae98`](https://etherscan.io/tx/0xf10425a12c086914834b01773d272f1c6e51277cd7c6a63fb28130f29c39ae98)) and 0.43461 WETH (tx [`0xfc49e9b8b2ea64f8778591239a6be494028c566f179a825a8d7e9f3375cdab59`](https://etherscan.io/tx/0xfc49e9b8b2ea64f8778591239a6be494028c566f179a825a8d7e9f3375cdab59)) through `snwap` on the contract [`0xAC4c6e212A361c968F1725b4d055b47E63F80b75`](https://etherscan.io/address/0xAC4c6e212A361c968F1725b4d055b47E63F80b75); the WETH is burned in the same call, that is, taken out as ETH. | — |
| 2026-12-14 04:25:11 and 04:26:11 | The account sends 1 ETH (tx [`0x9e57dcdba6125ff7f8687b6e6a3367c4aed729bcb8be46552d2098ff4c965f0a`](https://etherscan.io/tx/0x9e57dcdba6125ff7f8687b6e6a3367c4aed729bcb8be46552d2098ff4c965f0a)) and 7.766056193589615869 ETH (tx [`0x05d5dcc2c2a81d4f58151041f2951d2c89f5bdf37f90eeccf491dace7dda6fd6`](https://etherscan.io/tx/0x05d5dcc2c2a81d4f58151041f2951d2c89f5bdf37f90eeccf491dace7dda6fd6)) to [`0xe4e7cF241ECD673e91a721Cb59D0c398e8181Fbe`](https://etherscan.io/address/0xe4e7cF241ECD673e91a721Cb59D0c398e8181Fbe). | — |
| 2026-12-14 04:27:47, tx [`0xe3dec6650ea94c87163fd8e11c686cebc2c5a429bae9a31cbcd1675962c011b3`](https://etherscan.io/tx/0xe3dec6650ea94c87163fd8e11c686cebc2c5a429bae9a31cbcd1675962c011b3) | `0xe4e7cF…` calls `execute` on the contract [`0xfC87DA99070aD1Cb751763b1Ca5B01bA9186BBd3`](https://etherscan.io/address/0xfC87DA99070aD1Cb751763b1Ca5B01bA9186BBd3) with 8.76376404670825 ETH, which the contract forwards to the WETH contract. Onward path undisclosed. | — |
| 2026-12-14 14:56:17 | An independent researcher posts the mechanism and tells users to revoke approvals to the contract. | response |
| 2026-12-14 15:49:47 to 23:33:47 | Four more accounts call `takeOrder_` during the rest of the day: [`0x44ab518E261788dA2a088963Aca8F12DFd063ACc`](https://etherscan.io/address/0x44ab518E261788dA2a088963Aca8F12DFd063ACc) (5 calls, from 15:49:47; its NFTs go to [`0xaD1aa6b6c16Bd45e45953EA3cD9F27fEF7Aad054`](https://etherscan.io/address/0xaD1aa6b6c16Bd45e45953EA3cD9F27fEF7Aad054)), [`0xc9abf4939fD346C9c73dE66389109ddC0F4Ae781`](https://etherscan.io/address/0xc9abf4939fD346C9c73dE66389109ddC0F4Ae781) (9 calls, 18:00:47 to 18:09:23), [`0x555f4C3E9ca276255D7bc09b4921d707bDf96e83`](https://etherscan.io/address/0x555f4C3E9ca276255D7bc09b4921d707bDf96e83) (4 calls, 22:33:47 to 22:50:35) and [`0xf8De7f08429D091F3FF2E05d7C20fAE2c588E41c`](https://etherscan.io/address/0xf8De7f08429D091F3FF2E05d7C20fAE2c588E41c) (27 calls, 23:20:11 to 23:33:47). Their onward movements were not traced. | T9.004 |

Key addresses:

- Vulnerable NiftyConnect exchange (Etherscan-labelled `NiftyConnectExchange`) — [`0xaD7Ce050E176fDF23520330f0E7F342276b3c891`](https://etherscan.io/address/0xaD7Ce050E176fDF23520330f0E7F342276b3c891)
- First attacker account (29 calls, sold on Seaport) — [`0x3b56568b1633E2593A166F23729334c828C9Cfb6`](https://etherscan.io/address/0x3b56568b1633E2593A166F23729334c828C9Cfb6)
- Receiver of 8.766 ETH — [`0xe4e7cF241ECD673e91a721Cb59D0c398e8181Fbe`](https://etherscan.io/address/0xe4e7cF241ECD673e91a721Cb59D0c398e8181Fbe), onward to the contract [`0xfC87DA99070aD1Cb751763b1Ca5B01bA9186BBd3`](https://etherscan.io/address/0xfC87DA99070aD1Cb751763b1Ca5B01bA9186BBd3). Several other addresses sharing its first four and last four characters sent the first attacker account dust amounts (1e-9 to 1e-7 ETH) on 2026-12-14 (for example [`0xe4e7999EE195461420f3B58e5C5CBc5F65B31FBe`](https://etherscan.io/address/0xe4e7999EE195461420f3B58e5C5CBc5F65B31FBe)); that is a lookalike pattern, so compare whole addresses.
- Other `takeOrder_` callers — [`0x44ab518E261788dA2a088963Aca8F12DFd063ACc`](https://etherscan.io/address/0x44ab518E261788dA2a088963Aca8F12DFd063ACc), [`0xc9abf4939fD346C9c73dE66389109ddC0F4Ae781`](https://etherscan.io/address/0xc9abf4939fD346C9c73dE66389109ddC0F4Ae781), [`0x555f4C3E9ca276255D7bc09b4921d707bDf96e83`](https://etherscan.io/address/0x555f4C3E9ca276255D7bc09b4921d707bDf96e83), [`0xf8De7f08429D091F3FF2E05d7C20fAE2c588E41c`](https://etherscan.io/address/0xf8De7f08429D091F3FF2E05d7C20fAE2c588E41c)
- Seaport contract used for the sales — [`0x0000000000000068F116a894984e2DB1123eB395`](https://etherscan.io/address/0x0000000000000068F116a894984e2DB1123eB395)

## Fund flow

Traced by OAK from Ethereum transactions (`verified: oak`) for the first account only: one NFT taken, then the four sales and the onward ETH. The other 70 transfers are counted in the table above but not drawn. Amounts in WETH and ETH; no USD figure is derived.

```oak-flow
as_of: 2026-12-18T00:00Z
nodes:
  - {id: v1, chain: ethereum, address: 0xC46c7b6b9f8369E61531e6ffb223217fdBC59BD9, role: victim, label: "Owner of BAYC #6866"}
  - {id: nc, chain: ethereum, address: 0xaD7Ce050E176fDF23520330f0E7F342276b3c891, role: vulnerable-contract, label: "NiftyConnect exchange"}
  - {id: atk, chain: ethereum, address: 0x3b56568b1633E2593A166F23729334c828C9Cfb6, role: attacker-eoa, label: "First attacker account"}
  - {id: sea, chain: ethereum, address: 0x0000000000000068F116a894984e2DB1123eB395, role: dex, label: "Seaport (NFT sales)"}
  - {id: rcv, chain: ethereum, address: 0xe4e7cF241ECD673e91a721Cb59D0c398e8181Fbe, role: attacker-receiver, label: "Receiver of the ETH"}
  - {id: fwd, chain: ethereum, address: 0xfC87DA99070aD1Cb751763b1Ca5B01bA9186BBd3, role: unknown, label: "Contract that forwarded the ETH to WETH"}
edges:
  - {from: v1, to: nc, asset: BAYC#6866, amount: 1, tx: 0x41a054a75ed693b9fd96bf2f37ffe9060f30cd1ff13ddfc1e20e6f76d0ad1263, time: 2026-12-14T03:39:35Z, technique: T9.004, verified: oak}
  - {from: nc, to: atk, asset: BAYC#6866, amount: 1, tx: 0x41a054a75ed693b9fd96bf2f37ffe9060f30cd1ff13ddfc1e20e6f76d0ad1263, time: 2026-12-14T03:39:35Z, technique: T9.004, verified: oak}
  - {from: atk, to: sea, asset: BAYC#6866, amount: 1, tx: 0x8bfec5886836e59d70a65544b9d15574c7ef6e99016eaa9fd9ad838d1bdebc80, time: 2026-12-14T03:50:47Z, verified: oak}
  - {from: sea, to: atk, asset: WETH, amount: 7.8408, tx: 0x8bfec5886836e59d70a65544b9d15574c7ef6e99016eaa9fd9ad838d1bdebc80, time: 2026-12-14T03:50:47Z, verified: oak}
  - {from: sea, to: atk, asset: WETH, amount: 0.48807, tx: 0xcbf1d1a5651eb6790990c77278509638f7d1d5bbdc357a4f854d71e2911351a1, time: 2026-12-14T03:51:59Z, verified: oak}
  - {from: sea, to: atk, asset: WETH, amount: 0.2178, tx: 0xb38a5af85acf5777bd107af00ca41700951c8b7b575473d3124a46f51453d908, time: 2026-12-14T04:21:11Z, verified: oak}
  - {from: sea, to: atk, asset: WETH, amount: 0.21681, tx: 0x44c5703472c1de3f5f27fb7de9bbb27289a99cc88db79b8a5d2aad57e6fd34ef, time: 2026-12-14T04:23:11Z, verified: oak}
  - {from: atk, to: rcv, asset: ETH, amount: 1, tx: 0x9e57dcdba6125ff7f8687b6e6a3367c4aed729bcb8be46552d2098ff4c965f0a, time: 2026-12-14T04:25:11Z, verified: oak}
  - {from: atk, to: rcv, asset: ETH, amount: 7.766056193589615869, tx: 0x05d5dcc2c2a81d4f58151041f2951d2c89f5bdf37f90eeccf491dace7dda6fd6, time: 2026-12-14T04:26:11Z, verified: oak}
  - {from: rcv, to: fwd, asset: ETH, amount: 8.76376404670825, tx: 0xe3dec6650ea94c87163fd8e11c686cebc2c5a429bae9a31cbcd1675962c011b3, time: 2026-12-14T04:27:47Z, verified: oak}
```

The four sales paid the account 7.8408 + 0.48807 + 0.2178 + 0.21681 = 8.76348 WETH, which equals the 8.32887 + 0.43461 WETH it passed through `snwap`. The 8.766056 ETH it sent on is slightly higher than that, so the account held a little ETH from before. The Seaport fee recipient took 0.0792 WETH on the first sale and smaller amounts on the others (the transfers are in the transactions linked above). Whether the other 69 NFTs were sold or held, and where the other four accounts sent their proceeds, is not traced.

## Root-cause evidence

- **Technique:** OAK-T9.004
- **Source:** <https://x.com/0xQuit/status/2132489862569738746>; <https://hacked.slowmist.io/>
- **Source type:** independent-researcher
- **Confidence:** reported
- **Evidence:** The researcher's post (2026-12-14 14:56:17 UTC) says: "The exchange never checks that the token's owner is the seller who signed the order, so anyone with a leftover approval to that contract can be drained." SlowMist's hack list relays the same flaw, describing it as a failure to verify NFT ownership, and takes its reference from that post, so it is not a second independent analysis. OAK's own trace agrees with the effect: 74 zero-value `takeOrder_` calls on the contract each moved one NFT from a different owner to the caller. OAK has not decompiled the contract or replayed a transaction to see the order fields. NiftyConnect gave no statement, so the mechanism is not operator-confirmed. Not established: the order structure in detail, the exact count of victims and NFTs, and whether the five accounts are one actor.

## Public references

- `[quitx2026]` — 0xQuit (X), "Someone is draining NFTs from anyone who ever approved the old NiftyConnect marketplace contract" (2026-12-14): <https://x.com/0xQuit/status/2132489862569738746>
- `[slowmisthacked2026]` — SlowMist Hacked, NiftyConnect entry (2026-12-14), figures 372 NFTs, 78 users, \$12,900, attack method "Smart Contract Vulnerability" (relayed through a summarising fetch, so paraphrased here): <https://hacked.slowmist.io/>
- Related, same pattern of leftover approvals spent through a flaw in a contract that held them: [`examples/2026-11-pennysia-settlement-v1-arbitrary-external-call-residual-approvals.md`](2026-11-pennysia-settlement-v1-arbitrary-external-call-residual-approvals.md).

## Open questions

- Why does the contract-level count (74 transactions, 28 owners) differ from SlowMist's 372 NFTs and 78 users? The list OAK read from Blockscout may be incomplete, other NiftyConnect contracts may have been hit, or the figure counts a different scope. SlowMist's method is undisclosed.
- Are the five calling accounts one actor?
- Where did the other 69 NFTs and the other four accounts' proceeds go?
- Did NiftyConnect or any user group publish a statement, a revoke list or a reimbursement plan? None was found.
