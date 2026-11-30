# xrp.cafe — an attacker injected fake refunds and claims into the launchpad's upload process, and the marketplace's own wallets paid out ~19,400 XRP and handed over ~14,476 uncollected NFTs — XRP Ledger — 2026-11-27

**Loss:** **~19,400 XRP** and unclaimed launchpad NFTs, per [xrp.cafe's own security update](https://x.com/xrpcafe/status/2126598823493468446) ("approximately 19,400 XRP"). The independent [zerps.app](https://zerps.app/articles/xrp-cafe-exploit) analysis counted **19,390 XRP** and **14,476 NFTs** (598 issuers, about 702 collections) from the attacker account's 33,880 transactions; RektRadar's brief repeats the same figures but cites zerps.app and xrpl.to. USD value: undisclosed in the pages opened. Recovery: xrp.cafe says the funds were reported and "recovery efforts are underway"; none reported as of 2026-11-30. Reimbursement of creators or buyers: undisclosed.

**OAK Techniques observed:** **OAK-T9.004** (Access-Control Misconfiguration, applied to platform back-end logic rather than a contract: the launchpad's payout and mint wallets signed refunds and claims that no buyer had earned, so an authorisation check on who may trigger a payout or a release was missing or bypassed). See [`techniques/T9.004-access-control-misconfiguration.md`](../techniques/T9.004-access-control-misconfiguration.md). This is the nearest existing class and the fit is loose: xrp.cafe did not describe the faulty check, and a stolen signing key is not established (see Root-cause evidence). No laundering Technique is declared: the only exit seen is XRP sent to an exchange service whose onward path is not visible on the ledger.

**Attribution:** **unattributed** (no source names an actor; zerps.app says it is not known who is behind the account).

**Key teaching point:** **A platform's own hot wallets must not sign whatever its back end hands them.** Every transaction here was validly signed by xrp.cafe's wallets, and the XRP Ledger was not at fault. The payout wallet held about 19,273 XRP of float and sent 19,200 of it in one payment with the memo "ALP mint refund" to an account that had paid it nothing. A per-payment cap, a refund-against-receipt check enforced where the key signs, and an alert on any single payment above a few percent of daily volume would have stopped it. Creators can check whether a marketplace wallet is their authorised minter and remove it.

## Summary

On 2026-11-26 a new account (`ra7ZMXiv1MgqtkK4sZZ3U2F7XVcg2sBNRk`) was funded and began testing xrp.cafe's launchpad: refunds, minting and auctions ([zerps.app](https://zerps.app/articles/xrp-cafe-exploit)). On 2026-11-27 at 06:24:50 UTC xrp.cafe's payout wallet sent it 19,200 XRP as an "ALP mint refund" (OAK read this transaction on the ledger; the account had paid nothing to justify it). From 19:47 UTC xrp.cafe's two mint wallets created about 17,500 zero-price sell offers to the same account for NFTs that had been minted for buyers but never collected, and the account accepted them, taking 14,476 NFTs by 04:53 UTC on 2026-11-28. xrp.cafe cancelled the open offers, moved its XRP between wallets, and at 08:47 UTC announced that an attacker "found a way into the launchpad upload process and injected fake refunds and claims" ([xrp.cafe, post 2/6](https://x.com/xrpcafe/status/2126598823493468446)). It says user wallets and private keys were never accessed. How the injection worked, and how the attacker knew which NFTs were uncollected, is not published.

## Timeline (UTC)

Stages: **Entry** (probing, 2026-11-26) → **Execution** (fake refunds, forged mints, zero-price offers) → **Money** (exit to an exchange service) → **Response**. Times are from [zerps.app](https://zerps.app/articles/xrp-cafe-exploit) unless marked "OAK read", which means OAK read the transaction on the XRP Ledger through a public rippled node on 2026-11-30. Attacker account: `ra7ZMXiv1MgqtkK4sZZ3U2F7XVcg2sBNRk`.

| When | What happened | OAK |
|---|---|---|
| 2026-11-26 22:35:21 | The attacker account is activated with 2.210210 XRP from `rKKbNYZRqwPgZYkFWvqNUFBuscEyiFyCE`, a wallet zerps.app says XRPScan labels ChangeNOW (an exchange service); the transaction ([`66CE52AB…`](https://livenet.xrpl.org/transactions/66CE52AB8D2D2D25D3688791C0D964E1F8E75622A3DB27BADAC1D78101DCB967)) was read by OAK. | preparation |
| 2026-11-26 evening to 2026-11-27 04:12 | The account tests xrp.cafe like a new creator: a test NFT listed in an auction, then a first 0.01 XRP "ALP mint refund" it had not paid for, then 16 mints in its own collection through the mint wallet (it had named that wallet its authorised minter). | **T9.004** |
| 2026-11-27 06:24:50 | Payout wallet `rNqn2fbyCKJvG2vDjWft1fjR2dV9tfptU2` sends the account **19,200 XRP** with memo "ALP mint refund" ([`195921A6…`](https://livenet.xrpl.org/transactions/195921A6DA200D65730E4927FF32CC41326823B15A274B2B070666872327581B), OAK read). Balance falls from 19,273.51 to 73.51 XRP. zerps.app finds no incoming payment, partial-payment flag or token that could justify it. | **T9.004** |
| 2026-11-27 06:32:21 and 06:37:00 | The account sends 100 XRP and 19,100 XRP to `rffGCKC7Mk4cQ5aUGg8pfRe3MPC7Cy8gfe`, labelled FixedFloat (an exchange service) by XRPScan per zerps.app ([`D9A1A0E6…`](https://livenet.xrpl.org/transactions/D9A1A0E6D7EEA9DE74358C68A2D304EC295A3062EA8DCDB6430EDCE9C20176E3), [`65FA1706…`](https://livenet.xrpl.org/transactions/65FA1706E86BEC892D7014B5AA327DE9EBF39F28694AA4A27E98541566AE1154); OAK read). The trail on the ledger ends here. | — |
| 2026-11-27 08:58 onward | The account mints an NFT with the mutable flag and changes its URI seven times in under twelve minutes, probing the part of xrp.cafe that fetches NFT details. | **T9.004** |
| 2026-11-27 09:14:40 | xrp.cafe's mint wallet mints an NFT into the Fuzzyverse collection, one of five forged mints into other creators' collections (creators authorise the mint wallet as minter). | **T9.004** |
| 2026-11-27 19:47:31 to 2026-11-28 04:38:31 | The two mint wallets create about 17,561 zero-price offers to the attacker account for minted-but-uncollected NFTs; the account accepts them, 14,476 NFTs in all (first take 19:48:50, last 04:53:40). 10,290 came from the first mint wallet and 4,186 from the second. | **T9.004** |
| 2026-11-27 22:10:30 | Second payout, 190 XRP "ALP mint refund" (OAK read, [`D55DF56C…`](https://livenet.xrpl.org/transactions/D55DF56C56470CF8C7FEDE0ABDEE233D35F5E69DFACB83A255B02D3745AFBB37)). | **T9.004** |
| 2026-11-27 22:12 to 2026-11-28 04:20 | 33 creator-revenue payments from the payout wallet fail with `tecUNFUNDED_PAYMENT` because the float is gone. | — |
| 2026-11-28 04:07:20 | The Fuzzyverse issuer removes xrp.cafe as its authorised minter ([`97A23A23…`](https://livenet.xrpl.org/transactions/97A23A2336C59BC8E60A91535C82172F44BF2670C2402E1C21505C117F1C11CA), OAK read). | response |
| 2026-11-28 04:11:40 and 06:05:52 | xrp.cafe moves 27,000 XRP (broker wallet) and 9,750 XRP (mint wallet) to `rfiLHuUZnvwibRhDGxgJHZK4Qo2qJgtEvT` (XRPScan "xrp.cafe 5"), reading as moving its own funds out of reach ([`14EC62D5…`](https://livenet.xrpl.org/transactions/14EC62D57A1D10D1E4032C58243B2E66D7610E402BB3CD73126398EB1CCCA180), [`AD386CFB…`](https://livenet.xrpl.org/transactions/AD386CFB78096FF4869E6C85494FC821F981F4962FE423C2B3D4A4AE630739D1); OAK read). | response |
| 2026-11-28 04:53:41 to 04:55:02 | The mint wallet cancels 3,110 open offers; the attacker's later accepts fail ([`5B224864…`](https://livenet.xrpl.org/transactions/5B224864978965CB16D9ECF1BF26B165F519B6E2B5EBEAF49476938B7E39279B), OAK read). | response |
| 2026-11-28 08:47 | xrp.cafe posts a six-part security update: launchpad paused, mints closed, systems shut down, attacker-linked listings voided and NFTs blocked, keys being rotated. The site shows a closed notice by 08:46. | response |
| 2026-11-28 08:47 | At last reading the attacker account still held 14,428 NFTs and 387.79 XRP; it had sold 65 NFTs into marketplace bids for 1,064.10 XRP and a second wallet sold the forged Fuzzyverse NFT for 600 XRP (zerps.app). | — |

Key addresses (full, from the xrp.cafe statement unless noted):

- Attacker account — [`ra7ZMXiv1MgqtkK4sZZ3U2F7XVcg2sBNRk`](https://xrpscan.com/account/ra7ZMXiv1MgqtkK4sZZ3U2F7XVcg2sBNRk)
- Further wallets xrp.cafe asks buyers to avoid — [`rfqWVApXAzfMgpySsTfx89ZEssueBTgXJF`](https://xrpscan.com/account/rfqWVApXAzfMgpySsTfx89ZEssueBTgXJF) and [`rDZuhkMwYekDBisWwbp64Zfuso9tRovtJR`](https://xrpscan.com/account/rDZuhkMwYekDBisWwbp64Zfuso9tRovtJR) ([post 5/6](https://x.com/xrpcafe/status/2126598829260607786)); their role is not explained there.
- Payout wallet ("xrp.cafe 2") — [`rNqn2fbyCKJvG2vDjWft1fjR2dV9tfptU2`](https://xrpscan.com/account/rNqn2fbyCKJvG2vDjWft1fjR2dV9tfptU2)
- Mint wallet ("xrp.cafe 3") — [`rKqqb5QZXVAL3VqXJL6obfRGeHou1DtyBV`](https://xrpscan.com/account/rKqqb5QZXVAL3VqXJL6obfRGeHou1DtyBV)
- Second mint wallet ("xrp.cafe 6") — [`rfx2mVhTZzc6bLXKeYyFKtpha2LHrkNZFT`](https://xrpscan.com/account/rfx2mVhTZzc6bLXKeYyFKtpha2LHrkNZFT)
- Broker wallet ("xrp.cafe 1") — [`rpx9JThQ2y37FaGeeJP7PXDUVEXY3PHZSC`](https://xrpscan.com/account/rpx9JThQ2y37FaGeeJP7PXDUVEXY3PHZSC) (full address read from the on-chain transaction; zerps.app prints it shortened)
- "xrp.cafe 5" — [`rfiLHuUZnvwibRhDGxgJHZK4Qo2qJgtEvT`](https://xrpscan.com/account/rfiLHuUZnvwibRhDGxgJHZK4Qo2qJgtEvT) (same note)
- Exchange-service wallet that received 19,200 XRP — [`rffGCKC7Mk4cQ5aUGg8pfRe3MPC7Cy8gfe`](https://xrpscan.com/account/rffGCKC7Mk4cQ5aUGg8pfRe3MPC7Cy8gfe)
- Fuzzyverse issuer (removed xrp.cafe as minter) — [`rhtt8Xz7saSyb2Kty8zH5DP3NUwEdm1Xij`](https://xrpscan.com/account/rhtt8Xz7saSyb2Kty8zH5DP3NUwEdm1Xij)

Detection signals: a payout wallet paying "ALP mint refund" to an account with no inbound payment; one account receiving thousands of zero-price NFT offers from a marketplace wallet; source tag 101102979 on the outflows.

## Fund flow

Edges marked `verified: oak` were read on the XRP Ledger by OAK on 2026-11-30. The NFT edge and the labels (ChangeNOW, FixedFloat) are relayed from zerps.app. Onward movement after the exchange service is not visible on the ledger.

```oak-flow
as_of: 2026-11-30T12:00Z
nodes:
  - {id: cn, chain: xrp, address: rKKbNYZRqwPgZYkFWvqNUFBuscEyiFyCE, role: cex-deposit, label: "ChangeNOW (XRPScan label, per zerps.app)"}
  - {id: atk, chain: xrp, address: ra7ZMXiv1MgqtkK4sZZ3U2F7XVcg2sBNRk, role: attacker-eoa, label: "Attacker account"}
  - {id: pay, chain: xrp, address: rNqn2fbyCKJvG2vDjWft1fjR2dV9tfptU2, role: victim-hot-wallet, label: "xrp.cafe payout wallet"}
  - {id: mint, chain: xrp, address: rKqqb5QZXVAL3VqXJL6obfRGeHou1DtyBV, role: victim-hot-wallet, label: "xrp.cafe mint wallet"}
  - {id: mint2, chain: xrp, address: rfx2mVhTZzc6bLXKeYyFKtpha2LHrkNZFT, role: victim-hot-wallet, label: "xrp.cafe second mint wallet"}
  - {id: ff, chain: xrp, address: rffGCKC7Mk4cQ5aUGg8pfRe3MPC7Cy8gfe, role: cex-deposit, label: "FixedFloat (XRPScan label, per zerps.app)"}
edges:
  - {from: cn, to: atk, asset: XRP, amount: 2.21021, tx: 66CE52AB8D2D2D25D3688791C0D964E1F8E75622A3DB27BADAC1D78101DCB967, time: 2026-11-26T22:35:21Z, verified: oak}
  - {from: pay, to: atk, asset: XRP, amount: 19200, tx: 195921A6DA200D65730E4927FF32CC41326823B15A274B2B070666872327581B, time: 2026-11-27T06:24:50Z, technique: T9.004, verified: oak}
  - {from: pay, to: atk, asset: XRP, amount: 190, tx: D55DF56C56470CF8C7FEDE0ABDEE233D35F5E69DFACB83A255B02D3745AFBB37, time: 2026-11-27T22:10:30Z, technique: T9.004, verified: oak}
  - {from: atk, to: ff, asset: XRP, amount: 100, tx: D9A1A0E6D7EEA9DE74358C68A2D304EC295A3062EA8DCDB6430EDCE9C20176E3, time: 2026-11-27T06:32:21Z, verified: oak}
  - {from: atk, to: ff, asset: XRP, amount: 19100, tx: 65FA1706E86BEC892D7014B5AA327DE9EBF39F28694AA4A27E98541566AE1154, time: 2026-11-27T06:37:00Z, verified: oak}
  - {from: mint, to: atk, asset: NFT, amount: 10290, verified: source, source: zerps2026xrpcafe}
  - {from: mint2, to: atk, asset: NFT, amount: 4186, verified: source, source: zerps2026xrpcafe}
```

## Root-cause evidence

- **Technique:** OAK-T9.004
- **Source:** <https://x.com/xrpcafe/status/2126598823493468446>; <https://zerps.app/articles/xrp-cafe-exploit>
- **Source type:** operator
- **Confidence:** reported
- **Evidence:** The operator's own post says the attacker "found a way into the launchpad upload process and injected fake refunds and claims", that this moved about 19,400 XRP from a platform wallet and released unclaimed launchpad NFTs from a minting wallet, and that user wallets and keys were not accessed. The independent zerps.app analysis read the attacker account's full history and confirms from the ledger that every transaction was signed by xrp.cafe's own wallets, that no payment could justify the 19,200 XRP refund, and that the NFT list came from outside the wallets. It says the record points away from a stolen key but that xrp.cafe is rotating keys. Not published: what the "upload process" is, what exactly was injected, how the attacker obtained the list of uncollected NFTs, and whether a signing key was involved. The mechanism is therefore one operator sentence plus on-chain pattern, so confidence stays reported. Technique fit is loose, as noted above.

## Public references

- `[xrpcafe2026]` — xrp.cafe, security update thread, 2026-11-28 08:47 UTC: [post 1/6](https://x.com/xrpcafe/status/2126598820981100563), [2/6](https://x.com/xrpcafe/status/2126598823493468446), [3/6](https://x.com/xrpcafe/status/2126598825410241010), [4/6](https://x.com/xrpcafe/status/2126598827327041996), [5/6](https://x.com/xrpcafe/status/2126598829260607786), [6/6](https://x.com/xrpcafe/status/2126598831290671561)
- `[zerps2026xrpcafe]` — zerps.app, "xrp.cafe exploit" analysis (read 2026-11-30): <https://zerps.app/articles/xrp-cafe-exploit>
- `[rektradar2026-11-29]` — RektRadar, daily exploits 2026-11-29 (UPDATE section, secondary): <https://www.rektradar.xyz/web3-daily-exploits-29-nov-2026-pots-ibs-5-7m-privileged-mint/>
