---
title: Notes
---

## History

Euler named primitive roots in a paper written in 1772 and printed in 1774 [@euler1774]. He studied the remainders of the powers $a^k$ modulo a prime $p$, and he showed that their number divides $p - 1$. He then claimed that for every prime there are units whose powers give all $p - 1$ remainders, and that there are $\varphi(p - 1)$ of them. His argument counted the roots of $x^d \equiv 1$, but it had a gap, and Legendre's later attempt had one too.

Gauss gave the first complete proofs in Section 3 of his *Disquisitiones Arithmeticae* of 1801 [@gauss1801]. He proved the existence of primitive roots modulo a prime by the count of @thm:ord-sum-phi, and he treated the powers of primes and the factor 2 as in @sec:ord-which-n. He introduced the word index and the rules of @prop:ord-index-rules, and he compared indices with logarithms. In Section 6 he used indices to compute the decimals of fractions, the subject of @sec:ord-decimals. Jacobi printed tables of indices for all primes below 1000 in his *Canon Arithmeticus* of 1839, and such tables were used for computation until computers replaced them.

Robert Carmichael introduced the function $\lambda_C$ in 1910 [@carmichael1910]. In the same note he showed that $a^{560} \equiv 1 \pmod{561}$ for every unit $a$, although $561 = 3 \cdot 11 \cdot 17$ is composite. Such numbers now carry his name, and Chapter 11 returns to them.

Whitfield Diffie and Martin Hellman published their exchange in 1976 [@diffie1976]. Their paper also proposed the idea of a public key, which RSA made real one year later. The method of baby steps and giant steps, @alg:ord-bsgs, was described by Daniel Shanks around 1971. It shows why the prime $p$ must be large: an index modulo $p$ costs about $\sqrt p$ steps with it.

Emil Artin stated his conjecture in a conversation with Helmut Hasse in 1927, with a guess for the proportion of primes. Computations later showed that the guess needs a correction for some values of $a$, and the corrected form is still a conjecture. Christopher Hooley proved it in 1967 under the generalized Riemann hypothesis [@hooley1967]. Without that hypothesis, Roger Heath-Brown proved in 1986 that at most two primes fail it [@heathbrown1986], on work of Rajiv Gupta and Ram Murty. But as of December 2026 no refereed proof shows for a single integer $a$ that it is a primitive root modulo infinitely many primes (@sec:ord-decimals).

## Where it goes

Chapter 3 uses a primitive root to prove Euler's criterion: a unit modulo $p$ is a square exactly when its index is even, the case $k = 2$ of @thm:ord-power-residue. Chapter 11 proves that $n$ is prime by finding a unit of order $n - 1$, as in @prop:ord-test, and studies the numbers of Carmichael. Chapter 12 uses orders to solve problems with powers. Outside this volume, A3 shows that the groups of @thm:ord-which-n are cyclic groups and that every finite abelian group is a product of cyclic ones. The functions on $(\mathbb{Z}/n\mathbb{Z})^{\times}$ built from indices lead to the characters that Dirichlet used to prove that every progression $a, a + n, a + 2n, \dots$ with $\gcd(a, n) = 1$ contains infinitely many primes.

## Other books

[@irelandrosen1990, Chapter 4] proves the structure of $(\mathbb{Z}/n\mathbb{Z})^{\times}$ for every $n$, with more algebra and fewer examples. [@nivenzuckerman1991, Section 2.8] treats primitive roots and power residues with many exercises. [@knuth1997, Section 3.2.1.2] uses $\lambda_C$ and primitive roots to choose the multiplier of a random number generator.
