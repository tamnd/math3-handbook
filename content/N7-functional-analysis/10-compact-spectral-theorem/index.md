---
title: "The spectral theorem for compact self-adjoint operators"
---

A symmetric matrix has an orthonormal basis of eigenvectors, and in this basis it is a diagonal matrix. A string fixed at both ends has the modes $\sin(n \pi x)$, and each shape of the string is a sum of modes. @fig:cst-opening shows the first four. This chapter shows that the two facts are one theorem. A compact self-adjoint operator on a Hilbert space is diagonal in an orthonormal system of eigenvectors, and its eigenvalues tend to $0$. The operator $K$ of the string is such an operator, and its eigenvectors are the modes.

::: figure fig:cst-opening {fig=n7-cst-opening width=0.8}
The first four modes $\sin(n \pi x)$ of the string on $[0, 1]$, for $n = 1, 2, 3, 4$. The mode $n$ has $n - 1$ zeros inside the interval, and the string is fixed at $0$ and $1$.
:::

The eigenvalues are maxima of minima of the quotient $\langle x, T x \rangle / \lVert x \rVert^2$, so a test function gives a bound. Functions of the operator are defined term by term. A continuous kernel of positive type is the sum of its eigenfunction series, and sums such as $\sum 1/n^2$ come out of $K$.

## Goals

After this chapter you can:

- prove the spectral theorem for compact self-adjoint operators;
- characterize the eigenvalues by the min-max principle, and bound them with test functions and the Rayleigh-Ritz method;
- define functions of a compact self-adjoint operator, the square root of a positive one and the singular values of a compact operator;
- identify the Hilbert-Schmidt operators on $L^2$ with the integral operators with square integrable kernels;
- expand a Mercer kernel by Mercer's theorem, and compute the trace of its operator;
- solve integral equations with eigenfunctions, and prove the expansion theorem for the Sturm-Liouville problems of N4.

## Prerequisites

From A1 and A2 you need the spectral theorems for matrices (@thm:spectral-real, @thm:spec-complex), the Rayleigh quotient (@thm:rayleigh), square roots (@thm:spec-square-root) and the Courant-Fischer theorem (@thm:man-courant-fischer). From N3 you need compact operators (@def:asc-compact-operator) and Dini's theorem (@prop:nsp-dini), and from N6 Fubini's theorem (@thm:fub-fubini). From the earlier chapters you need complete orthonormal systems (@thm:hilb-parseval), the operators $V$, $M$ and $K$ of Chapter 3 (@sec:bop-examples), the numerical range (@thm:sptr-self-adjoint, @prop:sptr-numerical-norm) and compact operators with their spectra (@prop:fred-ideal, @thm:fred-spectrum).

In this chapter $H$ is a Hilbert space over $\mathbb{K} = \mathbb{R}$ or $\mathbb{C}$, and the theorems hold for both. The inner product $\langle x, y \rangle$ is linear in $y$ and conjugate linear in $x$. The spaces $L^2[0, 1]$ and $L^2([0, 1]^2)$ have Lebesgue measure. The letters $V$, $M$ and $K$ keep the meaning of Chapter 3. The nonzero eigenvalues of a compact self-adjoint operator are $\mu_1, \mu_2, \ldots$, and $e_1, e_2, \ldots$ are orthonormal eigenvectors for them.
