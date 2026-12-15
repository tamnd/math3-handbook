---
title: The remainder theorem and the factor theorem
---

Divide the polynomial
$$ p(x) = x^3 - 4x^2 + x + 6 $$
by $x$, by $x - 1$ and by $x - 4$. Long division or synthetic division of Chapter 7 gives the remainders 6, 4 and 10. Now compute the values of $p$ at 0, 1 and 4:
$$ p(0) = 6, \qquad p(1) = 1 - 4 + 1 + 6 = 4, \qquad p(4) = 64 - 64 + 4 + 6 = 10. $$
These are the same numbers. In @fig:rft-opening each remainder is a height on the graph of $p$. At $-1$, 2 and 3 the height is 0, and there the division leaves nothing: $x + 1$, $x - 2$ and $x - 3$ are factors of $p$.

::: figure fig:rft-opening {fig=s17-rft-opening width=1}
The graph of $y = x^3 - 4x^2 + x + 6$. The remainder of a division by $x - a$ is the height of the graph over $a$: 6 over 0, 4 over 1 and 10 over 4. Over the roots $-1$, 2 and 3 the height is 0, and the division leaves no remainder.
:::

This is not a coincidence. In this chapter we prove that the remainder of $p$ by $x - a$ is always $p(a)$. With this fact we can find a remainder without a division. For example, the remainder of $x^{100} - 2x^{51} + 3$ by $x - 1$ is $1 - 2 + 3 = 2$. From the same fact we get the factor theorem: $x - a$ is a factor of $p$ exactly when $a$ is a root. Then we prove that a polynomial of degree $n$ has at most $n$ roots, and that two polynomials which agree at enough numbers are equal. At the end we find the polynomial of the least degree through given points.

::: note {for=teachers}
The chapter turns the division theorem of Chapter 7 into facts about roots and values. The main results are the remainder theorem (@thm:rft-remainder), the factor theorem (@thm:rft-factor) and the bound on the number of roots (@thm:rft-at-most-n). Section 4 proves the identity theorem (@thm:rft-identity), which S15, Chapter 3 stated without a general proof. Section 5 constructs the interpolating polynomial in the form of Lagrange. The usual errors are the sign of $a$ in $x - a$ (@pit:rft-sign, @pit:rft-root-sign) and the belief that a pattern of values fixes the next value (@pit:rft-next-term).
:::

## Goals

After this chapter you can:

1. find the remainder of a polynomial by $x - a$ or by $ax - b$ without a division, and use it to find unknown coefficients;
2. state and prove the factor theorem, and use it to factor polynomials when you know some roots;
3. prove that a polynomial of degree $n$ has at most $n$ roots, and that a horizontal line meets its graph at most $n$ times;
4. prove that two polynomials of degree at most $n$ which agree at $n + 1$ numbers have the same coefficients, and find unknown coefficients by a comparison;
5. find the polynomial of the least degree through given points, and explain why a list of values does not fix the next value.

## What you need

You need the [[polynomial|polynomials]] of S15, Chapter 3, with the [[polynomial-degree|degree]] and the [[leading-coefficient|leading coefficient]]. The proofs use two facts from there: the degree of a sum (@prop:poly-degree-sum) and the degree of a product (@prop:poly-degree-product). You need the [[root-of-polynomial|roots]] of a polynomial and the zero-product property of S15, Chapter 6 (@thm:zp-zero-product). From Chapter 7 you need the division theorem (@thm:pdiv-division) and synthetic division (@thm:pdiv-synthetic).
