# doge.gay — valid signatures passed to `joinParty` minted unbacked wrapped DOGE, with the signing-key or signing-service compromise unconfirmed — third-party Dogecoin bridge / Ethereum and BNB Chain — 2026-12-20

**Loss:** **~\$2.08M** per SlowMist's alert ("Loss: ~$2.08M"); **~\$4.9M** per DefiLlama's hacks database (`amount: 4900000`, chains Ethereum, BSC, Dogecoin). The two figures differ and OAK could not reconcile them. DefiLlama's description says the attacker sold part of the unauthorized supply for ETH and BNB and "reportedly redeemed additional tokens for 40 million native DOGE held in the bridge's reserves". The operator's statement on <https://doge.gay/> (undated; read by OAK on 2026-12-23) says "The funds stolen were nearly entirely my own", and that almost all of it was USDT, ETH and BNB in the bridge's liquidity pairs on Uniswap and similar venues. On native DOGE it first says "internal controls thankfully prevented that from being drained", then corrects it: "The attacker DID steal some doge (those 20M transactions are his)" and "Most doge was already in offline wallets". That points to about 20 million DOGE taken, against DefiLlama's 40 million; OAK has not traced the Dogecoin leg. The operator offers to send real Dogecoin to users who held the bridged token at the time of the hack.

**OAK Techniques observed:** **OAK-T10.001** (Validator / Signer Key Compromise — *primary, reported by SlowMist; the compromise itself is unconfirmed*. The `joinParty` function of the wrapped-DOGE contract mints a caller-specified amount to a caller-specified address once a signature check passes. SlowMist suspects the signer's private key was compromised or the signing service was breached; the exact cause was under investigation. The mint-authorising signature is the control that failed. See [`techniques/T10.001-validator-signer-key-compromise.md`](../techniques/T10.001-validator-signer-key-compromise.md)). T11.001 (Third-Party Signing-Vendor UI / Signing-Flow Compromise) is not declared: no source says a vendor or signing flow was involved. T10.002 (Message-Verification Bypass) is not declared: SlowMist says the signature verification passed, not that it was bypassed.

**Attribution:** **unattributed** (minting recipient and transaction sender [`0xD903ECf8f49E7b04F7af4890040B6553ee328580`](https://etherscan.io/address/0xD903ECf8f49E7b04F7af4890040B6553ee328580), labelled "Attacker" by SlowMist).

**Key teaching point:** **Bound what one signature can mint, and keep the mint signer off any single online key.** A bridge or wrapped-token contract that mints any amount to any address on one valid signature, with no per-period cap and no check against reserves, turns a single stolen key or breached signing service into unlimited supply. Enforce a mint cap and a reserve-backing check inside the contract, and require a threshold of independent signers.

## Summary

On 2026-12-20 an attacker transaction on Ethereum called the wrapped-DOGE contract of the doge.gay third-party Dogecoin bridge and minted tokens to the sender's address. SlowMist reported on 2026-12-21 that `joinParty` mints a specified number of tokens straight to a specified address once signature verification passes, and suspected a compromised signer key or a breached signing service. DefiLlama's description of the incident says unbacked wrapped DOGE appeared on Ethereum and BNB Chain, part was sold for ETH and BNB, and about 40 million native DOGE was reportedly redeemed from the bridge's reserves. How the valid signatures were obtained is undisclosed. The native Dogecoin network is not described as affected in the sources OAK read.

## Timeline (UTC)

**Flaw** (mint authorisation by signature), **Take** (signed mint), **Money** (sale and redemption), **Response**. The mint time is the block time from OAK's lookup; SlowMist's post time is from the X API.

| When | What happened | OAK |
|---|---|---|
| Before 2026-12-20 (undisclosed) | The wrapped-DOGE contract [`0x4206931337dc273a630d328dA6441786BfaD668f`](https://etherscan.io/address/0x4206931337dc273a630d328dA6441786BfaD668f) exposes `joinParty`, which mints a specified amount to a specified address after signature verification (SlowMist). How the minter key or signing service was compromised, and when, is undisclosed. | **T10.001** |
| 2026-12-20 14:50:59 | Transaction [`0x6c83933ae749819110a34be2045e18d81b2d919de7da3c63f7ddfb7827a62b56`](https://etherscan.io/tx/0x6c83933ae749819110a34be2045e18d81b2d919de7da3c63f7ddfb7827a62b56) from the attacker address to the contract mints 1000000000000000000000000 raw units of DOGE (token decimals not checked by OAK) from the zero address to the attacker address (traced by OAK). | **T10.001** |
| After 2026-12-20 14:50 (undisclosed) | Further mints on Ethereum and BNB Chain, the sale of part of the supply for ETH and BNB, and the redemption of about 40 million native DOGE from reserves are relayed by DefiLlama; no transaction hashes are published in the sources, and OAK's public RPC lookup of the attacker's transfers failed. Destination of proceeds undisclosed. | — |
| 2026-12-21 07:01:04 | SlowMist posts a TI alert naming `joinParty`, the attacker, victim and vulnerable contract, and this transaction. | response |
| By 2026-12-23 (statement undated) | The operator replaces the site with a statement: the bridge "is dead", the stolen funds were nearly all the operator's own liquidity, most DOGE was in offline wallets, the remaining online DOGE was moved to offline wallets by the operator, and users who held bridged DOGE at the time of the hack will be repaid in native Dogecoin. "The investigations are still ongoing." No cause is given. The Dogecoin address the operator names as its own is printed only in shortened form, so OAK does not reproduce it. | response |

Key addresses:

- Attacker / mint recipient — [`0xD903ECf8f49E7b04F7af4890040B6553ee328580`](https://etherscan.io/address/0xD903ECf8f49E7b04F7af4890040B6553ee328580)
- Vulnerable wrapped-DOGE contract (SlowMist lists it as both "Victim" and "Vulnerable Contract") — [`0x4206931337dc273a630d328dA6441786BfaD668f`](https://etherscan.io/address/0x4206931337dc273a630d328dA6441786BfaD668f)
- BNB Chain contract and addresses — undisclosed.

## Fund flow

```oak-flow
as_of: 2026-12-23T12:00Z
nodes:
  - {id: tok, chain: ethereum, address: 0x4206931337dc273a630d328dA6441786BfaD668f, role: vulnerable-contract, label: "Wrapped-DOGE contract (mint source)"}
  - {id: atk, chain: ethereum, address: 0xD903ECf8f49E7b04F7af4890040B6553ee328580, role: attacker-eoa, label: "Attacker / mint recipient"}
edges:
  - {from: tok, to: atk, asset: DOGE, amount: 1000000000000000000000000, tx: 0x6c83933ae749819110a34be2045e18d81b2d919de7da3c63f7ddfb7827a62b56, time: 2026-12-20T14:50:59Z, technique: T10.001, verified: oak}
```

What the trace adds beyond SlowMist:

- **The cited transaction is a mint.** One transfer, from the zero address to the attacker, in the doge.gay contract. The amount is shown in raw units; OAK did not read the token's decimals, so no USD or DOGE value is claimed for it.
- **Not traced:** the other mints, the BNB Chain leg, the sales and the reserve redemption. Public RPC log queries for the attacker address failed (rate limit / refusal) and the Blockscout lookup returned HTTP 403.

## Root-cause evidence

- **Technique:** OAK-T10.001
- **Source:** <https://x.com/SlowMist_Team/status/2134906986147848460>; <https://api.llama.fi/hacks>
- **Source type:** security-firm
- **Confidence:** reported
- **Evidence:** SlowMist, a third-party monitor, says the `joinParty` function "mints a specified number of tokens directly to the specified address" once signature verification has passed, and that "the signer's private key may have been compromised, or that the signing service has been breached; the exact cause is currently under investigation". DefiLlama's entry (an aggregator, no primary source given) describes an exploit of the bridge's mint authorization mechanism and repeats SlowMist's key-or-service hypothesis; it is not independent. OAK's check confirms one mint transaction from the named sender. Whether the key was stolen or the service flawed is undisclosed. The operator's statement on <https://doge.gay/> confirms the hack and the losses but gives no cause ("The investigations are still ongoing"), so the mechanism stays `reported` and T10.001 is the nearest fit, not a settled one.

## Public references

- `[slowmist2026dogegay]` — SlowMist (X), TI alert on doge.gay (2026-12-21 07:01 UTC): <https://x.com/SlowMist_Team/status/2134906986147848460>
- `[defillama2026dogegay]` — DefiLlama, hacks database entry "Doge.gay Bridge": <https://api.llama.fi/hacks>
- `[dogegay2026statement]` — doge.gay operator statement, "The Doge bridge is dead :(" (undated, read 2026-12-23): <https://doge.gay/>
- Mint transaction (Etherscan): <https://etherscan.io/tx/0x6c83933ae749819110a34be2045e18d81b2d919de7da3c63f7ddfb7827a62b56>
