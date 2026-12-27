---
title: The post-quantum standards
---

An adversary who records your encrypted traffic today can keep it for twenty years. If a large quantum computer exists by then, Shor's algorithm finds the factors of an RSA modulus and the discrete logarithms of Chapters 6 and 7, and the old traffic opens. So a key exchange must resist that machine now, before anyone builds it, if anyone ever does. In August 2024 NIST published three standards for this purpose, FIPS 203, 204 and 205 [@fips203; @fips204; @fips205].

::: figure fig:pqcs-timeline {fig=c9-pqcs-timeline width=1.0}
The process of NIST for post-quantum standards, with the number of schemes in each round (round 3 had 7 finalists and 8 alternates). The dates up to the standards of August 2024 are from the timeline of the project [@nistpqctimeline2026], and the number of submissions is from [@nistir8240]. The choice of HQC is from [@nisthqc2025], the third round of the additional signatures from [@nistir8610], and the planned removal of the old schemes by 2035 from [@nistpqc2026]. All pages were read on 25 December 2026.
:::

This chapter studies the mathematics that these standards use. Their keys live in a ring of polynomials, and a fast transform multiplies in it. A general transform turns a scheme that is secure under chosen plaintexts into a key encapsulation that is secure under chosen ciphertexts. A signer that stops and starts again hides its key. A signature from a hash function only grows from the chains and trees of Chapter 8. The chapter ends with the state of the standards in December 2026 and a link to codes.

## Goals

After this chapter you can:

- say why keys change before a large quantum computer exists, and name the three standards with their dates;
- compute in the ring $\mathbb{Z}_q[X]/(X^n + 1)$, with the sign on the wrap;
- state module-LWE, and write it as an instance of LWE with a pattern;
- multiply in the ring with the number-theoretic transform, and prove that $X^{256} + 1$ splits modulo 3329 into 128 factors of degree 2;
- state the scheme inside ML-KEM, prove that it decrypts correctly and that it is secure under chosen plaintexts, and count the bytes of its keys and ciphertexts;
- prove the security of the Fujisaki-Okamoto transform in the random oracle model, with its exact loss, and show the attack on a scheme without the second encryption;
- prove that rejection makes the law of a signature answer independent of the key;
- derive the mean number of tries of ML-DSA and the sizes of its keys and signatures from the parameters;
- compute the size of every SLH-DSA signature from its parameters;
- read the state of a standard from NIST, with the date.

## Prerequisites

From A4 you need the [[quotient-ring|quotient ring]] (@def:rquo-quotient-ring). From A5 you need the cyclotomic polynomials: they are irreducible over $\mathbb{Q}$ (@thm:cycl-irreducible), and modulo a prime they split by the order of the prime (@thm:cycl-mod-q). From A2 you need the Fourier basis (@prop:cip-dft-unitary), and from P1 rejection sampling (@thm:rejection-correct). From Chapter 10 you need learning with errors, the SIS problem and the scheme of Regev with its proof of security (@def:latw-lwe, @def:latw-sis, @def:latw-regev, @thm:latw-regev-secure). From this volume you also need the game-hopping of Chapter 1 (@lem:secd-difference) and security under chosen plaintexts and chosen ciphertexts (@def:symc-cpa, @def:symc-cca). You need the random oracle model (@def:hmsg-random-oracle), public-key encryption and key encapsulation (@def:rsac-public-key-encryption, @def:rsac-kem), and ElGamal encryption (@def:dlgc-elgamal). From Chapter 8 you need the keys of Lamport and Winternitz, Merkle trees and Schnorr identification (@def:dsig-lamport, @alg:dsig-winternitz, @thm:dsig-merkle-many, @def:dsig-schnorr).
