---
title: RSA
---

Two people who never met want to share a secret, and every message between them passes over an open line. All the ciphers of Chapters 1 to 4 begin with a key that both sides already have. Where does that first key come from? In 1976 Diffie and Hellman proposed an answer: split the key in two parts [@diffie1976]. One part locks and the other part unlocks. The lock can be given to everybody, and only its owner can open it. A year later Rivest, Shamir and Adleman found such a lock in the integers [@rivest1978]. Raise a number to a power $e$ modulo $N = pq$, and only the person who knows $p$ and $q$ can undo the power.

::: figure fig:rsac-hybrid {fig=c9-rsac-hybrid width=0.9}
How a message travels under a public key. The sender draws a fresh key $k$ for a symmetric cipher and locks it with the public key $pk$ of the receiver. The message goes under $k$. The receiver opens the first part with the secret key $sk$, and then the second part with $k$. @sec:rsac-hybrid proves that this pair is as secure as its two parts.
:::

Public-key operations are slow, so the lock holds only a short key, and a symmetric cipher of Chapter 3 carries the message, as @fig:rsac-hybrid shows.

F1 shows that the lock works: decryption gives the message back. This chapter asks whether the lock is secure, and what "secure" means here. The answer has two parts. First, a definition: the games of Chapter 3, played with a public key. Second, an assumption: the power map is hard to invert without the factors. The plain power map, called textbook RSA, does not satisfy the definition. Three constructions in the chapter come with a proof. The hybrid scheme is as secure as its two parts. A mechanism that hashes a random point under the RSA power is secure when the RSA problem is hard. The Goldwasser-Micali scheme is secure when squares are hard to recognize. We show this with attacks on toy numbers, and each attack shows why a definition or a parameter is needed.

All examples of the chapter use one running key. The modulus is $N = 1019 \cdot 1013 = 1032247$, and the key and its message come back in every section. The numbers are small, so that you can check each step by hand or with a few lines of code. Real moduli have at least 2048 bits.

## Goals

After this chapter you can:

- define a public-key encryption scheme and its security under chosen plaintexts and chosen ciphertexts, and prove that one challenge message is enough;
- build a hybrid scheme from a key encapsulation mechanism and a symmetric cipher, and prove its security from that of the two parts;
- state the RSA problem, and compute the factors of $N$ from a pair of exponents $e$ and $d$;
- explain why textbook RSA is not secure, and recover a message that is sent to three users with $e = 3$;
- find a small secret exponent from the continued fraction of $e/N$, and prove that the method works;
- prove that RSA with a random oracle gives a key encapsulation mechanism that is secure under chosen ciphertexts, and state OAEP and its result;
- prove that squaring modulo $N$ is as hard to invert as factoring $N$, and prove the security of the Goldwasser-Micali scheme;
- factor a small number with the quadratic sieve, and find a factor of $N$ from the order of a unit.

## Prerequisites

From F1 you need [[rsa|RSA]] and its proof of correctness (@prop:pc-rsa-correct), [[euler-phi|Euler's function]] and the [[chinese-remainder-theorem|Chinese remainder theorem]]. From T1 you need the Chinese remainder map (@thm:zn-crt-map), [[modular-exponentiation|fast powers]] modulo $N$ (@alg:zn-power-mod), the order of a unit and [[carmichael-function|Carmichael's function]] $\lambda_C(N)$ (@def:ord-order, @def:ord-carmichael), the [[quadratic-residue|quadratic residues]] modulo $N$ (@prop:qres-mod-n-count) and the [[jacobi-symbol|Jacobi symbol]] (@def:rcp-jacobi). You also need [[cf-convergent|convergents]] of continued fractions (@def:cfr-convergent, @thm:cfr-recurrence), and [[smooth-number|smooth numbers]] with the factoring methods of T1 (@alg:prt-pollard-rho). From Chapter 1 of this volume you need [[security-game|security games]] (@def:secd-game), the [[adversary-advantage|advantage]] (@def:secd-advantage, @prop:secd-two-forms), [[negligible-function|negligible functions]] (@def:secd-negligible) and [[security-reduction|reductions]] (@def:secd-reduction). From Chapter 3 you need security under chosen plaintexts and under chosen ciphertexts for a symmetric cipher. From Chapter 4 you need the [[random-oracle-model|random oracle model]] (@def:hmsg-random-oracle), for @sec:rsac-padding only.
