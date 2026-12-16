---
title: Certificates for primes
---

## Link: certificates for primes {#sec:npc-pratt-link link=T1}

This section links the chapter to T1, and the rest of the book does not depend on it. The composites are in NP, with a divisor as certificate, so the primes are in coNP. V. R. Pratt showed in 1975 that the primes are also in NP [@pratt1975]. His certificate uses a [[primitive-root|primitive root]] (@def:ord-primitive-root) and Lucas's test (@thm:prt-lucas): if $a^{p-1} \equiv 1 \pmod p$ and $a^{(p-1)/q} \not\equiv 1 \pmod p$ for every prime $q \mid p - 1$, then $p$ is prime.

The test needs the prime factors $q$ of $p - 1$, and a verifier cannot trust that they are prime. So the certificate also proves that each $q$ is prime, in the same way. A Pratt certificate for an odd prime $p$ consists of

- a number $a$ with $1 < a < p$, a primitive root modulo $p$;
- the factorization $p - 1 = q_1^{e_1} \cdots q_r^{e_r}$;
- a Pratt certificate for each odd $q_i$.

The prime 2 needs no certificate. The verifier checks the factorization by multiplication, checks the congruences of Lucas's test by fast exponentiation, and calls itself on the certificates of the $q_i$. For example, $97 - 1 = 2^5 \cdot 3$ and $a = 5$ works: $5^{48} \equiv -1$ and $5^{32} \equiv 35 \pmod{97}$, and neither is 1. For $q = 3$ the certificate is $a = 2$, with $3 - 1 = 2$ and $2^1 \not\equiv 1 \pmod 3$.

Each prime $p$ has such a certificate, since each prime has a primitive root (@thm:ord-primitive-p). The certificate is short. Let $C(p)$ be the number of odd primes in the certificate of $p$, with $p$ itself. Then $C(3) = 1 \le \log_2 3$. If $C(q) \le \log_2 q$ for the odd primes $q_i$ below $p$, then, since $q_1 \cdots q_r \le (p - 1)/2$ over the odd $q_i$,
$$
C(p) \le 1 + \sum_i \log_2 q_i \le 1 + \log_2 \frac{p - 1}{2} < \log_2 p .
$$
Each node $q$ holds $a$, the primes $q_i$ and their exponents, $O(\log q)$ bits in all. So the certificate has $O((\log p)^2)$ bits, and the verifier makes $O(\log p)$ exponentiations at each node, in time polynomial in $\log p$. So the primes are in $\mathrm{NP} \cap \mathrm{coNP}$. The result of @sec:npc-conp that they are in P came almost 30 years later [@agrawal2004]. Mathlib proves Lucas's test as `lucas_primality`.
