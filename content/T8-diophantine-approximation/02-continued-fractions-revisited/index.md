---
title: Continued fractions revisited
---

Can we read from the partial quotients of a number how well fractions approximate it? In @fig:dcfr-tails two numbers have the same partial quotients from some place on. Their first partial quotients differ, but their best fractions have the same quality in the long run.

::: figure fig:dcfr-tails {fig=t8-dcfr-tails width=0.8}
The partial quotients of $\sqrt2$ and of $\frac{3+\sqrt2}{7}$. After a shift by three places the two lists agree.
:::

T1 found the best fractions. This chapter measures them, first with a constant and then with an exponent, and it finds all partial quotients of $e$ with small integrals.

## Goals

After this chapter you can:

- decide with integer matrices whether two numbers have the same tail;
- compute the approximation constant of a quadratic number from its period;
- find the two smallest constants in the Lagrange spectrum, and list Markov numbers with a tree;
- prove the continued fraction of $e$ with integrals;
- compute the irrationality exponent of a number from its partial quotients;
- find the arcs between the first multiples of a number on a circle.

## Prerequisites

You need Chapter 7 of T1, with its letters: $a_n$ for the [[partial-quotient|partial quotients]], $p_n/q_n$ for the [[cf-convergent|convergents]] and $x_n$ for the complete quotients. We use the exact error (@thm:cfr-error), the best approximations (@thm:cfr-best-approximation) and Legendre's criterion (@thm:cfr-legendre-criterion). From Chapter 8 of T1 you need Pell's equation, and from N3 lower and upper limits. Chapter 1 of this volume is not needed.
