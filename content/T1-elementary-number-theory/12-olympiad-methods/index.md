---
title: Methods for olympiad problems
---

Problem 6 of the olympiad of 1988 asks this: if $a$ and $b$ are positive integers and $ab + 1$ divides $a^2 + b^2$, show that the quotient is a square [@imo1988]. Try $(a, b) = (30, 8)$. Then $a^2 + b^2 = 964 = 4 \cdot 241$ and $ab + 1 = 241$, so the quotient is $k = 4$. Fix $b = 8$ and read $a^2 - 32a + (64 - 4) = 0$ as a quadratic in $a$. Its roots add up to 32, so $a = 2$ is the other root, and $(2, 8)$ gives the same quotient. Now fix $a = 2$: the roots of $b^2 - 8b + 0 = 0$ are $8$ and $0$. The pair $(2, 0)$ gives $k = 2^2 + 0^2 = 4$, a square. @fig:oly-opening draws the jumps.

::: figure fig:oly-opening {fig=t1-oly-opening width=0.55}
The pairs with $(a^2 + b^2)/(ab + 1) = 4$ lie on the curve $a^2 - 4ab + b^2 = 4$. Each arrow replaces one entry by the other root of the quadratic in that entry. From $(30, 8)$ the jumps lead to $(2, 8)$ and to $(2, 0)$, and from $(8, 30)$ to $(8, 2)$ and to $(0, 2)$. At the end one entry is 0, and the quotient is the square of the other.
:::

This chapter collects the tools that olympiad problems in number theory use again and again. Most of them sharpen results of the earlier chapters. Orders control the prime factors of $a^n - 1$. The lifting the exponent lemma gives the exact power of $p$ in $a^n - b^n$. Vieta jumping runs a descent on a quadratic equation. Zsigmondy's theorem gives a new prime factor of $a^n - b^n$ for each $n$. A good modulus rules out an equation in one line. The last section solves nine problems of the International Mathematical Olympiad with these tools.

## Goals

After this chapter you can:

- use the order of $a$ modulo $p$ to find the prime factors of $a^n \pm 1$;
- compute $v_p(a^n - b^n)$ by the lifting the exponent lemma, also for $p = 2$;
- solve quadratic Diophantine problems by Vieta jumping, and generate the Markov triples;
- state Zsigmondy's theorem, prove it for $a^n - 1$ with $a \geq 3$, and use it;
- choose a modulus for an equation with $k$th powers;
- find the methods that a new problem needs.

## Prerequisites

From F1 you need Fermat's theorem (@thm:fermat-little). From this volume you need the order of a unit (@def:ord-order, @prop:ord-divides), Carmichael's function (@def:ord-carmichael), the principle of descent (@prop:dio-descent), the $p$-adic valuation (@def:cheb-valuation) and the cyclotomic polynomials with their prime divisors (@def:cheb-cyclotomic, @prop:cheb-cyclotomic-divisors).
