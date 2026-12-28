---
title: Notes
---

## History

Diffie and Hellman proposed public-key cryptography in 1976 [@diffie1976]. They gave a method to agree on a key, but no scheme for encryption. Rivest, Shamir and Adleman gave the first one in 1978, with the proof of correctness from Euler's theorem [@rivest1978]. Rabin showed in a report of January 1979 that inverting squares modulo $N$ is as hard as factoring $N$ [@rabin1979], a proof of the kind that RSA still lacks. Goldwasser and Micali defined semantic security in 1984 and gave the first scheme with a proof of it, from quadratic residues [@goldwassermicali1984].

The attacks on small exponents came next. Håstad treated messages that are sent in related forms to several users [@hastad1988], and Wiener found small secret exponents with continued fractions [@wiener1990]. Coppersmith's method for small roots modulo $N$ came in 1997 [@coppersmith1997]. Boneh's survey of 1999 collects these attacks, with a proof of Wiener's theorem and a sketch of the method of Coppersmith [@boneh1999].

Bellare and Rogaway proposed OAEP in 1994 and proved it semantically secure in the random oracle model [@bellarerogaway1994]. In 1998 Bleichenbacher showed that the older padding of PKCS #1 v1.5 falls to an adversary that learns only whether a ciphertext has the right form [@bleichenbacher1998]. In 2001 Shoup showed that their argument for chosen ciphertexts had a gap that no black-box proof can close for a general trapdoor permutation, and he proposed OAEP+ [@shoup2001]. In the same year Fujisaki, Okamoto, Pointcheval and Stern proved that RSA-OAEP is secure under chosen ciphertexts in the random oracle model under the RSA assumption; the journal version appeared in 2004 [@fujisaki2004].

The quadratic sieve is due to Pomerance [@shoup2008, Section 15.5], and his article of 1996 tells the history of the quadratic sieve and the number field sieve [@pomerance1996]. RSA-129 was factored in April 1994 with the quadratic sieve, on the computers of about 600 volunteers [@atkins1995]. The number field sieve then took over: RSA-768 in 2009 [@kleinjung2010], RSA-240 and RSA-250 in 2019 and 2020 [@boudot2020]. The same team surveys the state of the art in 2022 [@boudot2022]. Shor's algorithm appeared at a conference in 1994 and in a journal in 1997 [@shor1997].

## Where it goes

Chapter 6 answers the opening question in a different way: with the method of Diffie and Hellman, two people agree on a key, and the hard problem is the discrete logarithm. On a quantum computer, Shor's algorithm would solve that problem too [@shor1997]. Chapter 7 takes the discrete logarithm into the group of points of an elliptic curve. Chapter 8 uses the trapdoor permutation of this chapter in the other direction: the owner of $d$ signs, and everyone checks with $e$.

The proof of @prop:rsac-coppersmith uses the reduction of lattices, which this chapter does not treat. Boneh's survey gives a sketch of it [@boneh1999]. Chapter 11 builds key encapsulation mechanisms in the sense of @def:rsac-kem whose security does not rest on factoring. The standard ML-KEM of August 2024 is such a mechanism, and its security rests on problems about lattices [@fips203]. The quantum computer of @sec:rsac-factoring is treated in a later volume of the handbook.

## Other books

[@katzlindell2020, Chapters 9, 10, 12 and 15] gives the RSA assumption, the algorithms for factoring with the quadratic sieve, the definitions of public-key encryption with the hybrid schemes, and the schemes of Goldwasser and Micali and of Rabin. [@bonehshoup2023, Chapters 10, 11 and 12] treats the tools of public-key cryptography, public-key encryption and security under chosen ciphertexts. Its Section 12.3 proves the security of the RSA mechanism with a cipher, and Section 12.8.4 states the result on OAEP. Its Chapter 16 treats the attacks on the number-theoretic assumptions. [@shoup2008, Chapter 15] derives the heuristic cost of the quadratic sieve.
