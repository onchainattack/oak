# Krystal — attacker compromised an internal service, edited automation orders and routed them through a malicious contract, draining a limited set of automation positions — Krystal automation / Ethereum — 2026-11-21

**Loss:** **~\$310K** from "a limited set of Krystal automation positions on Ethereum", per [Krystal's own statement on X](https://x.com/KrystalDeFi/status/2127264609681981453) (2026-11-30). Asset breakdown and recovery: undisclosed. Krystal says it "will cover the loss in full" and that affected users were contacted directly. Funds in Vaults and all other Krystal features were not affected, per the same statement.

**OAK Techniques observed:** **OAK-T15.004** (Operator-Side Credential Compromise — *primary*, OAK's closest fit, not named by Krystal). Krystal says an internal service was compromised, which let the attacker alter automation orders. How the service was reached (a credential, a cloud account, a host) is undisclosed, so this is the nearest class for an operator-infrastructure compromise with on-chain effect, not a stated mechanism. See [`techniques/T15.004-operator-credential-compromise.md`](../techniques/T15.004-operator-credential-compromise.md). No contract-bug Technique is declared: coverage describes an infrastructure compromise, not a smart-contract flaw.

**Attribution:** **unattributed** (no source opened names an actor or an address). Krystal thanks seal_911 and Chainalysis for fund tracing and address flagging; neither published findings in the pages opened.

**Key teaching point:** **Execution of a user's automation order must be bound to what the user authorised, outside the service that stores and edits orders.** Here the order data was editable from a compromised internal service and a malicious contract was accepted as the route. A check at the executing contract against a user-signed order (or an allow-list of routers) would not rely on the service staying honest. This is OAK's reasoning from the stated mechanism; Krystal has not published its fix.

## Summary

On 2026-11-21 an attacker drained about \$310K from some Krystal automation positions on Ethereum. Krystal's statement of 2026-11-30 says an internal service was compromised, which let the attacker modify certain automation orders and route them through a malicious contract, and that the vulnerability has been fixed ([Krystal](https://x.com/KrystalDeFi/status/2127264609681981453)). Coverage by [PANews](https://panews.io/articles/01a22b6d-3e5b-7492-90ef-67f83fc8cb84), [TokenPost](https://www.tokenpost.com/news/technology/64847), [CoinGabbar](https://www.coingabbar.com/en/krystal-hack-report) and [Crypto Briefing](https://cryptobriefing.com/krystal-310000-drained-defi-attack/) repeats the statement. Crypto Briefing adds that Krystal paused its automated contracts and services on 2026-11-23 after spotting suspicious transactions from within its own system; that detail is not in Krystal's post. No attacker address, contract address or transaction hash is public in any page opened.

## Timeline (UTC)

Stages: **Entry** → **Preparation** → **Execution** → **Money** → **Response**. Only the date of the drain and the disclosure date are public; no times of day.

| When | What happened | OAK |
|---|---|---|
| Before 2026-11-21 (undisclosed) | Attacker gains access to an internal Krystal service. How: undisclosed. | **T15.004** |
| Before 2026-11-21 (undisclosed) | Attacker deploys the malicious contract that orders will be routed through; its address is undisclosed. | — |
| 2026-11-21 | Attacker modifies certain automation orders and routes them through the malicious contract, draining about \$310K from a limited set of automation positions on Ethereum. Transactions: undisclosed. | **T15.004** |
| 2026-11-21 onward | Where the funds went: undisclosed. Krystal thanks seal_911 and Chainalysis for tracing and flagging. | — |
| 2026-11-23 | Krystal pauses automated contracts and services after spotting suspicious transactions (Crypto Briefing only). | response |
| By 2026-11-30 | Vulnerability fixed; affected users contacted directly; loss to be covered in full. | response |
| 2026-11-30 | Krystal publishes its incident update on X. | response |

Key addresses: none are public. No page opened prints an attacker address, the malicious contract or a transaction hash.

## Fund flow

No address or transaction is public, so nothing was traced by OAK. The block records the single sourced edge with no on-chain endpoints.

```oak-flow
as_of: 2026-11-30T12:00Z
nodes:
  - {id: pos, chain: ethereum, role: victim, label: "Krystal automation positions (affected set)"}
  - {id: atk, chain: ethereum, role: unknown, label: "Attacker / malicious contract (undisclosed)"}
edges:
  - {from: pos, to: atk, asset: "USD value", amount: 310000, time: 2026-11-21T00:00:00Z, technique: T15.004, verified: source, source: krystal2026}
```

## Root-cause evidence

- **Technique:** OAK-T15.004
- **Source:** <https://x.com/KrystalDeFi/status/2127264609681981453>; <https://cryptobriefing.com/krystal-310000-drained-defi-attack/>; <https://www.coingabbar.com/en/krystal-hack-report>
- **Source type:** operator
- **Confidence:** reported
- **Evidence:** The operator states the mechanism at a high level: an internal service was compromised, orders were modified, and routed through a malicious contract. It is a single operator statement nine days after the event with no transaction or address to check, so it is `reported`. Not known: how the service was compromised, which credential or system it was, how many positions and users were hit, the assets taken and where they went. Technique fit is OAK's judgement from the statement that an internal service was compromised; if the service turns out to be a signing or key-holding host, T11.014 or T15.003 may fit better.

## Public references

- `[krystal2026]` — Krystal (@KrystalDeFi), "Incident Update" (2026-11-30): <https://x.com/KrystalDeFi/status/2127264609681981453>
- `[cryptobriefing2026krystal]` — Crypto Briefing, "Krystal reports \$310,000 drained in targeted attack on DeFi platform": <https://cryptobriefing.com/krystal-310000-drained-defi-attack/>
- `[panews2026krystal]` — PANews, "Krystal Issues Security Incident Update: ~\$310K Lost, Full Compensation to Be Provided" (2026-11-30): <https://panews.io/articles/01a22b6d-3e5b-7492-90ef-67f83fc8cb84>
- `[tokenpost2026krystal]` — TokenPost, "Krystal Will Cover Affected Users' Losses After \$310,000 Attack" (2026-11-30): <https://www.tokenpost.com/news/technology/64847>
- `[coingabbar2026krystal]` — CoinGabbar, "Krystal Hack Report: \$310K Drained, Krystal to Cover the Loss": <https://www.coingabbar.com/en/krystal-hack-report>
- `[rektradar2026]` — Rekt Radar, "Web3 daily exploits 30 Nov 2026" (Krystal update section): <https://www.rektradar.xyz/web3-daily-exploits-30-nov-2026-eos-eyeonthesky-69k-burn-flaw/>
