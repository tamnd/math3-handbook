---
title: "Sturm-Liouville theory and oscillation"
---

A string with fixed ends is heavier at one end than at the other. Its modes of vibration are no longer the sine curves of Chapter 7, and there is in general no formula for them. Still, @fig:strm-opening shows that they look like the sine curves: the first mode has no zero inside the interval, the second has one, the third two and the fourth three. The zeros move toward the heavy end, but their number does not change. This chapter proves that this count holds for every equation of the form $-(p y')' + q y = \lambda w y$ with separated conditions, and it finds the eigenvalues without solving the equation.

::: figure fig:strm-opening {fig=n4-strm-opening width=1.0}
The first four modes of a string on $[0, 1]$ with fixed ends and the density $w(t) = 1/(1 + t)^2$, the eigenfunctions of $-y'' = \lambda w y$ with $y(0) = y(1) = 0$, each scaled to the largest value $1$. The $k$-th mode is $\sqrt{1 + t} \, \sin\big( k\pi \ln(1 + t) / \ln 2 \big)$ and has $k - 1$ zeros inside the interval, at the points $2^{j/k} - 1$ (dots). The heavier left end pulls the zeros to the left.
:::

Chapter 7 treated $-y'' = \lambda y$, where the eigenfunctions are $\sin n\pi t$ and every question has an explicit answer. Here the coefficients $p$, $q$ and the weight $w$ are functions. The tools are those of Charles Sturm and Joseph Liouville from 1836. Lagrange's identity makes the problem symmetric for an inner product with the weight $w$, so the eigenvalues are real and the eigenfunctions are orthogonal. Sturm's theorems compare the zeros of solutions of two equations without solving either. The Prüfer angle writes a solution in polar form and turns the count of zeros into the growth of one angle, which increases with $\lambda$. From the angle we get all eigenvalues at once: an increasing sequence $\lambda_1 < \lambda_2 < \cdots$ that tends to infinity, with $k - 1$ zeros for the $k$-th eigenfunction. The Green's function of Chapter 7 then gives a compact symmetric operator, and its eigenfunctions are complete: each continuous function has an expansion in them. The smallest eigenvalue is the minimum of a Rayleigh quotient, as for a symmetric matrix in A1.

## Goals

After this chapter you can:

- write a linear equation of second order in Sturm-Liouville form and state when the problem is regular;
- prove Lagrange's identity, and deduce that the eigenvalues are real and simple and that the eigenfunctions are orthogonal with the weight $w$;
- prove Sturm's separation and comparison theorems and use them to bound the distance between zeros;
- derive the equation of the Prüfer angle, prove that the angle increases with $\lambda$, and prove the oscillation theorem with it;
- compute eigenvalues by shooting on the Prüfer angle, and estimate them by Weyl's law;
- expand a function in eigenfunctions, with convergence in the mean and, for smooth functions, uniform convergence;
- bound the first eigenvalue from above and below with the Rayleigh quotient.

## Prerequisites

From Chapter 7 you need the Green's function (@thm:bvp-green), its symmetry (@prop:bvp-green-symmetric) and the eigenvalues of $-y'' = \lambda y$ (@prop:bvp-dirichlet-eigen). From Chapter 5 you need the Wronskian (@def:lvar-wronskian) and Abel's formula (@thm:lvar-abel), and from Chapter 4 the derivative of a solution in a parameter (@thm:dep-differentiable). From N3 you need that integral operators are compact (@thm:asc-integral-operator). From A1 you need the spectral theorem for symmetric matrices (@thm:spectral-real) and the Rayleigh quotient (@thm:rayleigh).
