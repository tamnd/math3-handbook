---
title: Summary
---

- An adversary can record ciphertexts now and read them when it has a quantum computer, so key exchange must change first. The standards FIPS 203, 204 and 205 of 13 August 2024 give ML-KEM, ML-DSA and SLH-DSA, each in several of five categories of strength.
- The ring $R_q = \mathbb{Z}_q[X]/(X^n + 1)$ with $n$ a power of 2 has a product with a sign on the wrap (@def:pqcs-ring, @eq:pqcs-negacyclic). A product is a negacyclic matrix times a vector, but only $n$ numbers are stored. $X^n + 1$ is the cyclotomic polynomial $\Phi_{2n}$.
- If $q \equiv 1 \pmod{2n}$, evaluation at the roots of $X^n + 1$ is an isomorphism of $R_q$ onto $\mathbb{Z}_q^n$ (@thm:pqcs-ntt). Butterflies compute it with $(n/2) \log_2 n$ products (@alg:pqcs-ntt).
- Modulo 3329, 17 has order 256 and no element has order 512, so $X^{256} + 1$ is a product of 128 irreducible factors of degree 2 (@prop:pqcs-kyber-split). Modulo 8380417 it splits into linear factors.
- The transform of Fujisaki and Okamoto derives the coins from the message, encrypts again on decapsulation, and refuses with a secret pseudorandom key (@def:pqcs-fo). In the random oracle model it turns security under chosen plaintexts into security under chosen ciphertexts, with the loss of @eq:pqcs-fo-bound (@thm:pqcs-fujisaki-okamoto).
- Without the second encryption, a changed ElGamal ciphertext makes the decapsulation reveal the challenge key (@prop:pqcs-reaction-attack).
- An answer $y + c s$ with small integer coefficients shows the key. If the signer keeps only answers in a set $S$ with $S - v \subseteq Y$ for every shift $v$, the kept answer is uniform on $S$ and the number of tries is geometric, whatever the key is (@thm:pqcs-aborts). This is Fiat-Shamir with aborts.
- SLH-DSA rests on a hash function only. A hypertree of Merkle trees signs a FORS key, a few-time scheme chosen by the digest of the message (@def:pqcs-hypertree, @def:pqcs-fors, @alg:pqcs-fors). A signature has $(1 + k(1 + a) + h + d(2n + 3)) n$ bytes, from 7856 to 49856 (@prop:pqcs-slh-sizes).
- In December 2026 the hybrid exchange X25519MLKEM768 sends 1216 bytes one way and 1120 the other. FN-DSA from Falcon is in development as FIPS 206, and HQC from codes was selected in March 2025.
- Decoding a random linear code is a second hard problem. McEliece hides a Goppa code behind a random basis, and his scheme needs a transform of the kind of @def:pqcs-fo.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R_q$ | the ring $\mathbb{Z}_q[X]/(X^n + 1)$, with $n$ a power of 2 and $q \ge 2$ | @sec:pqcs-module-lwe |
| $\psi$ | an element of order $2n$ in $\mathbb{Z}_q$ | @sec:pqcs-ntt |
| $\mathrm{NTT}(a)$ | the values of $a \in R_q$ at the roots $\psi, \psi^3, \dots, \psi^{2n-1}$ | @sec:pqcs-ntt |
| $\mathrm{BitRev}_L(i)$ | the number whose $L$ binary digits are those of $i$ in reverse order | @sec:pqcs-ntt |
| $\delta$ | the failure probability of an encryption scheme | @sec:pqcs-fo |
| $\mathrm{FO}[\mathrm{PKE}]$ | the key encapsulation mechanism that the transform makes from $\mathrm{PKE}$ | @sec:pqcs-fo |
| $\gamma$, $\beta$ | the bound of the nonce and the bound of the shift $c s$ in the rejection step of ML-DSA | @sec:pqcs-ml-dsa |
| $\mathrm{len}$ | the number of chains of a one-time key of SLH-DSA, $2n + 3$ | @sec:pqcs-slh-dsa |
| $n$, $h$, $d$, $h'$, $a$, $k$ | the number of bytes of a hash value, the height of the hypertree, the number of layers, the height of one tree, the height of a FORS tree and the number of FORS trees of SLH-DSA | @sec:pqcs-slh-dsa |
