---
title: Summary
---

- Two ideals $I$ and $J$ of a commutative ring are coprime when $I + J = R$, that is, when $a + b = 1$ for some $a \in I$ and $b \in J$ (@def:rcrt-coprime). In $\mathbb{Z}$ this is $\gcd(m, n) = 1$, and in $F[x]$ it means no common factor. In $\mathbb{Z}[x]$ the elements $2$ and $x$ have gcd $1$, but $(2)$ and $(x)$ are not coprime.
- Different maximal ideals are coprime, and an ideal coprime to each of $J_1, \dots, J_k$ is coprime to their product (@lem:rcrt-coprime-product). For pairwise coprime ideals the product equals the intersection (@prop:rcrt-product-inter).
- The Chinese remainder theorem: for pairwise coprime ideals, $R/(I_1 \cdots I_k) \cong R/I_1 \times \dots \times R/I_k$ (@thm:rcrt-crt). The proof builds elements $e_i$ that are $1$ modulo $I_i$ and $0$ modulo the other ideals. Their classes are idempotents with $e_i e_j = 0$ and sum $1$. Without coprime ideals the theorem fails: $\mathbb{Z}/4 \not\cong \mathbb{Z}/2 \times \mathbb{Z}/2$.
- For $R = \mathbb{Z}$ the theorem is the Chinese remainder theorem of F1, as an isomorphism of rings (@cor:rcrt-f1). The elements $e_i = u_i M/m_i$ solve every system with the same moduli (@alg:rcrt-integers). For the moduli $3$, $5$, $7$ they are $70$, $21$ and $15$.
- In a product of rings, units, ideals and idempotents are tuples of units, ideals and idempotents of the factors (@def:rcrt-product-ring, @prop:rcrt-units-product). An idempotent $e \neq 0, 1$ splits a ring as $R \cong R/(1 - e) \times R/(e)$ (@prop:rcrt-idempotent-split). A domain has no such idempotent.
- For $F[x]$ and the ideals $(x - a_i)$ the theorem is Lagrange interpolation, and the $e_i$ are the Lagrange basis polynomials (@thm:rcrt-interpolation, @alg:rcrt-polynomials). The ideals $(x - a_i)^{m_i}$ give Hermite interpolation, with prescribed values of the derivatives (@cor:rcrt-hermite).
- A computation in $\mathbb{Z}$ can run modulo several primes and be rebuilt at the end, when the result lies between $0$ and $M$, or between $-M/2$ and $M/2$. The reconstruction costs a multiple of $k^2$ word operations for $k$ primes, and Garner's method rebuilds the number digit by digit.
- With $n = p_1^{k_1} \cdots p_r^{k_r}$, $(\mathbb{Z}/n)^\times$ is the product of the groups $(\mathbb{Z}/p_i^{k_i})^\times$, which gives the formula for $\varphi(n)$. $\mathbb{Z}/n$ has $2^r$ idempotents (@prop:rcrt-idempotents-zn). For odd $n$ it has $2^r$ square roots of $1$, and the powers of $2$ add a factor $1$, $2$ or $4$ (@prop:rcrt-square-roots).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I + J = R$ | the ideals $I$ and $J$ are coprime | @sec:rcrt-coprime |
| $R_1 \times \dots \times R_k$ | the product of the rings $R_1, \dots, R_k$, with the operations in each place | @sec:rcrt-products |
| $e_i$ | the element that is $1$ modulo $I_i$ and $0$ modulo the other ideals | @sec:rcrt-theorem |
| $R^\times$ | the group of units of a ring $R$ | @sec:rcrt-products |
| $l_i$ | the Lagrange basis polynomial of the node $a_i$ | @sec:rcrt-interpolation |
