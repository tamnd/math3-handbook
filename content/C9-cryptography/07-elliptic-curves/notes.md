---
title: Notes
---

## History

Miller and Koblitz proposed the groups of points of elliptic curves for cryptography independently. The paper of Miller is in the proceedings of CRYPTO '85, which appeared in 1986 [@miller1986]; the paper of Koblitz appeared in 1987 [@koblitz1987]. Attacks with points of small order came later. Lim and Lee described them in 1997 for groups of numbers modulo $p$ [@limlee1997], and Biehl, Meyer and Müller pointed out invalid curve attacks in 2000 [@biehl2000]. In 2006 Bernstein gave Curve25519 with the ladder on the first coordinate [@bernstein2006], and in 2007 Bernstein and Lange showed that the Edwards form with a nonsquare $d$ has a complete law of addition [@bernsteinlange2007]. Gallant, Lambert and Vanstone gave the split of a multiple by an endomorphism in 2001 [@gallant2001].

The first transfer of a logarithm to a finite field is that of Menezes, Okamoto and Vanstone, of 1993, with the Weil pairing [@mov1993]. For anomalous curves, Semaev published a method for points of order $p$ in 1998 [@semaev1998], and Smart published the method with a lift in 1999 [@smart1999]. Miller's algorithm for the pairing appeared in a journal in 2004 [@miller2004].

The pairings then became a tool. Joux gave the exchange among three parties in one round [@joux2004], and Boneh and Franklin gave identity-based encryption, which answered the question of Shamir of 1984 [@bonehfranklin2003, Section 1]. Curves for pairings came in families, and the specification of the IETF gives BLS12-381 with its expected level of 126 bits [@sakemi2026, Section 4.2.1].

Charles, Goren and Lauter proposed the hash on the graph of supersingular curves, and Jao and De Feo the exchange SIDH; the survey of De Feo of 2017 treats both [@defeo2017, Sections 13 and 14]. CSIDH appeared in 2018 [@castryck2018]. In 2022 Castryck and Decru recovered the secrets of SIDH from the images of torsion points, and NIST then eliminated SIKE from its fourth round [@nistir8545, Section 3.4]. In May 2026 NIST chose SQIsign for the third round of its process for additional signatures [@nistir8610].

## Where it goes

Chapter 8 signs with curves. EdDSA uses the Edwards form of @sec:eccp-edwards, and the short signatures of Boneh, Lynn and Shacham use a pairing of @sec:eccp-pairings. Chapter 9 builds commitments and proofs on groups of prime order, and the groups of this chapter serve there. Chapter 10, Lattices and learning with errors, shows that a few known bits of each nonce of ECDSA give the key, and builds schemes that do not rest on logarithms. Chapter 11, The post-quantum standards, treats the schemes that NIST made standards for a world with large quantum computers, in which the schemes of this chapter, except perhaps those on isogenies, are insecure.

## Other books

[@bonehshoup2023, Chapter 15] treats curves and pairings with exact advantages, and identity-based encryption. [@washington2008, Chapters 5 and 6] gives the attacks of @sec:eccp-anomalous and @sec:eccp-mov with the mathematics in full, and its later chapters prove the properties of the Weil pairing. [@silverman2009, Chapter XI] treats the algorithmic side, including the attacks of this chapter. [@defeo2017] is a careful introduction to isogenies for cryptography.
