---
title: Summary
---

- An adversary can record ciphertexts now and read them when it has a quantum computer, so key exchange must change first. The standards FIPS 203, 204 and 205 of 13 August 2024 give ML-KEM, ML-DSA and SLH-DSA, each in several of five categories of strength.
- The ring $R_q = \mathbb{Z}_q[X]/(X^n + 1)$ with $n$ a power of 2 has a product with a sign on the wrap (@def:pqcs-ring, @eq:pqcs-negacyclic). A product is a negacyclic matrix times a vector, but only $n$ numbers are stored. $X^n + 1$ is the cyclotomic polynomial $\Phi_{2n}$.
- Module-LWE asks to tell $b = sA + e$ over $R_q$ from a uniform vector (@def:pqcs-module-lwe). It is LWE with a pattern in its matrix, and for suitable parameters it is as hard as problems on module lattices in the worst case (@prop:pqcs-module-worst-case).
- If $q \equiv 1 \pmod{2n}$, evaluation at the roots of $X^n + 1$ is an isomorphism of $R_q$ onto $\mathbb{Z}_q^n$ (@thm:pqcs-ntt). Butterflies compute it with $(n/2) \log_2 n$ products (@alg:pqcs-ntt).
- Modulo 3329, 17 has order 256 and no element has order 512, so $X^{256} + 1$ is a product of 128 irreducible factors of degree 2 (@prop:pqcs-kyber-split). Modulo 8380417 it splits into linear factors.
- K-PKE is the scheme of Regev over $R_q$, with small secrets and rounded ciphertexts (@def:pqcs-k-pke). It decrypts correctly when each coefficient of the noise has $\lvert N_i \rvert \le 831$, and for ML-KEM-768 it fails with the probability $2^{-164.8}$ (@prop:pqcs-correctness). Module-LWE makes it secure under chosen plaintexts (@thm:pqcs-pke-secure).
- ML-KEM puts K-PKE inside the transform of the next item (@alg:pqcs-ml-kem). For ML-KEM-768 the key has 1184 bytes and the ciphertext 1088 bytes.
- The transform of Fujisaki and Okamoto derives the coins from the message, encrypts again on decapsulation, and refuses with a secret pseudorandom key (@def:pqcs-fo). In the random oracle model it turns security under chosen plaintexts into security under chosen ciphertexts, with the loss of @eq:pqcs-fo-bound (@thm:pqcs-fujisaki-okamoto).
- Without the second encryption, a changed ElGamal ciphertext makes the decapsulation reveal the challenge key (@prop:pqcs-reaction-attack).
- An answer $y + c s$ with small integer coefficients shows the key. If the signer keeps only answers in a set $S$ with $S - v \subseteq Y$ for every shift $v$, the kept answer is uniform on $S$ and the number of tries is geometric, whatever the key is (@thm:pqcs-aborts). This is Fiat-Shamir with aborts.
- ML-DSA signs in this way over $R_q$ (@alg:pqcs-ml-dsa). The public key holds only the high bits $t_1$ of $t$, and hints let the verifier rebuild the high bits of $w$ (@prop:pqcs-rounding, @prop:pqcs-ml-dsa-correct). A signature takes about 4.25, 5.1 and 3.85 tries in the mean for the three sets. ML-DSA-44 has a public key of 1312 bytes and signatures of 2420 bytes.
- SLH-DSA rests on a hash function only. A hypertree of Merkle trees signs a FORS key, a few-time scheme chosen by the digest of the message (@def:pqcs-hypertree, @def:pqcs-fors, @alg:pqcs-fors). A signature has $(1 + k(1 + a) + h + d(2n + 3)) n$ bytes, from 7856 to 49856 (@prop:pqcs-slh-sizes).
- In December 2026 the hybrid exchange X25519MLKEM768 sends 1216 bytes one way and 1120 the other. FN-DSA from Falcon is in development as FIPS 206, and HQC from codes was selected in March 2025.
- Decoding a random linear code is a second hard problem. McEliece hides a Goppa code behind a random basis, and his scheme needs a transform of the kind of @def:pqcs-fo. A sample of LWE is a word of the code $C_A$ with a small error added, and a solution of SIS is a short word of the dual code.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R_q$ | the ring $\mathbb{Z}_q[X]/(X^n + 1)$, with $n$ a power of 2 and $q \ge 2$ | @sec:pqcs-module-lwe |
| $\psi$ | an element of order $2n$ in $\mathbb{Z}_q$ | @sec:pqcs-ntt |
| $\mathrm{NTT}(a)$ | the values of $a \in R_q$ at the roots $\psi, \psi^3, \dots, \psi^{2n-1}$ | @sec:pqcs-ntt |
| $\mathrm{BitRev}_L(i)$ | the number whose $L$ binary digits are those of $i$ in reverse order | @sec:pqcs-ntt |
| $B_\eta$ | the centred binomial law on $\{-\eta, \dots, \eta\}$, the law of a sum of $\eta$ differences of two uniform bits | @sec:pqcs-ml-kem |
| $\mathrm{Compress}_d(x)$ | the rounding of $x \in \mathbb{Z}_q$ to $d$ bits, $\lceil 2^d x/q \rfloor \bmod 2^d$ | @sec:pqcs-ml-kem |
| $\mathrm{Decompress}_d(y)$ | the map back from $d$ bits to $\mathbb{Z}_q$, $y \mapsto \lceil q y/2^d \rfloor$ | @sec:pqcs-ml-kem |
| $d_u$, $d_v$ | the numbers of bits of a coefficient of $u$ and of $v$ in a ciphertext of ML-KEM | @sec:pqcs-ml-kem |
| $\delta$ | the failure probability of an encryption scheme | @sec:pqcs-fo |
| $\mathrm{FO}[\mathrm{PKE}]$ | the key encapsulation mechanism that the transform makes from $\mathrm{PKE}$ | @sec:pqcs-fo |
| $\gamma$, $\beta$ | the bound of the nonce and the bound of the shift $c s$ in the rejection step of ML-DSA | @sec:pqcs-ml-dsa |
| $\gamma_1$ | the bound of the coefficients of the nonce $y$ of ML-DSA | @sec:pqcs-ml-dsa |
| $\gamma_2$ | half the step of the high bits of ML-DSA | @sec:pqcs-ml-dsa |
| $\mathrm{HighBits}(r)$ | the high part $r_1$ of $r \in \mathbb{Z}_q$ in $r = 2\gamma_2 r_1 + r_0$ modulo $q$ with $-\gamma_2 \le r_0 \le \gamma_2$, in ML-DSA | @sec:pqcs-ml-dsa |
| $\mathrm{len}$ | the number of chains of a one-time key of SLH-DSA, $2n + 3$ | @sec:pqcs-slh-dsa |
| $n$, $h$, $d$, $h'$, $a$, $k$ | the number of bytes of a hash value, the height of the hypertree, the number of layers, the height of one tree, the height of a FORS tree and the number of FORS trees of SLH-DSA | @sec:pqcs-slh-dsa |
