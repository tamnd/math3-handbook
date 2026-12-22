---
title: "Link: algebraic integers in group theory"
---

A8 needs integral elements over $\mathbb{Z}$ to prove that the degree of an irreducible character divides the order of the group. It builds them by hand, for complex numbers only. A reader who knows A8 can read its Chapter 7 in the language of this chapter. The later chapters do not depend on this section.

## Algebraic integers as integral elements {#sec:intx-link-a8-integers link=A8}

An [[algebraic-integer|algebraic integer]] (@def:bpq-algebraic-integer) is a complex number that is integral over $\mathbb{Z}$, in the sense of @def:intx-integral for $\mathbb{Z} \subseteq \mathbb{C}$. The results of A8 Section 7.2 are cases of this chapter.

- The module test @prop:bpq-module-criterion is @thm:intx-integral-criteria for $A = \mathbb{Z}$. A8 proves it with the fact that a submodule of $\mathbb{Z}^r$ is free, since $\mathbb{Z}$ is a principal ideal domain. The determinant trick needs no such fact, so it works over every ring.
- That algebraic integers form a ring (@thm:bpq-ring) is part 3 of @prop:intx-tower. The ring is the integral closure of $\mathbb{Z}$ in $\mathbb{C}$.
- Part 1 of @prop:bpq-rational is @lem:intx-minpoly for $A = \mathbb{Z}$, which is integrally closed by @prop:intx-ufd-normal. Part 2 says that $\mathbb{Z}$ is integrally closed. A8 proves both by Gauss's lemma, and this chapter by unique factorization.

The values of the central characters (@prop:bpq-central-integral) are integral for the reason of part 1 of @prop:intx-tower. The $\mathbb{Z}$-span $M$ of the numbers $\omega_\chi(E)$ is a ring, since the class sums multiply with integer structure constants. It is a finite $\mathbb{Z}$-algebra, so all its elements are integral. The proof that degrees divide the order (@thm:bpq-degree-divides) then ends with one line of this chapter. The number $|G|/\chi(1)$ is rational and integral over $\mathbb{Z}$, so it lies in $\mathbb{Z}$, which is integrally closed.

A8 found the value $2 + 2\sqrt 5$ of a central character of $A_5$, a root of $x^2 - 4x - 16$. In the language of @prop:intx-quadratic it lies in $\mathbb{Q}(\sqrt 5)$ with trace $4$ and norm $-16$, and it is $4\varphi$ with $\varphi = (1 + \sqrt 5)/2$. So it lies in $\mathbb{Z}[\varphi]$, the integral closure of $\mathbb{Z}$ in $\mathbb{Q}(\sqrt 5)$, as $5 \equiv 1 \pmod 4$. The program @alg:intx-quadratic returns $t = 4$ and $n = -16$ for it.
