# SecuX — a scam notification and a modified in-app banner pointed wallet-app users to recovery-phrase phishing sites — SecuX app / chain-agnostic — 2026-10-16

**Loss:** **None reported.** No page opened gives a loss, a victim count or an address. [Coinpaper](https://coinpaper.com/37473/ripples-david-schwartz-flags-secux-wallet-phishing-alert-as-emergency-maintenance-raises-questions) says there is "no verified evidence that the incident resulted in cryptocurrency theft" (relayed through a summarising fetch); [SecuX's own notice](https://secuxtech.com/blogs/blog/security-alert-beware-of-fake-secux-websites) reports no losses. Treat the loss as undisclosed, not as zero.

**OAK Techniques observed:** **OAK-T4.011** (Push-Notification Infrastructure Compromise — *primary*). A scam message reached users through the vendor's own app: a push notification on an Android phone and, per SecuX, a modified in-app banner. See [`techniques/T4.011-push-notification-infrastructure-compromise.md`](../techniques/T4.011-push-notification-infrastructure-compromise.md). The lure asked for a 12- or 24-word recovery phrase, but no source shows any phrase was collected, so the payload Technique is not declared.

**Attribution:** **unattributed** (no source opened names an actor).

**Key teaching point:** **The vendor's app was the delivery channel, so checking who is writing to you does not help.** Only the rule that a wallet vendor never asks for a recovery phrase protects the user at the moment of the alert. On the vendor side, whatever can write to the notification and banner channel needs the same approval and key-scoping controls as a release. How the channel was reached is undisclosed.

## Summary

On 2026-10-16 SecuX announced "major system upgrade and emergency maintenance" for its app. That afternoon the Ripple CTO Emeritus said on X that the SecuX Android app had sent him a scam notification; coverage says it claimed a critical vulnerability and told him to verify his wallet, and linked to a page asking for a 12- or 24-word recovery phrase ([Schwartz post](https://x.com/JoelKatz/status/2111124891064049885); [CoinTurk](https://en.coin-turk.com/ripple-cto-emeritus-warns-of-scam-targeting-secux-wallet-users/)). On 2026-10-19 SecuX published a security alert saying the banner inside its app had been modified by hackers to show links to fake sites impersonating SecuX ([SecuX notice](https://secuxtech.com/blogs/blog/security-alert-beware-of-fake-secux-websites)). SecuX did not say how its channel was reached. The Ngrave LIQUID incident followed a day later ([`examples/2026-10-ngrave-liquid-push-notification-channel-seed-phrase-phishing.md`](2026-10-ngrave-liquid-push-notification-channel-seed-phrase-phishing.md)); no page opened links the two or names a shared provider.

## Timeline (UTC)

| When | What happened | OAK |
|---|---|---|
| Before 2026-10-16 | How the notification and banner channel was reached: undisclosed. | **T4.011** |
| 2026-10-16 | SecuX announces emergency maintenance and a system upgrade; later says operations returned to normal (3:34 PM, time zone not stated in the source) ([PANews](https://panews.io/articles/01a14a26-36cb-70a1-89e9-0011defb024c)). Whether the maintenance relates to the incident: not established. | response |
| 2026-10-16 (before 15:59) | Scam notification reaches the Android SecuX app of one user, who later found it in Android's notification history. | **T4.011** |
| 2026-10-16 15:59 | The user posts on X that the app "sent me a notification that's a scam" ([post](https://x.com/JoelKatz/status/2111124891064049885)). He reported no unusual activity ([CoinTurk](https://en.coin-turk.com/ripple-cto-emeritus-warns-of-scam-targeting-secux-wallet-users/)). | response |
| 2026-10-17 | Users still report they cannot open their wallets; SecuX gives no cause ([PANews](https://panews.io/articles/01a14a26-36cb-70a1-89e9-0011defb024c)). | response |
| 2026-10-19 | SecuX security alert: the in-app banner had been modified to link to fake sites; investigation ongoing; users who entered a phrase should move assets to a new wallet ([SecuX notice](https://secuxtech.com/blogs/blog/security-alert-beware-of-fake-secux-websites)). | response |
| Funds | No theft, address or transaction reported; fund flow undisclosed. | — |

Key addresses: none published. The fake domains are also not named in any page opened.

## Root-cause evidence

- **Technique:** OAK-T4.011
- **Source:** <https://secuxtech.com/blogs/blog/security-alert-beware-of-fake-secux-websites>; <https://x.com/JoelKatz/status/2111124891064049885>; <https://en.coin-turk.com/ripple-cto-emeritus-warns-of-scam-targeting-secux-wallet-users/>
- **Source type:** operator
- **Confidence:** reported
- **Evidence:** SecuX states the in-app banner was modified to point to impersonation sites, and an independent user shows a scam notification arrived through the app. Both show the vendor's own channel carried the lure. Not established: how the channel was reached, whether a third-party provider was involved (CoinTurk says the origin is unconfirmed), the relation to the 2026-10-16 maintenance, the exact notification text (relayed by CoinTurk only), and whether any funds were lost. SecuX's notice was read through a summarising fetch, so its wording is paraphrased here.

## Public references

- `[secux2026alert]` — SecuX, "SECURITY ALERT: Beware of Fake SecuX Websites" (2026-10-19): <https://secuxtech.com/blogs/blog/security-alert-beware-of-fake-secux-websites>
- `[schwartz2026secux]` — Schwartz, post on X (2026-10-16): <https://x.com/JoelKatz/status/2111124891064049885>
- `[panews2026secux]` — PANews, "SecuX Wallet App Still Experiencing Issues After Emergency Maintenance": <https://panews.io/articles/01a14a26-36cb-70a1-89e9-0011defb024c>
- `[cointurk2026secux]` — CoinTurk, "Ripple CTO Emeritus warns of scam targeting SecuX wallet users" (2026-10-17): <https://en.coin-turk.com/ripple-cto-emeritus-warns-of-scam-targeting-secux-wallet-users/>
- `[coinpaper2026secux]` — Coinpaper, "Ripple's David Schwartz flags SecuX wallet phishing alert" (2026-10-18): <https://coinpaper.com/37473/ripples-david-schwartz-flags-secux-wallet-phishing-alert-as-emergency-maintenance-raises-questions>
