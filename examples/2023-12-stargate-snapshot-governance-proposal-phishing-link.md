# Stargate — an attacker bought STG to post a governance proposal on the project's Snapshot space; the proposal carried a phishing link posing as a gSTG distribution — Stargate DAO (Snapshot) / EVM wallets — 2023-12-04

**Loss:** **~\$43K** per PeckShield's alert on X, as quoted by [crypto.news](https://crypto.news/stargate-used-voting-for-a-43k-phishing-attack/) and [CryptoPotato](https://cryptopotato.com/stargate-snapshot-platform-hit-by-phishing-scam/): "Over 1K users took part in the vote, resulting in a loss of ~\$43K." crypto.news adds that the attacker's wallet balance on DeBank grew to about \$63,000 by the time of writing, with over 17,700 ARB, 4,587 OP and 2.65 ETH among its holdings. Recovery and reimbursement: none reported in the pages opened; Stargate had issued no official statement when CryptoPotato published.

**OAK Techniques observed:** **OAK-T4.009** (Pre-token Brand-Anticipation Phishing — *primary, partial fit*). The lure was a promised first phase of a "gSTG" token distribution, posted as a governance vote under the project's own Snapshot space, so users expected a reward event. The page above is written for look-alike domains; here the lure sat inside the project's own voting interface. The sources do not say what the link's page asked users to sign or approve, so no drainer Technique is declared. See [`techniques/T4.009-pre-token-brand-anticipation-phishing.md`](../techniques/T4.009-pre-token-brand-anticipation-phishing.md). Two Techniques were considered and rejected in words: operator-channel takeover does not fit, because the attacker is not reported to have compromised any account and, per crypto.news, bought 50,000 STG to be allowed to post; Snapshot-voting exploitation is deprecated and no vote result was manipulated.

**Attribution:** **unattributed** (no page opened names an actor or prints the attacker's address).

**Key teaching point:** **Treat a link inside a governance proposal as untrusted content, and gate who can post one.** The attacker needed only 50,000 STG (per crypto.news) to publish under the project's own space. A higher proposal-creation threshold or an allowlist of proposers, plus a banner on external links in the voting UI, would have removed the trust in an official channel the lure relied on.

## Summary

On 2023-12-04 a proposal appeared in Stargate's Snapshot space (stgdao.eth, per [Metaverse Post](https://mpost.io/scammer-exploits-stargate-snapshot-nets-over-43000-from-phishing-link)) announcing that the first phase of gSTG token distribution was launching, with a link for users to follow. The link was a phishing site. A LayerZero Discord moderator flagged it, and PeckShield publicised it on X, putting the damage at over 1,000 participants and about \$43K ([CryptoPotato](https://cryptopotato.com/stargate-snapshot-platform-hit-by-phishing-scam/)). The phishing domain, the proposal's full text, wallet addresses and transaction hashes are not in any page opened.

## Timeline (UTC)

Stages: **Preparation** (STG bought to meet the proposal threshold) → **Execution** (proposal with phishing link) → **Money** (undisclosed) → **Response**. Only dates, not times, are given by the sources; crypto.news was published 2023-12-04 11:43 UTC and Metaverse Post shows 12:14 am on 2023-12-04 (time zone not stated).

| When | What happened | OAK |
|---|---|---|
| Before 2023-12-04 (undisclosed) | Attacker reportedly buys 50,000 STG to gain the right to create a proposal in the Snapshot space (crypto.news). Funding source and purchase transactions: undisclosed. | — |
| 2023-12-04 (time undisclosed) | A proposal announcing the first phase of gSTG distribution is posted, with a link to a phishing site; more than 1,000 users took part in the vote. | **T4.009** |
| 2023-12-04 | Users who followed the link lose about \$43K in total; what they signed or approved is undisclosed. Attacker's holdings include 17,700+ ARB, 4,587 OP, 2.65 ETH (crypto.news). | **T4.009** |
| 2023-12-04 | A LayerZero Discord moderator flags the proposal; PeckShield posts its alert on X and says it is tracing the scammer's wallets (CryptoPotato). | response |
| 2023-12-04 | No official Stargate statement at the time of CryptoPotato's report; removal time of the proposal undisclosed. | response |

Key addresses: none. No page opened prints an attacker, victim or contract address or a transaction hash, so none are listed; the on-chain flow is undisclosed and no `## Fund flow` block is given (not required for a 2023 example).

## Root-cause evidence

- **Technique:** OAK-T4.009
- **Source:** <https://crypto.news/stargate-used-voting-for-a-43k-phishing-attack/>; <https://cryptopotato.com/stargate-snapshot-platform-hit-by-phishing-scam/>; <https://mpost.io/scammer-exploits-stargate-snapshot-nets-over-43000-from-phishing-link>
- **Source type:** news
- **Confidence:** reported
- **Evidence:** Three same-week news reports agree on the mechanism (a proposal with a phishing link in Stargate's Snapshot space) and relay the same PeckShield figure. None is from Stargate, Snapshot or a forensic write-up with addresses. Unknown: the phishing domain, what the site asked users to sign, the exact proposal text, how long it stayed up. The \$43K is PeckShield's figure via press, not an audited total. The incident was supplied to OAK as 2023-12-05; every source opened dates it 2023-12-04. Technique fit is partial, see above.

## Public references

- `[cryptonews2023stargate]` — crypto.news, "Stargate used voting for a \$43K phishing attack" (2023-12-04): <https://crypto.news/stargate-used-voting-for-a-43k-phishing-attack/>
- `[cryptopotato2023stargate]` — CryptoPotato, "Stargate Snapshot Platform Hit by Phishing Scam" (2023-12-04): <https://cryptopotato.com/stargate-snapshot-platform-hit-by-phishing-scam/>
- `[mpost2023stargate]` — Metaverse Post, "Scammer exploits Stargate Snapshot, nets over \$43,000 from phishing link" (2023-12-04): <https://mpost.io/scammer-exploits-stargate-snapshot-nets-over-43000-from-phishing-link>
