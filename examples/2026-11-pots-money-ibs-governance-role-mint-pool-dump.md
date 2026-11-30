# POTS Money — the governance address could mint 1 billion IBS into the vault and sell it into the IBS/USDT pool — POTS Money (IBS) / BNB Chain — 2026-11-29

**Loss:** **~\$5.71M USDT** — the first transaction sold 1,000,000,000 IBS into the IBS/USDT pool and the vault received **5,710,306.08983516 USDT** (traced by OAK, [tx](https://bscscan.com/tx/0xb4afba99752a799184c642046d9a9ef950c27f5204790f477901b83550136cd6)); Blockaid, PeckShield, Lookonchain and Defimon all give ~\$5.7M. Blockaid reported ~2 mint-and-dump sequences. No recovery or freeze is reported in any page read. The project has published no statement in the sources read.

**OAK Techniques observed:** **OAK-T5.003** (Hidden-Mint Dilution — *primary, established on-chain*: IBS was minted from the zero address to the vault contract and sold into the pool in one transaction; see [`techniques/T5.003-hidden-mint-dilution.md`](../techniques/T5.003-hidden-mint-dilution.md)). **OAK-T11.014** (Operator Privileged-Key Compromise — *reported by Defimon only*: its alert says "the governance private key itself appears compromised". The project has not confirmed it, and an insider or a misused role is not excluded; see [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md)).

**Attribution:** **unattributed.** The calling address ([`0xED8b85788E15305c59De904fCAAC0F2c9c4Bd41b`](https://bscscan.com/address/0xED8b85788E15305c59De904fCAAC0F2c9c4Bd41b)) is the contract's governance role. Whether its key was stolen or used by the team is not established by any source read.

**Key teaching point:** **A role that can mint the pool's own token into a contract that also sells it can empty the pool's USDT in one transaction.** A mint cap, a timelock on mint and treasury-change calls, and a multisig for the governance role break this at the point where one key becomes sufficient.

## Summary

At 04:47 UTC on 2026-11-29 the governance address of POTS Money's IBS vault called the vault on BNB Chain. In one transaction 1,000,000,000 IBS were minted to the vault, sent to the IBS/USDT pool (PancakeSwap V2 per rektradar), and 5,710,306.08983516 USDT came back to the vault (traced by OAK). Eleven seconds later the same address called the vault again and 5,710,431.32796543 USDT left it for a new address. Blockaid flagged an ongoing exploit at 04:59 UTC, Lookonchain posted at 05:30 and Defimon and PeckShield followed. The sources do not say how the governance role was reached. Defimon calls it a private-key compromise; Blockaid describes "a privileged governance account".

## Timeline (UTC)

Read it as three stages. **Entry**: the governance role is used, and how it was obtained is undisclosed. **Take**: mint, sale, and USDT moved out of the vault. **Money and response**: dispersal reported, no project statement found. Times for the two transactions are from the chain; the rest are from the posts.

| When | What happened | OAK |
|---|---|---|
| Before 2026-11-29 (undisclosed) | The governance address gains the ability to act on the vault. Defimon says it had operated the vault normally for about seven months. How the key or role was obtained, if it changed hands, is not published. | **T11.014** (reported) |
| 2026-11-29 (before 04:47, per Defimon, not verified by OAK) | Defimon says governance changed `usdtTreasury` to a fresh wallet. OAK did not read this call. | **T11.014** (reported) |
| 2026-11-29 04:47:23 | Governance address [`0xED8b85788E15305c59De904fCAAC0F2c9c4Bd41b`](https://bscscan.com/address/0xED8b85788E15305c59De904fCAAC0F2c9c4Bd41b) calls the vault proxy [`0xCBA922f6aff0EC8CB0703D44249456Ef779A394C`](https://bscscan.com/address/0xCBA922f6aff0EC8CB0703D44249456Ef779A394C). In [tx 0xb4afba99752a799184c642046d9a9ef950c27f5204790f477901b83550136cd6](https://bscscan.com/tx/0xb4afba99752a799184c642046d9a9ef950c27f5204790f477901b83550136cd6): 1,000,000,000 IBS minted from the zero address to the vault, sent to the pair at [`0x2a4b99a9c4544d35e8d266111c50b67fea01d53d`](https://bscscan.com/address/0x2a4b99a9c4544d35e8d266111c50b67fea01d53d), and 5,710,306.08983516 USDT sent to the vault (OAK). | **T5.003** |
| 2026-11-29 04:47:34 | Same address calls the vault again; [tx 0xfa14e80bbdd33a41faea301b9d523bf28073cc9233294095849a94a512214795](https://bscscan.com/tx/0xfa14e80bbdd33a41faea301b9d523bf28073cc9233294095849a94a512214795) moves 5,710,431.32796543 USDT from the vault to [`0x93f207f935a33df675a020846d6feaa50e56472c`](https://bscscan.com/address/0x93f207f935a33df675a020846d6feaa50e56472c) (OAK). Defimon names the function as `transferToTreasury(uint256)`. | **T11.014** (reported) |
| 2026-11-29 (minutes later) | Blockaid reports ~2 mint-and-dump sequences. Defimon says `0x93f207f935a33df675a020846d6feaa50e56472c` is dispersing the USDT in dozens of `transfer()` calls. OAK did not trace this; the public RPC returned nothing for the address. | — |
| 2026-11-29 04:59 | Blockaid posts that an exploit is ongoing, ~\$5.71M USDT drained. | response |
| 2026-11-29 05:30 | Lookonchain posts the mint-and-dump transaction. | response |
| 2026-11-29 07:15 | Defimon posts its alert with the private-key-compromise reading. | response |
| After 2026-11-29 | PeckShield says the stolen funds sit in an address shown as `0x25D21c...ccceD2`, not published in full and not the same as `0x93f207f935a33df675a020846d6feaa50e56472c`. No project statement, pause, key rotation or recovery is reported in the sources read. | — |

Key addresses:

- Governance role (caller of both transactions) — [`0xED8b85788E15305c59De904fCAAC0F2c9c4Bd41b`](https://bscscan.com/address/0xED8b85788E15305c59De904fCAAC0F2c9c4Bd41b)
- IBS vault proxy (Defimon: implementation unverified) — [`0xCBA922f6aff0EC8CB0703D44249456Ef779A394C`](https://bscscan.com/address/0xCBA922f6aff0EC8CB0703D44249456Ef779A394C)
- IBS/USDT pair that received the minted IBS — [`0x2a4b99a9c4544d35e8d266111c50b67fea01d53d`](https://bscscan.com/address/0x2a4b99a9c4544d35e8d266111c50b67fea01d53d)
- Receiver of the swept USDT — [`0x93f207f935a33df675a020846d6feaa50e56472c`](https://bscscan.com/address/0x93f207f935a33df675a020846d6feaa50e56472c)
- IBS token — [`0x255e746aBb8D9Acac00d6d023e5E63E3b8DFA7cd`](https://bscscan.com/address/0x255e746aBb8D9Acac00d6d023e5E63E3b8DFA7cd) (rektradar; OAK saw it as the minted token)
- PeckShield's holding address — `0x25D21c...ccceD2` (full address not published)

## Fund flow

```oak-flow
as_of: 2026-11-30T12:00Z
nodes:
  - {id: gov, chain: bsc, address: 0xED8b85788E15305c59De904fCAAC0F2c9c4Bd41b, role: attacker-eoa, label: "Governance address"}
  - {id: vault, chain: bsc, address: 0xCBA922f6aff0EC8CB0703D44249456Ef779A394C, role: vulnerable-contract, label: "IBS vault proxy"}
  - {id: pair, chain: bsc, address: 0x2a4b99a9c4544d35e8d266111c50b67fea01d53d, role: dex, label: "IBS/USDT pair"}
  - {id: rcv, chain: bsc, address: 0x93f207f935a33df675a020846d6feaa50e56472c, role: attacker-receiver, label: "USDT receiver"}
edges:
  - {from: vault, to: pair, asset: IBS, amount: 1000000000, tx: 0xb4afba99752a799184c642046d9a9ef950c27f5204790f477901b83550136cd6, time: 2026-11-29T04:47:23Z, technique: T5.003, verified: oak}
  - {from: pair, to: vault, asset: USDT, amount: 5710306.08983516, tx: 0xb4afba99752a799184c642046d9a9ef950c27f5204790f477901b83550136cd6, time: 2026-11-29T04:47:23Z, technique: T5.003, verified: oak}
  - {from: vault, to: rcv, asset: USDT, amount: 5710431.32796543, tx: 0xfa14e80bbdd33a41faea301b9d523bf28073cc9233294095849a94a512214795, time: 2026-11-29T04:47:34Z, technique: T11.014, verified: oak}
```

Onward movement from the receiver is reported by Defimon (dispersal in dozens of transfers) and not traced by OAK.

## Root-cause evidence

- **Technique:** OAK-T5.003
- **Source:** <https://x.com/blockaid_/status/2126903947679904206>; <https://x.com/DefimonAlerts/status/2126937985077702716>; <https://www.rektradar.xyz/web3-daily-exploits-29-nov-2026-pots-ibs-5-7m-privileged-mint/>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** The mint, the sale and the sweep to a new address are on-chain facts OAK read in the two transactions. Blockaid says a privileged governance account minted and sold; Defimon says the governance role was used and calls it a key compromise. Defimon's alert is same-day third-party analysis and is not confirmed. How the governance role was reached, and whether the team or an outsider acted, is undisclosed; no project statement was found.

## Public references

- `[blockaidpots2026]` — Blockaid on X (2026-11-29): <https://x.com/blockaid_/status/2126903947679904206>
- `[peckshieldpots2026]` — PeckShieldAlert on X (2026-11-29): <https://x.com/PeckShieldAlert/status/2126937785773039745>
- `[lookonchainpots2026]` — Lookonchain on X (2026-11-29): <https://x.com/lookonchain/status/2126911541073363403>
- `[defimonpots2026]` — DefimonAlerts on X (2026-11-29): <https://x.com/DefimonAlerts/status/2126937985077702716>
- `[rektradarpots2026]` — Rektradar, "Web3 daily exploits 29 Nov 2026" (read via summarising fetch): <https://www.rektradar.xyz/web3-daily-exploits-29-nov-2026-pots-ibs-5-7m-privileged-mint/>
- `[bscscanpots2026]` — BscScan, mint-and-sale transaction: <https://bscscan.com/tx/0xb4afba99752a799184c642046d9a9ef950c27f5204790f477901b83550136cd6>
