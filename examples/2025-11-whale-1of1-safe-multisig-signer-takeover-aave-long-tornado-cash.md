# Unnamed whale — a 1-of-1 Safe multisig lost its sole signer to an attacker within minutes of creation, and the attacker drained the funds in stages through Tornado Cash while unwinding an Aave leveraged long — Gnosis Safe, Aave v3 / Ethereum — 2025-11-04

**Loss:** **~\$27.3M** per [PeckShield](https://x.com/PeckShieldAlert/status/2001506013565079924) on 2025-12-18 (a first alert, not an audited total). Other estimates are higher: about \$38M per [Specter](https://x.com/SpecterAnalyst/status/2001302088094191679) on 2025-12-17, and "may exceed \$40 million" per Hacken Extractor's head of forensics in [Cointelegraph](https://cointelegraph.com/news/attacker-seizes-whale-multisig-drains-40m-in-stages). By 2025-12-18, 4,100 ETH (about \$12.6M) had gone through Tornado Cash and about \$2M sat in liquid assets (PeckShield); [The Block](https://www.theblock.co/news/regulation/2026-01-06-crypto-hacker-launders-more-eth-from-compromised-multisig-as-27m-exploit-unfolds-peckshield-384441) reported 6,300 ETH (about \$19.4M) mixed by 2026-01-06. Recovery: none reported in the pages opened. The victim is not named in any source opened.

**OAK Techniques observed:** **OAK-T11.014** (Operator Privileged-Key Compromise — *primary*). The attacker held, or obtained, the one key that authorised everything on the victim's Safe and used it as the contract allows: it replaced the signer and then moved the assets. How the key was obtained is undisclosed. See [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md). The Technique page is written for protocol operators; a private holder's key is the same class, since the page's defining feature is a correctly signed action by a key that left its owner's control. A separate multisig-contract-manipulation Technique was considered and not declared: it describes altering the logic of an in-use custodial multisig after signer access, whereas here the only change reported is the owner swap on a wallet that was minutes old. No laundering Technique is declared: the sources say 100 ETH deposits to Tornado Cash but give no transaction hashes.

**Attribution:** **unattributed** (no source opened names an actor; the attacker address is [`0x1fCf1F5C801feBc1009FcC8ED9c8349C367d23Ac`](https://etherscan.io/address/0x1fCf1F5C801feBc1009FcC8ED9c8349C367d23Ac) per Specter and PeckShield-based reports).

**Key teaching point:** **A multisig with a threshold of one is a single key with extra steps; check the threshold and the owner list the moment a Safe is created, before funding it.** Specter's own timeline shows funds moving into the new Safe and the signer being changed to another address in the same window; Hacken's forensics head says a 1-of-1 is "not a multisig conceptually" ([Cointelegraph](https://cointelegraph.com/news/attacker-seizes-whale-multisig-drains-40m-in-stages)). A second independent signer, and a read of the Safe's owners from a source other than the creation UI, would have made the swap a visible two-party event.

## Summary

On 2025-11-04 a private holder's address created a Safe multisig configured 1-of-1 and moved funds into it. Within minutes the Safe's signer was changed to a different address and the assets were drained (Specter; Hacken via Cointelegraph). Tornado Cash deposits began the same day and continued in batches into mid-December. The attacker also took over the Safe's open Aave leveraged long (about \$25M of ETH supplied against \$12.3M of DAI borrowed per PeckShield) and later withdrew collateral from it in stages, keeping the borrow open so the position was not liquidated ([The Block](https://www.theblock.co/news/regulation/2026-01-06-crypto-hacker-launders-more-eth-from-compromised-multisig-as-27m-exploit-unfolds-peckshield-384441)). The incident became public on 2025-12-17 and 2025-12-18, six weeks after it began, when Specter and PeckShield posted it. Whether the victim's key leaked at creation, a third party helped set up the wallet, or the attacker created the multisig for the victim is not established.

## Timeline (UTC)

Stages: **Entry** (the Safe is created and the signer replaced) → **Execution** (drain) → **Money** (Tornado Cash, Aave unwinding) → **Response** (public alerts). Times are from [Cointelegraph](https://cointelegraph.com/news/attacker-seizes-whale-multisig-drains-40m-in-stages) unless stated.

| When | What happened | OAK |
|---|---|---|
| Before 2025-11-04 (undisclosed) | How the signing key reached the attacker is undisclosed. Specter suggests the key leaked during creation or that the victim trusted a third party to help with setup; Hacken's forensics head suggests the thief created the wallet and moved funds in. | **T11.014** |
| 2025-11-04 07:46 | The victim's address creates the 1-of-1 multisig. | — |
| 2025-11-04 ~07:52 | Ownership moves to the attacker, six minutes after creation. | **T11.014** |
| 2025-11-04 (time in dispute) | Specter says funds moved into the Safe at 07:48:11 and the main wallet, also the signer wallet, was drained of all tokens at 08:23:23 (his post gives no time zone and writes the date as "04-11-2025"; the Cointelegraph times are UTC). | **T11.014** |
| 2025-11-04 onward | First Tornado Cash deposits: 1,000 ETH on 2025-11-04, then smaller batches to mid-December (Cointelegraph). Specter counts 41 deposits of 100 ETH, 4,100 ETH in all. No transaction hashes in any source opened. | — |
| 2025-12-17 | Specter posts the timeline and the victim and attacker addresses; estimates \$38M lost. | response |
| 2025-12-18 | PeckShield alerts: about \$27.3M drained, \$12.6M laundered, attacker still controls the Safe and its Aave long. Hacken puts the total above \$40M with about \$25M still on the Safe. | response |
| Before 2026-01-06 | Attacker withdraws a further 1,000 ETH from the Aave position and sends it to Tornado Cash; total mixed reaches about 6,300 ETH. The borrow stays open to avoid liquidation. | — |

Key addresses:

- Victim's main wallet (also the Safe's signer) — [`0xde5f44D24d2d5300171A2B0188a0f785b051e965`](https://etherscan.io/address/0xde5f44D24d2d5300171A2B0188a0f785b051e965) (Specter)
- Attacker — [`0x1fCf1F5C801feBc1009FcC8ED9c8349C367d23Ac`](https://etherscan.io/address/0x1fCf1F5C801feBc1009FcC8ED9c8349C367d23Ac) (Specter). The Block prints this same address as the compromised Safe itself, and [Bitcoinsensus](https://www.bitcoinsensus.com/news/blockchain/whale-multisig-38m-hack-key-compromise-and-a-hanging-long-on-aave) describes it as an attacker address tied to a Safe holding the Aave position. The sources conflict on its role. The Safe's own address is not given separately in any page opened.

## Where the funds went (hops undisclosed)

Fund flow undisclosed. No page opened gives transaction hashes or the hop addresses of the Tornado Cash deposits or the Aave withdrawals, so no `oak-flow` block is written (not required for examples dated before 2026-11). Open: tx hashes of the Safe creation, the owner swap, the drain and the 41 Tornado Cash deposits; the Safe's own address; where the roughly \$2M of liquid assets went.

## Root-cause evidence

- **Technique:** OAK-T11.014
- **Source:** <https://x.com/PeckShieldAlert/status/2001506013565079924>; <https://x.com/SpecterAnalyst/status/2001302088094191679>; <https://cointelegraph.com/news/attacker-seizes-whale-multisig-drains-40m-in-stages>; <https://www.theblock.co/news/regulation/2026-01-06-crypto-hacker-launders-more-eth-from-compromised-multisig-as-27m-exploit-unfolds-peckshield-384441>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** PeckShield attributes the loss to "a private key compromise"; Specter and Hacken's forensics head give the on-chain sequence (1-of-1 Safe created, owner swapped to the attacker within minutes, funds drained, Tornado Cash deposits). These are same-month third-party analyses with no victim statement and no transaction hashes opened, so the mechanism is reported, not confirmed. The entry vector is open: key leak at creation, a malicious helper, or an attacker-built wallet. The loss figure ranges from \$27.3M to above \$40M across sources.

## Public references

- `[peckshield2025multisig]` — PeckShield on X (2025-12-18): <https://x.com/PeckShieldAlert/status/2001506013565079924>
- `[specter2025multisig]` — Specter on X (2025-12-17): <https://x.com/SpecterAnalyst/status/2001302088094191679>
- `[cointelegraph2025multisig]` — Cointelegraph, "Attacker seizes whale multisig, drains \$40M in stages" (2025-12-18): <https://cointelegraph.com/news/attacker-seizes-whale-multisig-drains-40m-in-stages>
- `[theblock2026multisig]` — The Block, "Crypto hacker launders more ETH from compromised multisig as \$27M exploit unfolds: PeckShield" (2026-01-06): <https://www.theblock.co/news/regulation/2026-01-06-crypto-hacker-launders-more-eth-from-compromised-multisig-as-27m-exploit-unfolds-peckshield-384441>
- `[cryptopotato2025multisig]` — CryptoPotato, "Crypto Whale Loses \$38M in Multisig Exploit": <https://cryptopotato.com/crypto-whale-loses-38m-in-multisig-exploit/>
- `[bitcoinsensus2025multisig]` — Bitcoinsensus, "Whale Multisig \$38M Hack: Key Compromise and a Hanging Long on Aave" (2025-12-19): <https://www.bitcoinsensus.com/news/blockchain/whale-multisig-38m-hack-key-compromise-and-a-hanging-long-on-aave>
