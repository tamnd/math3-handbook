---
title: Congruent numbers and Tunnell's theorem
---

Which whole numbers are the areas of right triangles with rational sides? The triangle 3, 4, 5 has area 6. The triangles of area 5 and 7 have fractions for sides, and @fig:cnum-opening draws all three to scale. No such triangle has area 1, 2 or 3.

::: figure fig:cnum-opening {fig=t4-cnum-opening width=0.95}
The right triangles with sides $3/2$, $20/3$, $41/6$ (area 5), $3$, $4$, $5$ (area 6) and $35/12$, $24/5$, $337/60$ (area 7), drawn to one scale. Under each triangle of area $n$ are the three squares $(c/2)^2 - n$, $(c/2)^2$, $(c/2)^2 + n$: the squares of $31/12$, $41/12$, $49/12$; of $1/2$, $5/2$, $7/2$; and of $113/120$, $337/120$, $463/120$.
:::

The question is older than a thousand years, and it has no complete refereed answer as of December 2026. This chapter turns it into a question about one elliptic curve, $y^2 = x^3 - n^2x$. A triangle of area $n$ is the same thing as a point of this curve with $y \neq 0$, and $n$ is congruent exactly when the rank is positive. The torsion of the curve is always the four points of order at most 2, so one triangle gives infinitely many.

Then the tools of the earlier chapters meet. Counting points over $\mathbb{F}_p$ shows that each curve is a twist of $y^2 = x^3 - x$. The root number predicts that every $n \equiv 5, 6, 7 \pmod 8$ is congruent. Tunnell's theorem turns the question into a count of integer points on two ellipsoids, and it settles $n = 17$, where the descent of Chapter 5 failed.

## Goals

After this chapter you can:

- pass between right triangles of area $n$ and points of $y^2 = x^3 - n^2x$, both ways, in exact arithmetic;
- prove that $n$ is congruent exactly when the curve has positive rank, and that its torsion has order 4;
- count the points of $y^2 = x^3 - n^2x$ over $\mathbb{F}_p$ from the count for $y^2 = x^3 - x$ and a Legendre symbol;
- compute Tunnell's counts for a given $n$, and use them to prove that $n$ is not congruent;
- say which results on congruent numbers are proved, which are proved under a conjecture, and which are open.

## Prerequisites

From T1, Chapter 9 you need [[congruent-number|congruent numbers]] (@sec:dio-descent), Fermat's right triangle theorem (@thm:dio-right-triangle) and the Pythagorean triples (@thm:dio-pythagorean). From T1 you also need the [[legendre-symbol|Legendre symbol]] (@def:qres-legendre) and Dirichlet's theorem on primes in progressions (@thm:cheb-dirichlet).

From Chapter 3 you need the Nagell-Lutz theorem (@thm:tors-nagell-lutz) and [[reduction-of-curve|reduction modulo $p$]] (@thm:tors-reduction-injective). From Chapter 4 you need the [[rank-of-elliptic-curve|rank]] (@def:mord-rank). From Chapter 5 you need the 2-descent of $y^2 = x^3 - n^2x$ (@sec:tdsc-examples) and the [[selmer-group|Selmer group]] (@sec:tdsc-selmer). From Chapter 6 you need the count of points of $y^2 = x^3 - x$ (@prop:ecff-x3-minus-x).

From A1 you need [[quadratic-form|quadratic forms]]. From N5, Chapter 12 you need the [[theta-function|theta function]] (@def:gz-theta), which Section 11.5 uses only to explain where Tunnell's counts come from.
