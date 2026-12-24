---
title: Summary
---

- The order $\operatorname{ord}_n(a)$ of a unit is the least $k \geq 1$ with $a^k \equiv 1 \pmod n$. Then $a^m \equiv 1$ exactly when $\operatorname{ord}_n(a) \mid m$, so the order divides $\varphi(n)$ (@prop:ord-divides), and $a^j$ has order $\operatorname{ord}_n(a)/\gcd(j, \operatorname{ord}_n(a))$ (@prop:ord-order-of-power).
- Modulo a prime $p$, each $d \mid p - 1$ is the order of exactly $\varphi(d)$ units (@prop:ord-count-of-order-d), because $\sum_{d \mid n} \varphi(d) = n$ (@thm:ord-sum-phi) and $x^d \equiv 1$ has at most $d$ roots.
- A primitive root modulo $n$ is a unit of order $\varphi(n)$. Every prime has $\varphi(p - 1)$ of them (@thm:ord-primitive-p). A unit $g$ is one exactly when $g^{(p-1)/q} \not\equiv 1$ for each prime $q \mid p - 1$ (@prop:ord-test), and @alg:ord-primitive-root finds the least one.
- Primitive roots exist modulo $n$ exactly when $n$ is 2, 4, $p^k$ or $2p^k$ with $p$ an odd prime (@thm:ord-which-n). A root modulo $p$ lifts to $p^2$ in all but rare cases, and then to every $p^k$ (@prop:ord-lift-prime-power). Modulo $2^k$ with $k \geq 3$, every unit is $\pm 5^j$ (@prop:ord-two-power).
- The index $\operatorname{ind}_g(a)$ turns products into sums modulo $p - 1$ (@prop:ord-index-rules). With it, $x^k \equiv a$ is solvable exactly when $a^{(p-1)/d} \equiv 1$ with $d = \gcd(k, p - 1)$, and then it has $d$ solutions (@thm:ord-power-residue). Baby steps and giant steps find an index in about $\sqrt p$ steps (@alg:ord-bsgs), and the Diffie-Hellman exchange rests on the cost of indices.
- The Carmichael function $\lambda_C(n)$ is the largest order of a unit, the least common multiple of the values on the prime powers of $n$ (@prop:ord-carmichael-formula). It divides $\varphi(n)$, and $a^{\lambda_C(n)} \equiv 1$ for every unit.
- For $\gcd(n, 10) = 1$, the decimal period of $1/n$ is $\operatorname{ord}_n(10)$ (@prop:ord-decimal-period). Artin's conjecture says that every $a$ other than $-1$ and the squares is a primitive root modulo infinitely many primes; no refereed proof is known as of December 2026.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{ord}_n(a)$ | the order of a unit modulo $n$, the least $k$ with $a^k = 1$ | @sec:ord-order |
| $\operatorname{ind}_g(a)$ | the index of a unit to the base of a primitive root, its discrete logarithm | @sec:ord-indices |
| $\lambda_C(n)$ | the Carmichael function, the largest order of a unit modulo $n$ | @sec:ord-carmichael |
