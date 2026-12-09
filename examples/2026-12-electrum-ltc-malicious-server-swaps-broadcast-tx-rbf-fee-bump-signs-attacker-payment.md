# Electrum-LTC — malicious servers swap a just-broadcast transaction for an unsigned lookalike-address copy, and a fee bump signs it — Electrum-LTC / Litecoin — 2026-12-01

**Loss:** **Undisclosed.** The Litecoin Foundation says "This has caused real losses" but gives no amount, count of victims or address. The upstream Electrum advisory says Electrum received two user reports; one user "bumped the fee of tx2 and lost money", with no figure. A Binance Square post relaying the advisory says the amount is undisclosed. Recovery: undisclosed.

**OAK Techniques observed:** **OAK-T4.003** (Address Poisoning, *nearest existing fit, partial: primary*, operator-stated). The wallet shows a transaction the attacker injected into the user's history, paying an address ground to match the last four characters of the intended recipient, and the user's own fee bump then signs it. T4.003 covers lookalike addresses placed in a victim's wallet history, and its control (full-address verification before signing) is the one the Litecoin Foundation recommends. It does not cover the server-side part: a wallet server swallowing a broadcast and the client skipping signature checks on unconfirmed transactions. That part has no OAK Technique (see Open questions). See [`techniques/T4.003-address-poisoning.md`](../techniques/T4.003-address-poisoning.md).

**Attribution:** **unattributed** (the advisory says "some servers are performing this attack in the wild"; no operator, server or address is named).

**Key teaching point:** **A wallet must check the signatures on any unconfirmed transaction a server shows it, and the user must read the full output address on every fee bump.** Upstream's fix verifies the signatures of the wallet's own inputs in mempool transactions before they enter the history; the same step would have rejected the injected transaction. Connecting only to a server you run yourself also avoids the attack, per upstream.

## Summary

Electrum, and the Electrum-LTC fork that the Litecoin Foundation now maintains, trust the server they connect to for unconfirmed transactions. A malicious server can hold back a transaction the user just broadcast and add a conflicting one to the wallet's history. The conflicting transaction pays an address that matches the intended recipient in its last four characters and carries invalid signatures, which a light client did not check for unconfirmed transactions. The wallet shows it as stuck. If the user fee-bumps it with RBF, the wallet signs a valid, higher-fee copy that pays the attacker. Upstream Electrum disclosed and fixed this in 4.8.3 on 2026-10-24 (CVE-2026-117601). The Litecoin Foundation warned Electrum-LTC users on 2026-12-01 that it is exploited in the wild, and Electrum-LTC 4.8.3 was published on 2026-12-05.

## Timeline (UTC)

**Flaw** (no signature check on unconfirmed transactions) → **Take** (swallowed broadcast, injected lookalike transaction, fee bump) → **Money** (undisclosed) → **Response** (upstream fix, PSA, Electrum-LTC release). Dates are from the upstream advisory, the Litecoin Foundation post and the Electrum-LTC release metadata.

| When | What happened | OAK |
|---|---|---|
| Before 2026-10-11 (undisclosed) | Electrum clients before 4.8.3 trust the connected server with mempool transactions and do not verify signatures of unconfirmed transactions, "due to light client design". Servers begin performing the attack; start date undisclosed | **T4.003** |
| 2026-10-11 | "user1" privately reports a different transaction in their history after broadcasting; upstream does not yet see the fee-bump vector | **T4.003** |
| Undisclosed (before 2026-10-18) | A malicious server swallows a just-broadcast transaction (tx1) and adds a conflicting one (tx2) paying an address matching the last four characters of the real recipient, with zero fee and invalid signatures. Which chain, wallet build and server: undisclosed | **T4.003** |
| 2026-10-18 | "user2" privately reports that they lost money after fee-bumping tx2: the wallet signs tx2 at a higher fee and pays the attacker | **T4.003** |
| 2026-10-23 / 2026-10-24 | Electrum 4.8.3 tagged with the fix (commit `90fe30822561e515a9d2d6e5a352cc07780999eb`), binaries released and the advisory published | response |
| 2026-10-27 / 2026-10-28 | CVE-2026-117601 published by NVD and GitHub reviews the advisory | response |
| Undisclosed | Funds paid to the attacker's lookalike address: addresses, transactions and onward movement are not published | undisclosed |
| 2026-12-01 20:09 | Litecoin Foundation PSA: the vulnerability "is being exploited in the wild"; stop using outdated Electrum-LTC, do not bump fees on suspicious unconfirmed transactions, verify the full recipient address; "An update for Electrum is coming." | response |
| 2026-12-05 16:12 | Electrum-LTC 4.8.3 published on the Litecoin Foundation's `litecoin-foundation/electrum-ltc` repository | response |
| 2026-12-07 | The older `pooler/electrum-ltc` repository is archived with a notice that the Foundation has taken over development | response |

Key addresses: none published. The upstream advisory and the Litecoin Foundation post give no attacker address, victim address or transaction, and OAK has none to check. Undisclosed.

## Fund flow

No address or transaction is public, so OAK could not trace the money. The block below is the schematic form for a cohort with no addresses: it records only that an unknown number of Electrum-LTC users paid an attacker-controlled lookalike address, relayed from the Litecoin Foundation. The amount is undisclosed.

```oak-flow
as_of: 2026-12-09T12:00Z
nodes:
  - {id: vic, chain: litecoin, role: victim, label: "Electrum-LTC users who fee-bumped the injected transaction (addresses undisclosed)"}
  - {id: atk, chain: litecoin, role: attacker-receiver, label: "Attacker lookalike addresses (undisclosed)"}
edges:
  - {from: vic, to: atk, asset: LTC, technique: T4.003, verified: source, source: ltcfpsa2026}
```

## Root-cause evidence

- **Technique:** OAK-T4.003 (nearest fit; see Techniques above)
- **Source:** <https://github.com/spesmilo/electrum/security/advisories/GHSA-6jp4-8v48-cc5v>; <https://x.com/LTCFoundation/status/2127857761748988341>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** The upstream advisory (the maintainers of the code Electrum-LTC is forked from) states the mechanism: "when the client broadcasts a new tx1, a malicious server can swallow it", the replacement "has invalid signatures, but this is not checked (due to light client design)", and "If the client then manually RBF fee-bumps tx2, the client will sign it with a higher fee, and hence pay the attacker." The Litecoin Foundation, which maintains Electrum-LTC, restates the mechanism for Electrum-LTC and says it "has caused real losses". The advisory's own evidence for exploitation is two user reports, one with a loss. That the Electrum-LTC losses come from this exact path is the Foundation's statement; no victim account or transaction is public.

## Mitigations

- **Verify signatures of the wallet's own inputs in unconfirmed transactions before they enter the history** (enforced in the wallet client, in `address_synchronizer.py` and `wallet.py` per the upstream commit, so a lying server cannot switch it off): breaks the step where the unsigned tx2 is shown and later fee-bumped. Upstream states this is in Electrum 4.8.3; Electrum-LTC 4.8.3 was published on 2026-12-05. Limit, per upstream: only inputs the wallet owns are checked, so incoming transactions are not validated.
- **Show the full destination address and amount on every fee bump or cancel, and check it against the original** (enforced in the wallet's signing screen, or on a hardware wallet that displays the full address): the injected address matches the real recipient only in its last four characters, per the advisory, so a full-address comparison exposes it. This is upstream's own workaround without upgrading, and the Litecoin Foundation's "Always verify the full recipient address before signing anything, including fee bumps." Limit: it relies on the user comparing the address.
- **Connect only to an Electrum server you run, or a trusted one:** upstream says "Clients that connect to servers they trust (e.g. run their own) are not affected." Limit: this moves the trust to the user's own server and does nothing for clients on public servers.
- **Treat a stuck, unfamiliar, zero-fee unconfirmed transaction as a warning, not as a prompt to bump** (Litecoin Foundation: "Do not bump fees or cancel on suspicious unconfirmed transactions"). Limit: user behaviour only.

These are the sources' recommendations and OAK's reading of the mechanism; no test of the fix on Electrum-LTC is cited.

## Open questions

- Technique fit. The mechanism is a light client trusting a server for unverified unconfirmed data, then signing on the strength of it. T4.003 is a partial fit through the lookalike address and the full-address-verification control; no Technique covers a wallet backend server injecting a forged unconfirmed transaction. Consider a gap entry in `TAXONOMY-GAPS.md`.
- How many Electrum-LTC users were hit, how much was lost, and when the first Electrum-LTC loss happened: undisclosed.
- Which servers performed the swap, and whether the attacker addresses can be linked across cases: undisclosed.
- Whether the Electrum-LTC loss reports predate the upstream advisory: undisclosed. The Litecoin Foundation post is dated 2026-12-01; the upstream reports are from October.

## Public references

- `[ltcfpsa2026]` — Litecoin Foundation (@LTCFoundation), "PSA: Electrum-LTC vulnerability via RBF" (2026-12-01): <https://x.com/LTCFoundation/status/2127857761748988341>
- `[electrumghsa2026]` — Electrum (spesmilo), GitHub Security Advisory GHSA-6jp4-8v48-cc5v, "Malicious server can replace a just-broadcast tx and try to trick user into RBF-ing it" (published 2026-10-24; CVE-2026-117601; fixed in 4.8.3): <https://github.com/spesmilo/electrum/security/advisories/GHSA-6jp4-8v48-cc5v>
- `[electrumfix2026]` — Electrum, commit 90fe30822561e515a9d2d6e5a352cc07780999eb, "verify_sigs: adb: check sigs of is_mine txins of unconf txs": <https://github.com/spesmilo/electrum/commit/90fe30822561e515a9d2d6e5a352cc07780999eb>
- `[vulncheck2026]` — VulnCheck, "Electrum before 4.8.3 missing signature verification of mempool transactions" (2026-10-27): <https://www.vulncheck.com/advisories/electrum-before-4.8.3-missing-signature-verification-of-mempool-transactions>
- `[binancesquare2026]` — Binance Square post relaying the advisory (undated): <https://www.binance.com/en/square/post/381361716824742>
- `[electrumltcrelease2026]` — Litecoin Foundation, Electrum-LTC 4.8.3 release (2026-12-05): <https://github.com/litecoin-foundation/electrum-ltc/releases>
- `[electrumltcarchive2026]` — pooler/electrum-ltc repository, archival notice (2026-12-07): <https://github.com/pooler/electrum-ltc>
