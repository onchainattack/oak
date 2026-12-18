# Atomic Wallet — thousands of user wallets drained across chains, entry vector undisclosed — multi-chain — 2023-06-03

**Loss:** \~\$35M initial / \~\$100M+ total across approximately 5,500 compromised end-user wallets.
**Attribution:** **confirmed** — see OAK-Gnn line below for attribution detail.
**OAK Techniques observed:** none — how the attacker obtained users' keys is undisclosed, so no entry Technique is assigned (a taxonomy gap for user-key theft with an unknown route). Atomic Wallet lists possible causes (malware on users' devices, an infrastructure breach, malicious code injection, a man-in-the-middle attack) and confirms none; Wallet-Software Distribution Compromise, Supply-Chain / Vendor-Pipeline Compromise and endpoint infostealers each fit one of those possibilities, and none is established. The laundering steps are mapped in the Timeline.
**OAK-Gnn:** [OAK-G01 Lazarus Group / DPRK-attributed](../actors/OAK-G01-lazarus.md) (primary, **confirmed** at the FBI-press-release-by-name level: Elliptic published wallet-cluster attribution on June 6 2023; the FBI press release of August 22, 2023 (`[fbidprkfunds2023]` — *FBI Identifies Cryptocurrency Funds Stolen by DPRK*) names "Atomic Wallet" by name and attributes the \~\$100M theft to DPRK TraderTraitor-affiliated actors (Lazarus Group / APT38)) + [OAK-G03 Russian-laundering-infrastructure cluster](../actors/OAK-G03-russian-laundering-infrastructure.md) (downstream-laundering surface — Garantex was one of several documented rails per `[ellipticatomic2023]`). Industry forensic providers (Elliptic, Chainalysis) historically classified Atomic Wallet attribution as `inferred-strong` on the wallet-cluster basis alone; the August 2023 FBI press release is the public-record event that takes the case to `confirmed` under OAK convention. Contributors citing this case should anchor on the FBI document by URL rather than on the industry-forensic write-up.

**Key teaching point:** **Keep self-custodial funds behind a hardware wallet that shows and confirms each transaction on the device itself, so host-software compromise of any kind cannot move them.** The control does not depend on the route: whether the keys left through the wallet software, the vendor's infrastructure or the user's own device, a key that never leaves a hardware signer, with the destination shown on its screen, could not have been used this way. The route itself is undisclosed, and this file does not guess it.

## Summary

On June 3, 2023, a coordinated burst of extraction events targeted users of Atomic Wallet, a self-custodial multi-chain wallet. Initial reporting cited approximately \$35M in stolen assets; subsequent forensic accounting raised the total to over \$100M across approximately 5,500 compromised end-user wallets. Per Elliptic's primary forensic write-up (June 6, 2023, three days after the event), wallet-cluster analysis pointed to the OAK-G01 Lazarus Group as the operator; the FBI subsequently confirmed the DPRK / "TraderTraitor" attribution.

How the keys were obtained is undisclosed. Atomic Wallet's statement (updated September 12, 2023) says "The team has researched various potential causes, the most probable of which are virus targeting on local users devices, infrastructure breach, malware code injection, or a man-in-the-middle attack", and that "none of the possible issues are confirmed as potentially causing massive breaches". Elliptic wrote on August 2, 2023: "There has still been no explanation from Atomic Wallet regarding the root cause of the losses."

A class-action lawsuit was filed against Atomic Wallet and its proprietor following the incident. Stolen funds were laundered downstream through *multiple rails* — Elliptic's analysis identified Garantex (a Russian exchange sanctioned by the U.S. Treasury in April 2022 for laundering proceeds of ransomware and darknet markets) as one observable downstream surface, alongside mixer flows (Sinbad and adjacent services) and chain-hopping. The Garantex route is one of several laundering rails for the Atomic Wallet incident, not its sole downstream path.

## Timeline (UTC)

| When | Event | OAK ref |
|---|---|---|
| Pre-event | Attacker obtains signing keys of Atomic Wallet users; the route is undisclosed (Atomic Wallet names four possible causes and confirms none) | undisclosed (no Technique assigned) |
| 2023-06-03 | Coordinated burst of extractions across \~5,500 end-user Atomic Wallet addresses, signed with the users' own keys | undisclosed (no Technique assigned) |
| 2023-06-03 onward | Initial forensic disclosure cites \~\$35M; subsequent accounting raises total to \~\$100M+ | (assessment) |
| 2023-06-06 | Elliptic publishes wallet-cluster attribution to Lazarus Group | **G01 attribution (initial; industry-forensic, inferred-strong)** |
| 2023-08-22 | FBI press release *FBI Identifies Cryptocurrency Funds Stolen by DPRK* names "Atomic Wallet" and attributes the \~\$100M theft to DPRK TraderTraitor-affiliated actors (Lazarus Group / APT38) | **G01 confirmed attribution (FBI by name)** |
| Post-event | Funds laundered through multiple rails — Garantex (sanctioned Russian exchange) is one documented surface, alongside mixers (Sinbad-class) and chain-hopping per `[ellipticatomic2023]` | **OAK-T7.001** (Mixer-Routed Hop) / **OAK-T7.002** (CEX Deposit-Address Layering) |
| Post-event | Class-action lawsuit filed against Atomic Wallet / Konstantin Gladych | (legal status) |

## What defenders observed

- **Pre-event:** no public source says where the keys were taken from. Atomic Wallet's own list of possible causes ranges from users' devices to its infrastructure; with no post-mortem, a defender cannot tell which control failed, only that the keys were usable outside the user's control.
- **At-event (on-chain):** a coordinated burst across thousands of distinct end-user addresses points to a shared cause, not individual phishing, but it does not say which shared cause. Wallet-cluster forensic providers (Elliptic in this case) reached attribution within three days because the destination-address cluster was small enough to attribute via standard wallet-cluster methodology.
- **Post-event (laundering):** the Atomic Wallet stolen funds moved through *several* laundering rails per `[ellipticatomic2023]` — Garantex (sanctioned Russian exchange / OAK-G03) is one observable downstream surface and reinforces OAK-G01 attribution where it appears, but mixer flows (Sinbad and adjacent services) and chain-hopping are documented in parallel. Defenders should not over-anchor on the Garantex rail alone; the multi-rail signature is itself part of the OAK-G01 fingerprint for this incident. Post-Bybit, the dominant Lazarus laundering rail shifted to THORChain (T7.003); pre-Bybit the multi-rail (mixer + sanctioned-CEX + chain-hop) pattern was more common.

## What this example tells contributors writing future Technique pages

- **An undisclosed route stays undisclosed.** Earlier versions of this file filed Atomic Wallet as the canonical wallet-software supply-chain case; no source supports that. A thousand-wallet burst is evidence of a shared cause, not of a particular one. Write `none — …` and list the candidates rather than picking the most plausible.
- **Hardware-wallet signing is the control that does not depend on the route.** A hardware wallet that requires per-transaction display confirmation cannot be drained by host-software compromise alone (provided the display shows the actual destination).
- **Litigation lag.** A class action was filed; the vendor's technical disclosure stayed limited. Expect the same in other wallet-vendor cases.

## Root-cause evidence

- **Technique:** none
- **Source:** <https://blog.atomicwallet.io/articles/june-3rd-event-statement>; <https://www.elliptic.co/blog/analysis/north-korea-linked-atomic-wallet-heist-tops-100-million>; <https://www.fbi.gov/news/press-releases/fbi-identifies-cryptocurrency-funds-stolen-by-dprk> (read via the Internet Archive copy of 2026-12-14)
- **Source type:** operator
- **Confidence:** reported
- **Evidence:** No read source establishes how the keys were obtained. Atomic Wallet's statement (updated September 12, 2023) says "The team has researched various potential causes, the most probable of which are virus targeting on local users devices, infrastructure breach, malware code injection, or a man-in-the-middle attack" and "none of the possible issues are confirmed as potentially causing massive breaches". Elliptic (page dated Aug 2, 2023) says "There has still been no explanation from Atomic Wallet regarding the root cause of the losses." The FBI release names the theft ("the $100 million theft of virtual currency from Atomic Wallet on June 2, 2023") but gives no mechanism. No Technique is recorded: unauthorised transactions from users' wallets mean their signing keys were in attacker hands, but the route (wallet-software distribution or vendor-pipeline compromise, or user-device malware) is undisclosed. The Elliptic attribution and the FBI release support the actor, not the mechanism.

## Public references

- `[ellipticatomic2023]` — Elliptic primary forensic write-up. Wallet-cluster attribution to OAK-G01 Lazarus Group; classified as `inferred-strong` at the industry-forensic layer.
- `[fbidprkfunds2023]` — FBI press release *FBI Identifies Cryptocurrency Funds Stolen by DPRK* (August 22, 2023). Names "Atomic Wallet" by name in the \~\$100M-theft attribution to DPRK TraderTraitor-affiliated actors (Lazarus Group / APT38). The public-record document that takes Atomic Wallet attribution from `inferred-strong` to `confirmed`. URL: <https://www.fbi.gov/news/press-releases/fbi-identifies-cryptocurrency-funds-stolen-by-dprk>
- [Class Action filed over 2023 Atomic Wallet Data Breach](https://www.classaction.org/news/class-action-filed-over-2023-atomic-wallet-data-breach-in-which-100m-in-crypto-assets-was-stolen) — litigation record.

## Discussion

Atomic Wallet is a large, well-attributed theft (FBI by name) whose mechanism is still not public. It is filed as a taxonomy gap, not under a wallet-software Technique, until a source establishes the route.

The Atomic Wallet case also illustrates the pre-Bybit *multi-rail* laundering pattern: Garantex appears as one off-ramp surface, alongside mixer flows (Sinbad-class) and chain-hopping per `[ellipticatomic2023]`. Post-Bybit, the dominant OAK-G01 laundering rail consolidated toward THORChain (T7.003); contributors writing post-2024 OAK-G01-attributed examples should expect the cross-chain bridge laundering pattern as the dominant downstream rather than the multi-rail-with-sanctioned-CEX-off-ramp pattern characteristic of Atomic Wallet and similar 2022–2023 incidents.
