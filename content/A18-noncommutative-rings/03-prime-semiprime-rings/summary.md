---
title: Summary
---

- A prime of a ring $R$ is an ideal $P \neq R$ with $IJ \subseteq P$ only if $I \subseteq P$ or $J \subseteq P$. Equivalently, $aRb \subseteq P$ forces $a \in P$ or $b \in P$ (@prop:prsr-elements). For commutative rings this is the old definition.
- Domains, simple rings and the rings $M_n(R)$ with $R$ prime are prime rings (@prop:prsr-first-examples). The primes of $M_n(\mathbb{Z})$ are $0$ and the $M_n(p\mathbb{Z})$, and the triangular ring over $\mathbb{Z}$ has two copies of the primes of $\mathbb{Z}$.
- An m-system is a set $S$ such that $aRb$ meets $S$ for all $a, b \in S$. An ideal that avoids a nonempty m-system lies in a prime that avoids it (@lem:prsr-avoid).
- The prime radical $\operatorname{Nil}_*(R)$ is the intersection of the primes. It is nil, it is the least ideal with a semiprime quotient, and $R$ is semiprime exactly when $R$ has no nonzero nilpotent ideal (@thm:prsr-prime-radical, @prop:prsr-semiprime).
- A left Noetherian ring has finitely many minimal primes, some product of them is $0$, and its prime radical is nilpotent (@thm:prsr-minimal-primes).
- Levitzki: in a left Noetherian ring every nil one-sided ideal is nilpotent (@thm:prsr-levitzki). Utumi's proof takes $b \neq 0$ with $\ell(b)$ maximal in a nil right ideal and shows $bRb = 0$ (@lem:prsr-utumi).
- $\operatorname{Nil}_*(R) \subseteq \operatorname{Nil}^*(R) \subseteq J(R)$. For left Artinian rings the three are equal (@prop:prsr-artinian). The ring of words of @ex:prsr-ruler and the ring $\mathbb{Z}_{(p)}$ make the two steps strict.
- $\operatorname{Nil}_*(M_n(R)) = M_n(\operatorname{Nil}_*(R))$ and $\operatorname{Nil}_*(R[t]) = \operatorname{Nil}_*(R)[t]$, and $R[t]$ is prime when $R$ is (@prop:prsr-matrices, @prop:prsr-polynomials).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Nil}_*(R)$ | the prime radical, the intersection of the prime ideals of $R$ | @sec:prsr-prime-radical |
| $\ell(X)$ | the left annihilator of a subset $X$ of $R$, the set of $r$ with $rx = 0$ for all $x \in X$ | @sec:prsr-levitzki |
| $\operatorname{Nil}^*(R)$ | the upper nilradical, the sum of the nil ideals of $R$ | @sec:prsr-artinian |
