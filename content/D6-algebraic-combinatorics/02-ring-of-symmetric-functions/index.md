---
title: Symmetric polynomials and the ring of symmetric functions
---

A polynomial in several variables is symmetric if it does not change when we exchange the variables. Such polynomials hold the coefficients of each polynomial in one variable, written in terms of its roots. This chapter builds one ring for all numbers of variables at once, the ring $\Lambda$ of symmetric functions. It finds four bases of it, an involution and two ways to turn its elements into series in one variable. Then it adds a third operation, the plethysm. The tableaux of Chapter 1 return in Chapter 4, where they give the most important basis of all.

::: figure fig:symf-roots {fig=d6-symf-roots width=0.8}
Left: the roots $a$, $b$, $c$ of $x^3 - x - 1$ and the powers of $b$ and $c$ up to the tenth. They turn around $0$ and come closer to it at each step. Right: the integers $p_k = a^k + b^k + c^k$ (dots) and the real numbers $a^k$ (bars) for $k = 1, \dots, 10$.
:::

## Goals

After this chapter you can:

- write a symmetric polynomial in the elementary symmetric polynomials, and explain why the coefficients are integers;
- move between the bases $m_\lambda$, $e_\lambda$, $h_\lambda$ and $p_\lambda$, and say over which ring each change of basis works;
- use the involution $\omega$, the identities of Newton and the numbers $z_\lambda$ in computations;
- compute the principal and the exponential specialization of a symmetric function;
- compute a plethysm $f[g]$, and say when it is the same as putting monomials in place of the variables.

## Prerequisites

You need [[integer-partition|partitions]], their [[conjugate-partition|conjugates]] (@def:integer-partition, @def:conjugate-partition) and [[formal-power-series|formal power series]] (@def:formal-power-series) from D1. From A8 you need the [[dominance-order|dominance order]] (@def:symr-dominance), from D2 [[sign-reversing-involution|sign-reversing involutions]] (@thm:invol-signed-sum), [[gaussian-binomial|Gaussian binomial coefficients]] and the [[cycle-index|cycle index]] (@def:pol-cycle-index). From A3 and A4 you need the [[symmetric-group|symmetric group]] and [[ring-homomorphism|ring homomorphisms]]. Chapter 1 gives the language of partitions. This chapter proves all the facts on symmetric polynomials that it uses, so you need no Galois theory.
