# DorkFi — operations key of the approved price-feed wallet, taken after an outdated internet-reachable admin tool was breached, posted false ALGO prices and let an attacker borrow other users' deposits — DorkFi / Algorand — 2026-12-07

**Loss:** **~\$9,250** of depositors' assets borrowed from two of six Algorand lending pools ("about \$9,250 of other users' deposits from two of our Algorand lending pools", per the operator, [post 1](https://x.com/dork_fi/status/2130394967667589182)). The operator says it "will repay the bad debt to affected depositors" once it is sure everything is secure, and gives no date ([post 5](https://x.com/dork_fi/status/2130394973522853933)). Nothing is reported returned or frozen. Post 5 writes the shortfall with a decimal point instead of a comma; OAK reads it as the same \$9,250 figure.

**OAK Techniques observed:** **OAK-T11.014** (Operator Privileged-Key Compromise — *primary*, operator-stated). The key of the "approved price-feed wallet" was used exactly as the oracle allows: the oracle accepted a signed price update from that wallet, and the pools trusted the price. The operator says "This was a compromise of our operations keys. It was not a flaw in the lending pool contracts." See [`techniques/T11.014-operator-privileged-key-compromise.md`](../techniques/T11.014-operator-privileged-key-compromise.md). **OAK-T9.001** (Oracle Price Manipulation — secondary; the price was posted by a key holder, not moved through a market, so only the effect matches). See [`techniques/T9.001-oracle-price-manipulation.md`](../techniques/T9.001-oracle-price-manipulation.md). The entry vector (an outdated, internet-reachable, login-free admin tool for the Algorand node, run with full administrator rights) matches no Technique page exactly: OAK-T11.013 covers a superseded component left running, and this was an unpatched old version of a tool in use. OAK did not stretch either to fit; see Open questions. No source states a laundering Technique.

**Attribution:** **unattributed** (the operator names the borrowing address [`NKO7CQYHVIADQTCAADYRCR7LVHA65TMI4HSFG4HUV3Z7HMRPZWAOUDZVJ4`](https://explorer.perawallet.app/address/NKO7CQYHVIADQTCAADYRCR7LVHA65TMI4HSFG4HUV3Z7HMRPZWAOUDZVJ4/) and says it reported the incident to law enforcement and to the parties whose platforms were used; it names no actor).

**Key teaching point:** **A price-feed key must not be able to post an arbitrary price: the oracle contract should reject any update that moves more than a set percentage from the last value or from an independent reference, and pause the pools when it does.** Here the false ALGO price was accepted and borrowed against about 70 minutes after the first false price, with no stated check on the size of the move. The operator's own list of fixes includes "redundant checks against price manipulation".

## Summary

On 2026-12-07 an attacker obtained and used an operations key of DorkFi, a lending platform on Algorand. Using the key of the approved price-feed wallet, they posted false ALGO prices to the DorkFi oracle and then borrowed against collateral that those prices made look far more valuable than it was. The assets borrowed came from other users' deposits in Pools A and B. The operator paused all six Algorand lending pools and the Voi pools, restored the correct price, and moved its owner, price-feed and other wallets to a new controlling key. It says an outside party had breached FUNC, an administrative tool for its Algorand node, on one of its servers the same day, but has "not confirmed whether the keys were taken from this server". The operator published a nine-post thread on 2026-12-08 at 20:11 UTC; OAK found no other write-up (no Rekt, SlowMist, BlockSec or news article) as of 2026-12-09.

## Timeline (UTC)

Stages: **Flaw** (exposed admin tool) → **Take** (key and false prices) → **Money** (borrow, sale, onward moves) → **Response** (pause, price reset, key rotation, statement). Times in the operator's thread are Pacific Time ("AM PT"); OAK converts them at UTC-8 (December, standard time) and marks them "about". On-chain times are block times read by OAK from the Algorand indexer on 2026-12-09.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-07 (undisclosed) | An old version of FUNC, an administrative tool for the Algorand node, ran on one of the operator's servers, "reachable from the internet with no login" and running "with full administrator rights" ([post 4](https://x.com/dork_fi/status/2130394972121866505)). The operator: "This is not FUNC's fault, we own the mistake." | — |
| 2026-12-07 (time undisclosed) | "an outside party breached FUNC" ([post 4](https://x.com/dork_fi/status/2130394972121866505)). The operator has "not confirmed whether the keys were taken from this server"; how the key left the operator's control is undisclosed. | **T11.014** |
| 2026-12-07 about 16:54 (8:54 AM PT) | The attacker starts using "the key of our approved price-feed wallet" ([post 2](https://x.com/dork_fi/status/2130394969106174043)). On-chain, at 16:54:56 the borrowing address [`NKO7CQYHVIADQTCAADYRCR7LVHA65TMI4HSFG4HUV3Z7HMRPZWAOUDZVJ4`](https://explorer.perawallet.app/address/NKO7CQYHVIADQTCAADYRCR7LVHA65TMI4HSFG4HUV3Z7HMRPZWAOUDZVJ4/) is funded by four addresses with 52.533479, 83.338593, 96.786014 and 122.638168 ALGO (see Fund flow). | **T11.014** |
| 2026-12-07 about 17:00 (9:00 AM PT) | "From about 9:00 AM they posted false ALGO prices" ([post 2](https://x.com/dork_fi/status/2130394969106174043)). The price-feed wallet address and the price-update transactions are not published; OAK has not identified them. | **T9.001** |
| 2026-12-07 about 18:10 (10:10 AM PT) | The attacker "borrowed against collateral that those prices made look far more valuable than they were", taking about \$9,250 from Pools A and B ([post 2](https://x.com/dork_fi/status/2130394969106174043)). On-chain, a burst of small ALGO payments and application calls from the attacker address starts at 18:10:16 and ends at 18:11:57, consistent with this; OAK did not decode the calls. | **T9.001** |
| 2026-12-07 18:12:51 to 18:14:20 | The attacker sends 13 borrowed assets in quick succession (goBTC, goETH, UNIT, USDC, FOLKS, COOP, TINY, ALPHA, AKTA, HAY, xALGO, HOG and ASA 400593267) to two unlabelled addresses, e.g. [`6VHBLQLOEBB5JDPVKYMKL4DNNGQXKCCMUOIKVQELK2PP2WUYECHA`](https://explorer.perawallet.app/tx/6VHBLQLOEBB5JDPVKYMKL4DNNGQXKCCMUOIKVQELK2PP2WUYECHA/). The operator says the shortfall "was value extracted from the sale of tokens" ([post 5](https://x.com/dork_fi/status/2130394973522853933)). | — |
| 2026-12-07 18:14 to 18:35 | Native ALGO leaves the attacker address: 25,000 ALGO at 18:22:27 and 25,000 ALGO at 18:24:51 to two fresh addresses, 26,206 ALGO at 18:27:27, 7,339.9 ALGO at 18:35:23, and smaller sums. Folks Finance receipt tokens and other assets are sent on at 18:26:11 to 18:26:33 and 18:33:43 to 18:34:20 (Fund flow). The final balance of the attacker address is 0.117453 ALGO. No exchange deposit or bridge was identified by OAK. | — |
| 2026-12-07 about 19:20 (11:20 AM PT) | "we paused all six Algorand lending pools as well as the Voi pools" ([post 3](https://x.com/dork_fi/status/2130394970557436046)). The last application call from the attacker address is at 19:05:49. | response |
| 2026-12-07 about 19:33 (11:33 AM PT) | "We restored the correct price" ([post 3](https://x.com/dork_fi/status/2130394970557436046)). | response |
| 2026-12-07 about 19:48 to 20:17 (11:48 AM to 12:17 PM PT) | "moved our owner, price-feed and several other wallets to a different controlling key"; "The keys those accounts used before can no longer sign transactions." FUNC stopped. ([post 3](https://x.com/dork_fi/status/2130394970557436046), [post 4](https://x.com/dork_fi/status/2130394972121866505)) | response |
| 2026-12-08 20:11 | Operator thread: attacker address published ([post 7](https://x.com/dork_fi/status/2130394976618152010)), law enforcement notified with "a formal criminal complaint" filed ([post 8](https://x.com/dork_fi/status/2130394978195239251)), "redundant checks against price manipulation, private key security" promised ([post 9](https://x.com/dork_fi/status/2130394979608797189)); bad debt to be repaid ([post 5](https://x.com/dork_fi/status/2130394973522853933)). | response |

Key addresses:

- Attacker / borrower (named by the operator, [post 7](https://x.com/dork_fi/status/2130394976618152010)) — [`NKO7CQYHVIADQTCAADYRCR7LVHA65TMI4HSFG4HUV3Z7HMRPZWAOUDZVJ4`](https://explorer.perawallet.app/address/NKO7CQYHVIADQTCAADYRCR7LVHA65TMI4HSFG4HUV3Z7HMRPZWAOUDZVJ4/)
- Funding source 1 — [`GFA4D3RSIPQXBURAHJ6NSZY6L5BMVSBAQKXMYJIXNO6POUO66KVDSR4IIQ`](https://explorer.perawallet.app/address/GFA4D3RSIPQXBURAHJ6NSZY6L5BMVSBAQKXMYJIXNO6POUO66KVDSR4IIQ/)
- Funding source 2 — [`LVL56LPVONQ6N6BGAJPJYW4PSSDIEVBMVY6Y3WJ224HE6D2HSAL6MIDQG4`](https://explorer.perawallet.app/address/LVL56LPVONQ6N6BGAJPJYW4PSSDIEVBMVY6Y3WJ224HE6D2HSAL6MIDQG4/)
- Funding source 3 — [`GENODEJMKXGTMM6HBPU3IMOLQMJ47FWU5OOENQLO5ZAYHAWFCUSG32XQGM`](https://explorer.perawallet.app/address/GENODEJMKXGTMM6HBPU3IMOLQMJ47FWU5OOENQLO5ZAYHAWFCUSG32XQGM/)
- Funding source 4 — [`PE2LI66K36ZRJLDCAPNOWFDNIBJGXB5I2IJLXDYYAHIHCINSK37UCYVLJM`](https://explorer.perawallet.app/address/PE2LI66K36ZRJLDCAPNOWFDNIBJGXB5I2IJLXDYYAHIHCINSK37UCYVLJM/)
- Recipient of 25,000 ALGO (18:22:27) — [`BJ72YMYO74XRVHALOA4U5I64EH2VJK6RQ4BUA4DZ6JFAWKRSIF3JRXENZI`](https://explorer.perawallet.app/address/BJ72YMYO74XRVHALOA4U5I64EH2VJK6RQ4BUA4DZ6JFAWKRSIF3JRXENZI/)
- Recipient of 25,000 ALGO (18:24:51) — [`I4CHDUSFVVLASUIWLEQ2DHJOYGRNBFUAUK5N5T4HMJJJSSK5W5BCEQLBJU`](https://explorer.perawallet.app/address/I4CHDUSFVVLASUIWLEQ2DHJOYGRNBFUAUK5N5T4HMJJJSSK5W5BCEQLBJU/)
- Recipient of 26,206 ALGO — [`7TZ5XNIQ34ZCCJNWLC5AVXRDFSXNWJLUQA2T645HYG26QMAYW3RCRG7TNI`](https://explorer.perawallet.app/address/7TZ5XNIQ34ZCCJNWLC5AVXRDFSXNWJLUQA2T645HYG26QMAYW3RCRG7TNI/)
- Recipient of 7,339.9 ALGO — [`5KQFQJMV6ZLBDGGNGPLPF5GTWZHUTLUJ6GAZMBBL42JXRCLJ7C3MXTOMXY`](https://explorer.perawallet.app/address/5KQFQJMV6ZLBDGGNGPLPF5GTWZHUTLUJ6GAZMBBL42JXRCLJ7C3MXTOMXY/)
- Pool, oracle and price-feed wallet addresses — not published by the operator; undisclosed.

## Fund flow

Traced by OAK on 2026-12-09 with the public Algorand indexer (`mainnet-idx.4160.nodely.dev`, all 444 transactions touching the attacker address; `tools/explorer.py` does not support Algorand). All edges are `verified: oak`. The borrowing step itself is not drawn: OAK did not decode the application calls, so the amount taken from each pool is not traced (the operator's \$9,250 is the only figure). Recipient addresses are unlabelled; OAK found no exchange or bridge among them and does not claim there is none. Not drawn: payments of 0.0285 and 0.1 ALGO (box and application fees), five Folks Finance receipt-token sends at 18:26:11 to 18:26:33, and ALGO sends under 85 ALGO after 18:14. The attacker address is not asserted to be the same wallet that held the price-feed key. Native balance at 2026-12-09 is 0.117453 ALGO.

```oak-flow
as_of: 2026-12-09T12:00Z
nodes:
  - {id: n0, chain: algorand, address: NKO7CQYHVIADQTCAADYRCR7LVHA65TMI4HSFG4HUV3Z7HMRPZWAOUDZVJ4, role: attacker-eoa, label: "Attacker (named by operator)"}
  - {id: n1, chain: algorand, address: GFA4D3RSIPQXBURAHJ6NSZY6L5BMVSBAQKXMYJIXNO6POUO66KVDSR4IIQ, role: unknown, label: "Funding source 1"}
  - {id: n2, chain: algorand, address: LVL56LPVONQ6N6BGAJPJYW4PSSDIEVBMVY6Y3WJ224HE6D2HSAL6MIDQG4, role: unknown, label: "Funding source 2"}
  - {id: n3, chain: algorand, address: GENODEJMKXGTMM6HBPU3IMOLQMJ47FWU5OOENQLO5ZAYHAWFCUSG32XQGM, role: unknown, label: "Funding source 3"}
  - {id: n4, chain: algorand, address: PE2LI66K36ZRJLDCAPNOWFDNIBJGXB5I2IJLXDYYAHIHCINSK37UCYVLJM, role: unknown, label: "Funding source 4"}
  - {id: n5, chain: algorand, address: QSTVFXVQ6WW5WNATDGIJSZMOAUJVHUZAOPQSPBUN4CCYUA5W5R5PRU2AAI, role: unknown, label: "ALGO recipient F"}
  - {id: n6, chain: algorand, address: BJ72YMYO74XRVHALOA4U5I64EH2VJK6RQ4BUA4DZ6JFAWKRSIF3JRXENZI, role: unknown, label: "ALGO recipient A"}
  - {id: n7, chain: algorand, address: I4CHDUSFVVLASUIWLEQ2DHJOYGRNBFUAUK5N5T4HMJJJSSK5W5BCEQLBJU, role: unknown, label: "ALGO recipient B"}
  - {id: n8, chain: algorand, address: 7TZ5XNIQ34ZCCJNWLC5AVXRDFSXNWJLUQA2T645HYG26QMAYW3RCRG7TNI, role: unknown, label: "ALGO recipient C"}
  - {id: n9, chain: algorand, address: J5H4UEMDGQSO3NBWMDWKD7AVN6V6XUL6RHWWVAOF7JWNXIHVQ2UCWZPHH4, role: unknown, label: "ALGO recipient E"}
  - {id: n10, chain: algorand, address: 3IMNKFHT7BIUBIV57Y4VYQJM4BLXXWPKWY3CUN4QOIQ33CYJAVWKUDQF3Q, role: unknown, label: "Recipient 3 (unlabelled; target of an app call with 59 inner transactions)"}
  - {id: n11, chain: algorand, address: 5KQFQJMV6ZLBDGGNGPLPF5GTWZHUTLUJ6GAZMBBL42JXRCLJ7C3MXTOMXY, role: unknown, label: "ALGO recipient D"}
  - {id: n12, chain: algorand, address: C5AEEBCVRAPMVZ35NJLJBM6XNWH7ETJ7TITJSR7B7GO7FNU3UOPOYMKHY4, role: unknown, label: "ALGO recipient G"}
  - {id: n13, chain: algorand, address: 2GIZUPNYWOMLHAGNJ2E7RPNAYUG3FAZM3SJCMNJYFPUL5YMRHWBBVIIVLU, role: unknown, label: "Recipient 1 (ASA sales, unlabelled)"}
  - {id: n14, chain: algorand, address: GHDRSAOXBF3FVUGMF2BIHN4BGXPBEFFG4Y6KWBWQYCSAI5EK6EIWRDAPGI, role: unknown, label: "Recipient 2 (ASA sales, unlabelled)"}
edges:
  - {from: n1, to: n0, asset: ALGO, amount: 52.533479, tx: OUTDO36WCXJZZU3357WVWLRFPPEC2IISK5CC34CQQB7ODERESUTQ, time: 2026-12-07T16:54:56Z, verified: oak}
  - {from: n2, to: n0, asset: ALGO, amount: 83.338593, tx: QAMR2LSK3YTRL5BQSA3SQHMB42IG5CARSISPTQWUQ7HIZNV7QNDQ, time: 2026-12-07T16:54:56Z, verified: oak}
  - {from: n3, to: n0, asset: ALGO, amount: 96.786014, tx: GMUSB35JPBTXPNOWAPA5YYHBSXKWA4SCLYNYVOLUOXZ5BXFVH4PA, time: 2026-12-07T16:54:56Z, verified: oak}
  - {from: n4, to: n0, asset: ALGO, amount: 122.638168, tx: 57QZGUVB3NVL7635OTQDTNFP2IXYUIR3WGN52COBGIXR3J2HNXMQ, time: 2026-12-07T16:54:56Z, verified: oak}
  - {from: n0, to: n13, asset: goBTC, amount: 0.08795914, tx: 6VHBLQLOEBB5JDPVKYMKL4DNNGQXKCCMUOIKVQELK2PP2WUYECHA, time: 2026-12-07T18:12:51Z, verified: oak}
  - {from: n0, to: n13, asset: goETH, amount: 0.4401, tx: SKNMC4TEFOIVRT433JLAZDF55HOQ3J54UGGVISWDOTFRFOVX6U4A, time: 2026-12-07T18:13:06Z, verified: oak}
  - {from: n0, to: n13, asset: ASA-400593267-raw, amount: 17545447473464, tx: MG5UJ3GKKW4XWBB63Z2AWSGRR44NIV2XRZTAF2NKSQL65YE7GNNA, time: 2026-12-07T18:13:15Z, verified: oak}
  - {from: n0, to: n14, asset: UNIT, amount: 872.507, tx: QYY6QDFHVUP2AE2DTRNPQ7DL6UZFKLVJF7AOX5QEFZ4WUDMRCOVA, time: 2026-12-07T18:13:24Z, verified: oak}
  - {from: n0, to: n13, asset: USDC, amount: 2013.981173, tx: WJ25YFWTNC5Q2GFHWFHQJZBEC4EOKFXXJRFTNKQNINLCUTQXKFGA, time: 2026-12-07T18:13:30Z, verified: oak}
  - {from: n0, to: n13, asset: FOLKS, amount: 179.690429, tx: KCNDEWISRFJHH7ZX6WHENPFEXOBFLNT5I5QWVW45Z2JOS7XBGVUQ, time: 2026-12-07T18:13:36Z, verified: oak}
  - {from: n0, to: n13, asset: COOP, amount: 50567.108357, tx: TTFR5KKVRHDKIZ5ECFHUGOJBM4ULSFSIE5HOGULSC2IFHUCJQ56A, time: 2026-12-07T18:13:42Z, verified: oak}
  - {from: n0, to: n14, asset: TINY, amount: 79108.671947, tx: TYWZ7EQ7RDCRUSGE4MJTMOV7ZMV4JNZ2VMI55CVJK2IRTQLE2DJQ, time: 2026-12-07T18:13:51Z, verified: oak}
  - {from: n0, to: n14, asset: ALPHA, amount: 8720.305635, tx: KECXBXVQYQU77NI67YACBHVXGGSXID4ER6RPNQORDHWDSFSUP7VQ, time: 2026-12-07T18:13:57Z, verified: oak}
  - {from: n0, to: n14, asset: AKTA, amount: 5508.304727, tx: LNNLDVA7VCVBUGX3KVIHXFOTEA57EPA5B3GAX7AUUR4CKNKVAJ4Q, time: 2026-12-07T18:14:03Z, verified: oak}
  - {from: n0, to: n14, asset: HAY, amount: 16.955348, tx: RHMSFGUL7YK6DNR4KFP3KWEBLPI36SE6OHQHWNFFPHPO5HTBGLXQ, time: 2026-12-07T18:14:08Z, verified: oak}
  - {from: n0, to: n14, asset: xALGO, amount: 46.228763, tx: LJTI7YVMZIJ36AZOMWHLCYK7IJW6Y7KOJTKDFOMFBKC4C5PHFITQ, time: 2026-12-07T18:14:14Z, verified: oak}
  - {from: n0, to: n14, asset: HOG, amount: 87.71587, tx: ZSHGOEK3VXSYFJ5KTSSXI7ZR6ANKSOQTYEK3ODGTIRDZQFLPEVNQ, time: 2026-12-07T18:14:20Z, verified: oak}
  - {from: n0, to: n5, asset: ALGO, amount: 100, tx: DWDYQZ4PJ2JZZDBU67QNYTEQH5Y2PMMXO3IMT4E74CULBK6W2QRQ, time: 2026-12-07T18:14:37Z, verified: oak}
  - {from: n0, to: n6, asset: ALGO, amount: 25000, tx: X7X6V2SF4EQXGYGO4KNYLJAEJBYPTUBSFYNTC7HT6MD6STFV57WQ, time: 2026-12-07T18:22:27Z, verified: oak}
  - {from: n0, to: n7, asset: ALGO, amount: 25000, tx: HKCSNUG2EG5I6HLBUHSX6XRIILMADVBKFK4VIRDZ2TWFGMTU27NQ, time: 2026-12-07T18:24:51Z, verified: oak}
  - {from: n0, to: n8, asset: ALGO, amount: 26206, tx: 3BSIYFFLZRXLJ5LXVGCE3FSL7TXQ6E4AWOXM6OYJJAND2S26AP5Q, time: 2026-12-07T18:27:27Z, verified: oak}
  - {from: n0, to: n9, asset: ALGO, amount: 269.5, tx: 57IPWRSOO5JOLIHTVDKY4UH4RS2YMKSMSSTPYG4L56BAJUOCW2JA, time: 2026-12-07T18:30:43Z, verified: oak}
  - {from: n4, to: n0, asset: ALGO, amount: 7, tx: 6K7FDEXNN3VVJEZJ77S6KMHLXTREO4M46S6BFVZGNK4MW2ISDTHQ, time: 2026-12-07T18:33:29Z, verified: oak}
  - {from: n0, to: n10, asset: POW, amount: 227034.104638, tx: YBCLUG3ZEMOPRU2THU5AE2LPUCGVDICQDATWDGK3UW5LX7R5WAHA, time: 2026-12-07T18:33:43Z, verified: oak}
  - {from: n0, to: n10, asset: WBTC, amount: 0.00087356, tx: OUJC47OIPVK7GKWGYOZDYLB4P54KBUR5SECFFSTBHBIGONY2LKKA, time: 2026-12-07T18:34:00Z, verified: oak}
  - {from: n0, to: n10, asset: USDC, amount: 19.63736, tx: GVPSI7WTHIOYVXP5WXMJVBULVRUPS7TGKLZQE223L36JNSIZB4EQ, time: 2026-12-07T18:34:08Z, verified: oak}
  - {from: n0, to: n10, asset: WETH, amount: 0.52945213, tx: Z6LG27VSE4WO7CRWOIT6QB24L4ZSDBDSUZPKJJ3DM4NC3WXLXD3A, time: 2026-12-07T18:34:20Z, verified: oak}
  - {from: n0, to: n11, asset: ALGO, amount: 7339.9, tx: XA4YIYMUE3ANMC3Y52KIYISM4ZCEPYB32PL4NJ2ADBT355LBF7ZA, time: 2026-12-07T18:35:23Z, verified: oak}
  - {from: n0, to: n12, asset: ALGO, amount: 85, tx: DISYCU43QXLFLKCWOS4GMLUSAG3JWNOHB3FJUGZRN6XJP7424QHA, time: 2026-12-07T18:52:56Z, verified: oak}
```

## Root-cause evidence

- **Technique:** OAK-T11.014
- **Source:** <https://x.com/dork_fi/status/2130394967667589182>; <https://x.com/dork_fi/status/2130394969106174043>; <https://x.com/dork_fi/status/2130394972121866505>
- **Source type:** operator
- **Confidence:** confirmed
- **Evidence:** Confirmed by the operator for the mechanism (an operations key, the price-feed wallet's, was used to post false prices that the pools accepted); not established for how the key was obtained. The operator says the attacker "used one of our operations keys to post false ALGO prices to the DorkFi price oracle", that "This was a compromise of our operations keys. It was not a flaw in the lending pool contracts", and that it moved owner and price-feed control to a new key. On-chain, OAK confirms the attacker address was funded at 16:54:56 UTC, made a burst of application calls and payments from 18:10:16, sent borrowed assets onward from 18:12:51, and made its last application call at 19:05:49, before the pools were paused at about 19:20. No independent forensic firm has published; the operator also says "We are still investigating." The route from the exposed FUNC tool to the key is the operator's hypothesis, not a finding, and the price-update transactions are not identified.

## Open questions

- How the price-feed key was obtained; the operator has "not confirmed whether the keys were taken from this server".
- The price-feed wallet address, the oracle application, and the false prices posted; none is published.
- Which on-chain transactions are the borrows, and the split between Pools A and B.
- Who controls the recipient addresses, and whether the funds reached an exchange.

## Public references

- `[dorkfi2026a]` — DorkFi (@dork_fi), "DorkFi Security Update | December 8, 2026", post 1 (2026-12-08): <https://x.com/dork_fi/status/2130394967667589182>
- `[dorkfi2026b]` — DorkFi (@dork_fi), post 2, "What happened?" (2026-12-08): <https://x.com/dork_fi/status/2130394969106174043>
- `[dorkfi2026c]` — DorkFi (@dork_fi), post 3, "What we did" (2026-12-08): <https://x.com/dork_fi/status/2130394970557436046>
- `[dorkfi2026d]` — DorkFi (@dork_fi), post 4, "How the keys were exposed" (2026-12-08): <https://x.com/dork_fi/status/2130394972121866505>
- `[dorkfi2026e]` — DorkFi (@dork_fi), post 5, "Repaying the bad debt" (2026-12-08): <https://x.com/dork_fi/status/2130394973522853933>
- `[dorkfi2026h]` — DorkFi (@dork_fi), post 8, formal criminal complaint (2026-12-08): <https://x.com/dork_fi/status/2130394978195239251>
- `[dorkfi2026f]` — DorkFi (@dork_fi), post 7, attacker address and law enforcement (2026-12-08): <https://x.com/dork_fi/status/2130394976618152010>
- `[dorkfi2026g]` — DorkFi (@dork_fi), post 9, "Thank you for your patience" (2026-12-08): <https://x.com/dork_fi/status/2130394979608797189>
