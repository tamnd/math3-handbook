---
title: "Link: elliptic curves"
---

This section is for the readers of T4, the volume on elliptic curves. The later chapters do not depend on it. The class number formula has a famous relative there, which nobody has proved in general.

## The same shape for a curve {#sec:dzet-link-curves link=T4}

An elliptic curve $E$ over $\mathbb{Q}$ is given by an equation $y^2 = x^3 + ax + b$, and its rational points form a finitely generated abelian group. The numbers of its points modulo the primes $p$ go into an Euler product $L(E, s)$, as the splitting of $p$ goes into $\zeta_K(s)$. Here the interesting point is $s = 1$.

Birch and Swinnerton-Dyer compared the counts modulo $p$ with the rank of the group, for many curves on a computer. They conjectured that $L(E, s)$ has at $s = 1$ a zero whose order is the rank [@birch1965]. The full conjecture also gives the leading coefficient [@silverman2009]. Its terms stand beside those of @eq:dzet-at-zero:

| number field $K$ | elliptic curve $E$ |
| --- | --- |
| $\zeta_K(s)$ at $s = 0$ | $L(E, s)$ at $s = 1$ |
| the group of units $\mathcal{O}_K^\times$ | the group of rational points $E(\mathbb{Q})$ |
| order of the zero: the rank $r_1 + r_2 - 1$ | order of the zero: the rank of $E(\mathbb{Q})$ |
| the regulator $R_K$ | a regulator, from heights of points |
| the class number $h_K$ | the order of a group that is conjectured to be finite |
| division by $w_K$, the number of units of finite order | division by the square of the number of points of finite order |

On the side of the curve there are two more factors, the length of a period and one integer for each of finitely many primes.

For the number field each line is a theorem. For the curve even the finiteness in the fifth line has no refereed proof in general, as of December 2026. A preprint of OpenAI, dated December 19, 2026, claims it for every elliptic curve over a number field [@openai2026dd]. It is not refereed at the time of writing, and this chapter does not use it.
