---
title: Summary
---

- Every class of $\operatorname{Cl}(K)$ contains an ideal of $\mathcal{O}_K$ of norm at most the Minkowski bound $M_K$. So the class group is finite, and its order $h_K$ is the class number (@thm:fcls-finite).
- To find a small ideal in a class $c$, take a small element $\alpha$ of an ideal $\mathfrak{a}$ of the class $c^{-1}$. The ideal $\mathfrak{c}$ with $(\alpha) = \mathfrak{a}\mathfrak{c}$ is in $c$.
- The classes of the primes of norm at most $M_K$ generate the class group, and each element of $K^\times$ whose ideal is a product of these primes gives a relation (@prop:fcls-generators).
- A computation by hand has two halves. Elements of small norm give relations, and a norm equation without solutions shows that an ideal is not principal (@sec:fcls-by-hand).
- The Smith form of a matrix of relations gives a group that maps onto $\operatorname{Cl}(K)$. A search proves only an upper bound for $h_K$. The answer is right when no element of prime order in the group gives a principal ideal (@prop:fcls-search).
- In a real quadratic field a unit $\varepsilon > 1$ bounds the size of a generator, so a finite test decides whether an ideal is principal (@lem:fcls-real-generator).
- Let $d > 1$ be squarefree, $d \not\equiv 3 \pmod 4$ and $3 \nmid h_K$ for $K = \mathbb{Q}(\sqrt{-d})$. Then $x^2 + d = y^3$ has integer solutions only for $d = 3a^2 \pm 1$, namely $y = a^2 + d$ and $x = \pm a(a^2 - 3d)$ (@thm:fcls-cubes).
- If the classes of the primes in $S$ generate $\operatorname{Cl}(K)$, then the ring of S-integers $\mathcal{O}_{K,S}$ is a principal ideal domain (@prop:fcls-s-integers).
- All ideals of $K$ become principal in one extension of degree at most $h_K$ (@cor:fcls-all-principal).
- Hurwitz's lemma is a weak division with remainder: some multiple $ta$ with $1 \leq t \leq T$ has a small remainder modulo $b$. It gives a second proof of the finiteness, without volumes (@lem:fcls-hurwitz, @prop:fcls-divisors).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M_K$ | the Minkowski bound of $K$ (Chapter 5) | @sec:fcls-finite |
| $h_K$ | the class number of $K$, the order of $\operatorname{Cl}(K)$ | @sec:fcls-finite |
| $\mathfrak{p}_p$, $\mathfrak{p}_p'$ | the primes over the prime number $p$ in a computation | @sec:fcls-by-hand |
| $\Lambda$ | the group of all relations among the chosen generators | @sec:fcls-machine |
| $S$ | a finite set of nonzero primes of $K$ | @sec:fcls-s-integers |
| $\mathcal{O}_{K,S}$ | the ring of S-integers of $K$ | @sec:fcls-s-integers |
| $T$ | the number of multiples in Hurwitz's lemma | @sec:fcls-second-proof |
