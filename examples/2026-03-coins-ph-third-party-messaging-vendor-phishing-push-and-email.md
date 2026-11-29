# Coins.ph — attackers used a compromised third-party messaging vendor account to send phishing push notifications and emails to users — Coins.ph (Philippines exchange and wallet app) / off-chain notification channel — 2026-03-07

**Loss:** **None reported.** Coins.ph says the incident "did not affect user accounts, funds, or sensitive personal data" ([BitPinas](https://bitpinas.com/business/coins-ph-push-notif-issue/), relaying the 2026-03-16 statement). Coins.ph's own notice says user credentials, sensitive personal data and funds were not compromised ([Coins.ph notice](https://www.coins.ph/en-ph/blog/notice-of-issue-resolution-unauthorized-notifications), read through a summarising fetch). BitPinas reports that Coins.ph later said email addresses, mobile numbers and gender may have been exposed. No victim count, no stolen amount and no phishing-site wallet address is given in the pages opened.

**OAK Techniques observed:** **OAK-T4.011** (Push-Notification Infrastructure Compromise, *primary*). The attacker controlled the channel Coins.ph uses to message its own users and sent phishing lures through it, by push notification and by email. See [`techniques/T4.011-push-notification-infrastructure-compromise.md`](../techniques/T4.011-push-notification-infrastructure-compromise.md). No payload Technique is declared: the lures led to look-alike sites asking users to connect a wallet or move funds, but no source reports a user doing so.

**Attribution:** **unattributed** (no source opened names an actor).

**Key teaching point:** **A vendor that can send messages in your name holds a credential as sensitive as your own.** Coins.ph lists a review of access controls for external service providers as a follow-up ([Coins.ph notice](https://www.coins.ph/en-ph/blog/notice-of-issue-resolution-unauthorized-notifications)). Users cannot tell these messages from real ones by sender; the standing rule is that Coins.ph never asks for passwords or 2FA codes through external links and never asks users to send funds to external addresses.

## Summary

From about 2026-03-07, the Coins.ph Android app showed push notifications that opened phishing sites, and some users also received phishing emails ([Newsbytes.PH](https://newsbytes.ph/2026/03/11/coins-ph-users-report-phishing-alerts-firm-says-issue-resolved/)). Verbatim push texts reported by Newsbytes.PH: "Coins.ph Security – Your account has been restricted. Verify your identity to restore full access." and "Coins.ph Security Alert – Unauthorized access detected. Transfer funds to your secure wallet immediately." BitPinas reports titles "Coins.ph Security Alert" and "Urgent Identity Verification", with a landing page mimicking Coins.ph, a "Verify Now" prompt, and requests to connect a Web3 wallet (MetaMask, Rabby, Coinbase Wallet) or transfer funds to a so-called secure address. Coins.ph attributes the incident to its third-party messaging vendor and says the breach was confined to the messaging layer ([Coins.ph notice](https://www.coins.ph/en-ph/blog/notice-of-issue-resolution-unauthorized-notifications)). A third-party summary page reports that the CEO described it as a "compromised third-party vendor account" ([Bitdigest](https://www.bitdigest.io/posts/phishing-campaign-targets-coins-ph-users-through-compromised-notification-vendor)); this was not confirmed on a primary page. The vendor is not named in any page opened. This is the March 2026 notification incident, unrelated to Coins.ph's 2023 XRP theft.

## Timeline (UTC)

Stages: **Entry** (vendor account) → **Execution** (push and email lures) → **Money** (none documented) → **Response**. Times of day are undisclosed in all pages opened; dates are as the sources give them and are local to the reporters.

| When | What happened | OAK |
|---|---|---|
| Before 2026-03-07 | Attacker gains control of an account at the third-party messaging vendor. How: undisclosed. | **T4.011** |
| ~2026-03-07 | Android app push notifications open phishing sites; some users also get phishing emails. A user posts screenshots of a phishing page asking for identity verification and a Web3 wallet connection ([Newsbytes.PH](https://newsbytes.ph/2026/03/11/coins-ph-users-report-phishing-alerts-firm-says-issue-resolved/)). | **T4.011** |
| 2026-03-07 onward | Lures direct users to connect a wallet or move funds to a so-called secure address. Whether any user did so: no source says. | none — no loss documented |
| 2026-03-08 | Coins.ph notice of unauthorized email and push notifications: campaigns halted, fraudulent site taken down, attacker's known wallet addresses blacklisted, audit started with the vendor ([Coins.ph notice](https://www.coins.ph/en-ph/blog/notice-of-issue-resolution-unauthorized-notifications)). | response |
| 2026-03-10 | Coins.ph says the incident is resolved (Newsbytes.PH). | response |
| 2026-03-13 / 14 | Coins.ph says email addresses, mobile numbers and gender may have been exposed; 14 March correction replaces "Names" with "Email addresses" ([BitPinas](https://bitpinas.com/business/coins-ph-push-notif-issue/)). | response |
| 2026-03-16 | Coins.ph says the phishing site is down and attacker wallet addresses are blacklisted (BitPinas). | response |

Key addresses: **undisclosed.** No source opened prints a phishing domain in full or an attacker wallet address. Newsbytes.PH lists four domain patterns with the unique part redacted (`coins-ph-check-id…one`, `coins-kyc-…vip`, `coins-kyc-…digital`, `verification-secure-….help`), which are not usable as indicators. Fund flow: undisclosed; no theft is documented.

## Root-cause evidence

- **Technique:** OAK-T4.011
- **Source:** <https://www.coins.ph/en-ph/blog/notice-of-issue-resolution-unauthorized-notifications>; <https://bitpinas.com/business/coins-ph-push-notif-issue/>; <https://newsbytes.ph/2026/03/11/coins-ph-users-report-phishing-alerts-firm-says-issue-resolved/>
- **Source type:** operator
- **Confidence:** reported
- **Evidence:** The operator's notice attributes the incident to its third-party messaging vendor and says it was confined to the messaging layer. Two news outlets report the same, with message texts. The vendor name, how the vendor account was taken over, the number of users who received the lures and whether any user lost funds are not disclosed. The Bitdigest CEO quote is relayed by a summary page and not checked against a primary one. The mechanism class (vendor-channel takeover) is settled by the operator; the vendor-side entry step is not.

## Public references

- `[coinsph2026notice]` — Coins.ph, "Notice of Issue Resolution: Unauthorized Notifications" (2026-03-08): <https://www.coins.ph/en-ph/blog/notice-of-issue-resolution-unauthorized-notifications>
- `[bitpinas2026coinsph]` — BitPinas, "Update: Coins.ph Users Report Suspicious In-App Push Notifs Leading to Phishing Sites; Exchange Confirms Extent of Breach": <https://bitpinas.com/business/coins-ph-push-notif-issue/>
- `[newsbytes2026coinsph]` — Newsbytes.PH, "Coins.ph users report phishing alerts; firm says issue resolved" (2026-03-11): <https://newsbytes.ph/2026/03/11/coins-ph-users-report-phishing-alerts-firm-says-issue-resolved/>
- `[bitdigest2026coinsph]` — Bitdigest, "Phishing Campaign Targets Coins.ph Users Through Compromised Notification Vendor": <https://www.bitdigest.io/posts/phishing-campaign-targets-coins-ph-users-through-compromised-notification-vendor>
