---
title: Summary
---

- A signature scheme is a triple $(\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$ (@def:dsig-scheme). It is unforgeable under chosen messages if no efficient adversary that sees signatures on messages of its choice makes a valid signature on a new message (@def:dsig-unforgeable).
- Textbook RSA signatures can be forged (@prop:dsig-textbook-rsa). Hashing with a collision-resistant function extends a scheme for short messages to all messages (@thm:dsig-hash-and-sign).
- Lamport's scheme signs one message with one-way values (@thm:dsig-lamport). Winternitz chains with a checksum sign several bits per value (@prop:dsig-winternitz), and a Merkle tree of one-time keys signs $2^h$ messages (@thm:dsig-merkle-many).
- The full-domain hash $H(m)^d \bmod N$ is unforgeable in the random oracle model if the RSA problem is hard, with the loss $q_H + q_S + 1$ (@thm:dsig-fdh). PSS has a tight proof.
- In Schnorr's protocol two answers to one commitment give the key, and a transcript can be made without the key (@def:dsig-identification, @eq:dsig-extract).
- Schnorr signatures replace the checker by a hash of the commitment and the message (@def:dsig-schnorr). Two runs that part at one hash query give the key (@lem:dsig-forking), so a forger gives a discrete logarithm (@thm:dsig-schnorr).
- DSA and ECDSA are relatives of Schnorr signatures, and a repeated nonce gives the key. A nonce computed from the key and the message by a pseudorandom function is as good as a random one (@prop:dsig-deterministic). EdDSA is a Schnorr signature on an Edwards curve (@alg:dsig-eddsa).
- A BLS signature $H(m)^x$ is one group element, checked with a pairing, and it is unforgeable if the computational Diffie-Hellman problem is hard (@thm:dsig-bls). The product of many signatures is checked at once (@prop:dsig-aggregate); a rogue key breaks the check on one message unless keys are tied to their owners.
- A certificate is a signature of an authority on a name and a key (@def:dsig-certificate). A signed exchange that does not sign the peer's name lets an adversary take the place of a party (@prop:dsig-identity-attack). An exchange with fresh exponents has forward secrecy (@def:dsig-forward-secrecy).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$ | a signature scheme, with its algorithms for keys, signing and checking | @sec:dsig-opening |
| $pk$, $sk$ | the public key and the secret key | @sec:dsig-opening |
| $\sigma$ | a signature | @sec:dsig-opening |
| $\mathsf{Forge}$ | the game of forgery under chosen messages | @sec:dsig-opening |
| $w$ | the base of the Winternitz chains | @sec:dsig-one-time |
| $q_H$, $q_S$ | the numbers of hash queries and of signing queries of an adversary | @sec:dsig-fdh |
| $g^x$ | the public key $y = g^x$ of Schnorr's protocol, with the secret key $x$ | @sec:dsig-schnorr |
| $(R, s)$ | a commitment $R = g^k$ and an answer $s = k + ex$ | @sec:dsig-schnorr |
| $\hat e$ | a symmetric pairing $\mathbb{G} \times \mathbb{G} \to \mathbb{G}_T$ | @sec:dsig-bls |
| $\mathit{cert}_A$ | the certificate of the party $A$ | @sec:dsig-certificates |
