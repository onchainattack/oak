# CrossCurve (formerly EYWA) — a public expressExecute on the Axelar receiver accepted spoofed cross-chain messages and unlocked tokens on PortalV2 — CrossCurve / multi-chain EVM — 2026-02-01

**Loss:** **~\$3M** across several chains, per [Defimon Alerts as relayed by Cointelegraph](https://cointelegraph.com/news/crypto-protocol-crosscurve-exploited-for-3m) and [The Block](https://www.theblock.co/post/387939/). [Decrypt](https://decrypt.co/356599) relays BlockSec at about \$2.76M, and a QuillAudits headline reads \$1.4M (see Root-cause evidence). CrossCurve published no total. No recovery is reported in the pages read; the operator offered a bounty for return (see Timeline).

**OAK Techniques observed:** **OAK-T10.002** (Message-Verification Bypass — *primary*, per Defimon Alerts, BlockSec and Halborn as relayed. The receiver contract `ReceiverAxelar` exposed `expressExecute`, which anyone could call with a spoofed cross-chain message, skipping gateway validation and triggering an unlock on `PortalV2`. No validator key was stolen. See [`techniques/T10.002-message-verification-bypass.md`](../techniques/T10.002-message-verification-bypass.md)). The sources also describe generic weak access control on that function; OAK files the mechanism under the bridge-specific Technique because the failing predicate is the verification of the cross-chain message.

**Attribution:** **unattributed** (the operator lists ten Ethereum addresses that received exploit tokens, and says it has no indication of malicious intent; it names no actor).

**Key teaching point:** **Every entry point of a bridge receiver, including the "express" path inherited from an SDK, must enforce the same source-gateway validation as the main path, and the contract that releases funds should reject any caller that is not the validated receiver.** Per BlockSec (via Decrypt), if any alternate execution path bypasses the check, the whole trust model fails. Here the multi-bridge design (Axelar, LayerZero, EYWA Oracle Network) did not help, because the receiver on one path was open.

## Summary

CrossCurve, formerly EYWA Protocol, is a cross-chain DEX and bridge built with Curve Finance that routes messages through Axelar, LayerZero and the EYWA Oracle Network ([The Block](https://www.theblock.co/post/387939/)). Defimon Alerts reported that anyone could call `expressExecute` on the `ReceiverAxelar` contract with a spoofed cross-chain message, bypassing gateway validation and triggering an unlock on `PortalV2` ([The Block](https://www.theblock.co/post/387939/); [Cointelegraph](https://cointelegraph.com/news/crypto-protocol-crosscurve-exploited-for-3m)). Tokens were drained on several networks. CrossCurve told users to pause all interactions and, in a notice from its CEO, listed ten addresses holding exploit tokens and offered a bounty ([CEO notice](https://x.com/ceo_eywa/status/2018091245747278108)).

## Timeline (UTC)

Stages: **Flaw** (receiver path without gateway validation), **Take** (spoofed messages, unlocks), **Money** (swaps and bridging, route undisclosed), **Response** (pause, notice, bounty). Exact exploit transaction times and hashes are not on any page read.

| When | What happened | OAK |
|---|---|---|
| Before 2026-01-31 (deployment date undisclosed) | `ReceiverAxelar` exposes `expressExecute`, callable by anyone and not gated on the Axelar gateway, per Defimon Alerts ([crypto.news](https://crypto.news/crosscurve-exploited-for-3-million-in-multi-network-bridge-attack/)). One secondary write-up says the function was inherited from the SDK and never overridden; that claim is not corroborated by a page OAK read in full. | **T10.002** |
| About 2026-01-31 | Arkham data cited by Defimon shows the `PortalV2` balance falling to near zero ([crypto.news](https://crypto.news/crosscurve-exploited-for-3-million-in-multi-network-bridge-attack/); [The Block](https://www.theblock.co/post/387939/)). | **T10.002** |
| 2026-02-01 | Spoofed messages unlock tokens on `PortalV2` on several chains. BlockSec (via [Cointelegraph](https://cointelegraph.com/news/crypto-protocol-crosscurve-exploited-for-3m)) gives about \$1.3M on Ethereum, about \$1.28M on Arbitrum and further losses on Optimism, Base, Mantle, Kava, Frax, Celo and Blast. | **T10.002** |
| 2026-02-01 (time undisclosed) | The attacker swapped and bridged the proceeds into more liquid assets and laundered them, per [Halborn](https://halborn.com/blog/post/explained-the-crosscurve-hack-february-2026). Hops and addresses undisclosed in any page read. | — |
| 2026-02-01 (late) | CrossCurve posts that the bridge is under attack through a vulnerability in one of its smart contracts and asks users to pause interactions ([The Block](https://www.theblock.co/post/387939/)). Curve Finance tells users with votes on EYWA-related pools to review them ([Decrypt](https://decrypt.co/356599); [The Block](https://www.theblock.co/post/387939/)). | response |
| 2026-02-01 22:37 | The CEO posts an official notice listing ten addresses, a return address and a 72-hour window "from block 24364392" (Ethereum block timestamp 20:26:47 UTC, checked by OAK on Blockscout). The notice offers up to 10% as a bounty under its SafeHarbor WhiteHat policy, and says that otherwise it will treat the matter as judicial ([CEO notice](https://x.com/ceo_eywa/status/2018091245747278108)). | response |
| After 2026-02-01 | CrossCurve shut the platform down while it investigated and remediated ([Halborn](https://halborn.com/blog/post/explained-the-crosscurve-hack-february-2026)). Whether any funds were returned is undisclosed in the pages read. | response |

Key addresses (all from the [CEO notice](https://x.com/ceo_eywa/status/2018091245747278108), which says these addresses "received tokens originating from a smart contract exploit"; chain not stated in the notice, Ethereum per [Cointelegraph](https://cointelegraph.com/news/crypto-protocol-crosscurve-exploited-for-3m)):

- Listed address 1 — [`0xAc8f44ceCa92b2a4b30360E5bd3043850a0FFcbE`](https://etherscan.io/address/0xAc8f44ceCa92b2a4b30360E5bd3043850a0FFcbE). Cointelegraph calls this the CrossCurve smart contract; the notice lists it as a recipient. The two descriptions conflict and OAK did not resolve them.
- Listed address 2 — [`0x8c259f1e53e79408095d0ba805554d4cdda15285`](https://etherscan.io/address/0x8c259f1e53e79408095d0ba805554d4cdda15285)
- Listed address 3 — [`0x851c01d014b1ad2b1266ca48a4b5578b67194834`](https://etherscan.io/address/0x851c01d014b1ad2b1266ca48a4b5578b67194834)
- Listed address 4 — [`0x632400f42e96a5deb547a179ca46b02c22cd25cd`](https://etherscan.io/address/0x632400f42e96a5deb547a179ca46b02c22cd25cd)
- Listed address 5 — [`0xd46c81245a0582891c2249daf2d68925977cf2a7`](https://etherscan.io/address/0xd46c81245a0582891c2249daf2d68925977cf2a7)
- Listed address 6 — [`0x80bf7db69556d9521c03461978b8fc731dbbd4e4`](https://etherscan.io/address/0x80bf7db69556d9521c03461978b8fc731dbbd4e4)
- Listed address 7 — [`0x03d6df0d9af0d2cd871a8b8751e8115e4c3ec02c`](https://etherscan.io/address/0x03d6df0d9af0d2cd871a8b8751e8115e4c3ec02c)
- Listed address 8 — [`0x1fce0648475eb4074661ffebf4879dc2756297c2`](https://etherscan.io/address/0x1fce0648475eb4074661ffebf4879dc2756297c2)
- Listed address 9 — [`0x70ad9ef55aac635cfd0770b5cbe93e246501e41d`](https://etherscan.io/address/0x70ad9ef55aac635cfd0770b5cbe93e246501e41d)
- Listed address 10 — [`0x30524cffb3abb9109efc1280b7caa8b6fbb5cb7f`](https://etherscan.io/address/0x30524cffb3abb9109efc1280b7caa8b6fbb5cb7f)
- Return address named by the operator — [`0x624E0Bd3114e333375f10883B0D7621547939cD5`](https://etherscan.io/address/0x624E0Bd3114e333375f10883B0D7621547939cD5)

The `ReceiverAxelar`, `PortalV2` and exploit-transaction addresses are not given in full on any page OAK read. The full flow is undisclosed, so there is no `oak-flow` block.

## Root-cause evidence

- **Technique:** OAK-T10.002
- **Source:** <https://www.theblock.co/post/387939/>; <https://cointelegraph.com/news/crypto-protocol-crosscurve-exploited-for-3m>; <https://crypto.news/crosscurve-exploited-for-3-million-in-multi-network-bridge-attack/>; <https://halborn.com/blog/post/explained-the-crosscurve-hack-february-2026>
- **Source type:** security-firm
- **Confidence:** corroborated
- **Evidence:** Defimon Alerts (Decurity), BlockSec and Halborn independently describe a receiver-side validation gap: `expressExecute` on `ReceiverAxelar` accepted spoofed messages and `PortalV2` unlocked tokens. The operator's own wording is only that a vulnerability in one of its smart contracts was exploited, and [crypto.news](https://crypto.news/crosscurve-exploited-for-3-million-in-multi-network-bridge-attack/) reports no official post-mortem, so the mechanism is not operator-confirmed. OAK did not find the exploit transactions. Loss figures differ: about \$3M (Defimon, The Block), about \$2.76M (BlockSec via Decrypt), and a \$1.4M headline from [QuillAudits](https://www.quillaudits.com/blog/hack-analysis/cross-curve-exploit) whose body OAK could not read.

## Public references

- The Block, "CrossCurve bridge exploited for approximately \$3 million across multiple chains via spoofed messages" (2026-02-01): <https://www.theblock.co/post/387939/>
- Cointelegraph, "Crypto protocol CrossCurve exploited for \$3M" (2026-02-02): <https://cointelegraph.com/news/crypto-protocol-crosscurve-exploited-for-3m>
- Decrypt, "CrossCurve Threatens Legal Action After \$3M Cross-Chain Bridge Exploit": <https://decrypt.co/356599>
- crypto.news, "CrossCurve exploited for \$3 million in multi-network bridge attack" (2026-02-02): <https://crypto.news/crosscurve-exploited-for-3-million-in-multi-network-bridge-attack/>
- Halborn, "Explained: The CrossCurve Hack (February 2026)" (2026-02-09): <https://halborn.com/blog/post/explained-the-crosscurve-hack-february-2026>
- CrossCurve CEO, official notice on X (2026-02-01 22:37 UTC): <https://x.com/ceo_eywa/status/2018091245747278108>
- Unreadable or empty: <https://www.quillaudits.com/blog/hack-analysis/cross-curve-exploit> (headline only); <https://www.cantina.security/blog/crosscurve-bridge-hack-axelar-expressexecute> (404).
