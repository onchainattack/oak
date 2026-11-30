# Atoshi — a developer's key, exposed through a Telegram phishing link, upgraded the Ethereum bridge router proxy to a drain-only implementation that emptied its ATOS balance — Atoshi (ATOS) bridge / Ethereum — 2026-11-27

**Loss:** **~\$60.3K** realised (Blockaid, [alert post](https://x.com/blockaid_/status/2126293475805012448): about 201.05M ATOS sold on Kyber across about 6 transactions). OAK's own check of the chain: the router proxy sent 201,049,927.16 ATOS to a new wallet; with 222,163.06 ATOS added by the same key, the wallet sold 201,272,090.23 ATOS for 60,340.589888 USDC, then swapped it to the same amount of DAI. Recovery: none reported. Reimbursement: no plan given in the pages opened ([crypto.news](https://crypto.news/atoshi-bridge-exploit-201-million-atos/)).

**OAK Techniques observed:** **OAK-T11.014** (Operator Privileged-Key Compromise — *primary*: the key that controlled the router proxy's upgrade path left the team's control and was used exactly as the contract allows). See [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md). **OAK-T6.005** (Proxy-Upgrade Malicious Switching — the use of the key: `upgradeToAndCall` pointed the live proxy at a drain-only implementation). See [`techniques/T6.005-proxy-upgrade-malicious-switching.md`](../techniques/T6.005-proxy-upgrade-malicious-switching.md). **OAK-T15.001** (Social Engineering of Operator Personnel — the entry vector as the project describes it, preliminary: a developer opened a phishing link received over Telegram). See [`techniques/T15.001-social-engineering-of-operator-personnel.md`](../techniques/T15.001-social-engineering-of-operator-personnel.md).

**Attribution:** **unattributed** (no opened source names an actor; the receiving wallet is [`0x5347eb180688ac203890f9e3ea49638ad8ecd853`](https://etherscan.io/address/0x5347eb180688ac203890f9e3ea49638ad8ecd853)).

**Key teaching point:** **The key that can upgrade a live bridge router must not be a single key a developer's chat client can reach.** Put the proxy's upgrade authority behind a multisig with a timelock, so an upgrade to an unannounced implementation cannot execute in the same minute it is sent. Here the upgrade and the sweep happened in one transaction.

## Summary

At 11:57 UTC on 2026-11-27 one address sent `upgradeToAndCall` to the Ethereum router proxy of the Atoshi bridge; the same transaction moved the proxy's whole ATOS balance (201,049,927.16 ATOS) to a freshly funded wallet. That wallet sold the tokens through KyberSwap for 60,340.589888 USDC and swapped them to DAI within about five minutes. Blockaid posted its alert at 12:34 UTC. The project's announcement at 19:48 UTC ([Atoshi](https://x.com/atoshiofficial/status/2126402828642242771)) says its preliminary findings are that a development-team member opened a phishing link shared through Telegram, exposing a private key associated with the bridge infrastructure, and that the attacker transferred "approximately 201.05 million ERC-20 ATOS tokens and sold them on the open market". It asked users to stop buying, selling, trading and bridging ATOS.

## Timeline (UTC)

Stages: **Entry** (phishing and key exposure) → **Preparation** (drain implementation) → **Execution** (upgrade and sweep) → **Money** (sale and swap) → **Response**. On-chain times are traced by OAK with `tools/explorer.py`; the deployment time is from [PandaSecurity on DEV Community](https://dev.to/pandasecurity/atoshi-bridge-exploit-phished-key-drains-201m-atos-3ffg) (block 26506384), which OAK did not check.

| When | What happened | OAK |
|---|---|---|
| Before 2026-11-27 (date undisclosed) | A developer opens a phishing link sent over Telegram; a private key tied to an internal bridge wallet is exposed. The project's own announcement ([Atoshi, 2026-11-27 19:48 UTC](https://x.com/atoshiofficial/status/2126402828642242771)) gives this as preliminary: "a malicious phishing link shared through Telegram was accessed by a member of our development team, resulting in the compromise of a private key associated with the bridge infrastructure"; how the link was delivered and whether other keys were affected: undisclosed. | **T15.001** |
| 2026-11-27 11:56:35 | Drain-only implementation [`0x344cc8cb48efb898099bf3172cbf2617f983ed1d`](https://etherscan.io/address/0x344cc8cb48efb898099bf3172cbf2617f983ed1d) deployed (per PandaSecurity; OAK confirms it is a contract with no balance, not the deployment time). RektRadar describes the implementation as unverified. | **T6.005** |
| 2026-11-27 11:57:11 | [`0x09551777f6ed0e539d989db04b424a6e9c6fe6d24c4b40411aba6900b56fd913`](https://etherscan.io/tx/0x09551777f6ed0e539d989db04b424a6e9c6fe6d24c4b40411aba6900b56fd913): [`0xbcd29657cf7bbb85cbd4126e4d439dd63e983926`](https://etherscan.io/address/0xbcd29657cf7bbb85cbd4126e4d439dd63e983926) calls `upgradeToAndCall` on the router proxy [`0xb562c02e69011b35da88afadfb7daaf44b552cb9`](https://etherscan.io/address/0xb562c02e69011b35da88afadfb7daaf44b552cb9); in the same tx 201,049,927.16 ATOS move to [`0x5347eb180688ac203890f9e3ea49638ad8ecd853`](https://etherscan.io/address/0x5347eb180688ac203890f9e3ea49638ad8ecd853). Traced by OAK. | **T11.014**, **T6.005** |
| 2026-11-27 11:58:35 | The same key sends the receiving wallet 0.08 ETH ([tx](https://etherscan.io/tx/0x42a2282639a6ae9b7092e4932870b825d52577e22a8565eaac35f139558f1689)) and 222,163.06 ATOS ([tx](https://etherscan.io/tx/0x16e53da4ed9a71c6ea45aea0fd6c9e24f34bd5849853a9aabedd1d6861fda843)). Traced by OAK. | **T11.014** |
| 2026-11-27 12:00:11 | Receiving wallet sends 201,272,090.23 ATOS to [`0x8f10b468b06c6fd214b65f87778827f7d113f996`](https://etherscan.io/address/0x8f10b468b06c6fd214b65f87778827f7d113f996) and receives 60,340.589888 USDC back in [one transaction](https://etherscan.io/tx/0x6ea4e2fe6ebfbdeca917d9c3a349055a65ded207c794e59bd6e597fa384992a7). PandaSecurity identifies it as a KyberSwap sale; Blockaid says the sales went through Kyber in about 6 transactions. Traced by OAK (the transfers; the Kyber label is from the sources). | — |
| 2026-11-27 12:02:11 | The 60,340.589888 USDC go to the Sky LitePSM pocket and the same amount of DAI comes back ([tx](https://etherscan.io/tx/0xedc929d0d29555304b8c64d1a7239e532f39519213c5279a5c32fec7638bcf79)). Traced by OAK. | — |
| 2026-11-30 (OAK check) | The DAI proceeds have not moved out of the receiving wallet in its transfer listing; the funds are held there. Traced by OAK. | — |
| 2026-11-27 12:34 | Blockaid posts that it detected an ongoing compromised-key incident and says the attack was still ongoing. | response |
| 2026-11-27 19:48 | The project asks users to pause buying, selling, trading and bridging ATOS and says it is securing infrastructure, assessing scope and evaluating recovery ([Atoshi's announcement, 19:48 UTC](https://x.com/atoshiofficial/status/2126402828642242771)). | response |
| 2026-11-27 21:55:35 | The same key sends an `execute` call to itself ([tx](https://etherscan.io/tx/0xa9a6c44c18828ffffad233ca7ab7abc660cd62580e0be8a4e2fdd751c3764ac5)). PandaSecurity says it grants and revokes roles; OAK saw only the call and no token movement. | **T11.014** |

Key addresses (all traced by OAK from the exploit transaction; roles from the transaction and PandaSecurity):

- Compromised upgrade / deployer key — [`0xbcd29657cf7bbb85cbd4126e4d439dd63e983926`](https://etherscan.io/address/0xbcd29657cf7bbb85cbd4126e4d439dd63e983926)
- Router proxy (ERC1967Proxy, victim) — [`0xb562c02e69011b35da88afadfb7daaf44b552cb9`](https://etherscan.io/address/0xb562c02e69011b35da88afadfb7daaf44b552cb9)
- Drain implementation — [`0x344cc8cb48efb898099bf3172cbf2617f983ed1d`](https://etherscan.io/address/0x344cc8cb48efb898099bf3172cbf2617f983ed1d)
- Receiving wallet — [`0x5347eb180688ac203890f9e3ea49638ad8ecd853`](https://etherscan.io/address/0x5347eb180688ac203890f9e3ea49638ad8ecd853)
- Sale counterparty — [`0x8f10b468b06c6fd214b65f87778827f7d113f996`](https://etherscan.io/address/0x8f10b468b06c6fd214b65f87778827f7d113f996)
- ATOS token — [`0x4d0528598f916fd1d8dc80e5f54a8feedcfd4b18`](https://etherscan.io/address/0x4d0528598f916fd1d8dc80e5f54a8feedcfd4b18)

## Fund flow

```oak-flow
as_of: 2026-11-30T16:20Z
nodes:
  - {id: key, chain: ethereum, address: 0xbcd29657cf7bbb85cbd4126e4d439dd63e983926, role: attacker-eoa, label: "Compromised upgrade / deployer key"}
  - {id: prx, chain: ethereum, address: 0xb562c02e69011b35da88afadfb7daaf44b552cb9, role: vulnerable-contract, label: "Atoshi router proxy"}
  - {id: rcv, chain: ethereum, address: 0x5347eb180688ac203890f9e3ea49638ad8ecd853, role: attacker-receiver, label: "Receiving wallet"}
  - {id: swp, chain: ethereum, address: 0x8f10b468b06c6fd214b65f87778827f7d113f996, role: dex, label: "Sale counterparty (Kyber sale per sources)"}
  - {id: psm, chain: ethereum, address: 0x37305b1cd40574e4c5ce33f8e8306be057fd7341, role: intermediary, label: "Sky: PSM Lite Psm Usdc A Pocket"}
edges:
  - {from: prx, to: rcv, asset: "ATOS", amount: 201049927.16487247, tx: 0x09551777f6ed0e539d989db04b424a6e9c6fe6d24c4b40411aba6900b56fd913, time: 2026-11-27T11:57:11Z, technique: T6.005, verified: oak}
  - {from: key, to: rcv, asset: "ATOS", amount: 222163.06145614, tx: 0x16e53da4ed9a71c6ea45aea0fd6c9e24f34bd5849853a9aabedd1d6861fda843, time: 2026-11-27T11:58:35Z, verified: oak}
  - {from: rcv, to: swp, asset: "ATOS", amount: 201272090.2263286, tx: 0x6ea4e2fe6ebfbdeca917d9c3a349055a65ded207c794e59bd6e597fa384992a7, time: 2026-11-27T12:00:11Z, verified: oak}
  - {from: rcv, to: psm, asset: "USDC", amount: 60340.589888, tx: 0xedc929d0d29555304b8c64d1a7239e532f39519213c5279a5c32fec7638bcf79, time: 2026-11-27T12:02:11Z, verified: oak}
```

What the trace adds beyond the sources: Blockaid's about 201.05M matches the on-chain sweep exactly (201,049,927.16 ATOS); the sold total is 201,272,090.23 ATOS because the key added 222,163.06 ATOS. The 60,340.589888 USDC proceeds were swapped one-to-one into DAI two minutes later (Sky LitePSM). In the listing of the receiving wallet's transfers, no DAI leaves it, up to 2026-11-30, so the proceeds were still there as of the trace. The wallet also shows an outgoing transfer of a token labelled USDC that the tool flags untrusted (counterfeit); it is ignored. Not traced: the individual Kyber sale legs inside the sale transaction (the explorer returned an error for its internal transactions), and the 2026-11-27 21:55 role changes.

## Root-cause evidence

- **Technique:** OAK-T11.014
- **Source:** <https://x.com/atoshiofficial/status/2126402828642242771>; <https://crypto.news/atoshi-bridge-exploit-201-million-atos/>; <https://x.com/blockaid_/status/2126293475805012448>; <https://dev.to/pandasecurity/atoshi-bridge-exploit-phished-key-drains-201m-atos-3ffg>; <https://www.rektradar.xyz/web3-daily-exploits-28-nov-2026-atoshi-60k-bridge-key/>
- **Source type:** operator
- **Confidence:** corroborated
- **Evidence:** Blockaid, a day-of third-party alert, says a compromised private key pointed the live router proxy at a drain-only implementation that moved the whole ATOS balance to a new wallet. OAK's own trace confirms the single `upgradeToAndCall` transaction and the sweep, and that the upgrade sender is the address RektRadar and PandaSecurity name as the deployer key. The project's own announcement (2026-11-27 19:48 UTC) states the entry step as "preliminary findings": a Telegram phishing link opened by a developer exposed a private key tied to the bridge infrastructure, and the attacker then "gained unauthorised access to the Ethereum-side bridge router contract". It is the operator's first-day account, not a finished investigation, so the entry vector is not confirmed. Unknown: how the link reached the developer, which other keys or systems were exposed, and whether the 21:55 role changes closed the upgrade path.

## Public references

- `[blockaid2026atoshi]` — Blockaid, alert post (2026-11-27): <https://x.com/blockaid_/status/2126293475805012448>
- `[cryptonews2026atoshi]` — crypto.news, "Atoshi urges trading halt after 201M ATOS bridge theft" (2026-11-28): <https://crypto.news/atoshi-bridge-exploit-201-million-atos/>
- `[pandasecurity2026atoshi]` — PandaSecurity on DEV Community, "Atoshi Bridge Exploit: Phished Key Drains 201M ATOS" (2026-11-28): <https://dev.to/pandasecurity/atoshi-bridge-exploit-phished-key-drains-201m-atos-3ffg>
- `[rektradar2026atoshi]` — RektRadar, daily exploits 28 Nov 2026, Atoshi entry (read through a summarising fetch): <https://www.rektradar.xyz/web3-daily-exploits-28-nov-2026-atoshi-60k-bridge-key/>
- `[atoshi2026statement]` — Atoshi (project), "URGENT SECURITY ANNOUNCEMENT" (2026-11-27 19:48 UTC), read 2026-11-30: <https://x.com/atoshiofficial/status/2126402828642242771>. An earlier post at <https://x.com/atoshiofficial/status/2126399106423967974>, linked by RektRadar, no longer resolves.
