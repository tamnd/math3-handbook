---
title: Notes
---

## History

Diffie and Hellman proposed signatures with a public key for checking in the paper that started public-key cryptography [@diffie1976]. Lamport signed one message with a one-way function in a report of 1979 [@lamport1979]. Goldwasser, Micali and Rivest gave the definition of @def:dsig-unforgeable, with an adversary that picks its signing queries one after another, and built a scheme that meets it from pairs of permutations [@goldwassermicalirivest1988]. Merkle authenticated many one-time keys by a tree of hashes, so that one short public key covers them all [@merkle1989b].

Fiat and Shamir turned an identification scheme into a signature scheme by a hash of the message and the first message [@fiatshamir1987]. Schnorr gave the scheme of @alg:dsig-schnorr in a group of prime order, with short signatures [@schnorr1991]. Pointcheval and Stern proved the forking lemma and with it the security of such signatures in the random oracle model [@pointchevalstern2000]. Bellare and Neven stated the lemma for any algorithm that gets a list of random values, in the form of @lem:dsig-forking [@bellareneven2006].

Bellare and Rogaway computed the exact loss of the proof for the full-domain hash and proposed PSS, a scheme with random choices and a tight proof [@bellarerogaway1996]. Coron lowered the loss from the number of hash queries to about the number of signing queries [@coron2000]. Boneh, Lynn and Shacham found the signatures of one group element in a group with a pairing [@bls2004].

Deterministic nonces for DSA and ECDSA are specified in RFC 6979 of 2013 [@rfc6979], and EdDSA in RFC 8032 of 2017 [@rfc8032]. The standard FIPS 186-5 of February 2023 approves RSA signatures, ECDSA with random or deterministic nonces, and EdDSA. DSA is no longer specified there and may only be used to check signatures made before [@fips1865, Section 1].

## Where it goes

Chapter 9 studies proofs that show nothing beyond their claim, and it uses the identification scheme of Schnorr. Chapter 11 asks which of the schemes of this chapter survive an adversary with a quantum computer. The schemes of @sec:dsig-one-time use only a hash function, and Chapter 11 returns to them.

## Other books

[@katzlindell2020, Chapter 13] covers hash-and-sign, RSA signatures and the scheme of Schnorr, and [@katzlindell2020, Section 14.4] covers the signatures of Lamport, chains and trees. [@bonehshoup2023, Chapters 13 and 14] treats signatures in general and signatures from hash functions, with exact advantages. [@bonehshoup2023, Chapter 15] treats pairings and BLS signatures with aggregation, [@bonehshoup2023, Chapter 19] treats identification and signatures from protocols of three moves, and [@bonehshoup2023, Chapter 21] treats key exchange with authentication.
