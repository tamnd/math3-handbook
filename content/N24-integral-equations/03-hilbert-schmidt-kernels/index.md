---
title: Hilbert-Schmidt kernels and eigenfunction expansions
---

A kernel $k(x, y)$ on a square can be written as a sum of products $s_n \, a_n(x) \, b_n(y)$ with numbers $s_n$ that fall to 0. If we stop at an error of $10^{-6}$, the kernel $e^{-(x - y)^2}$ needs 5 products. The kernel $\min(x, y)$ needs 1507. @fig:hske-decay shows the reason.

::: figure fig:hske-decay {fig=n24-hske-decay width=0.75}
The numbers $s_n$ for the kernels $\min(x, y)$ and $e^{-(x - y)^2}$ on $[0, 1]^2$, on a logarithmic scale. The dashed line is at $10^{-6}$.
:::

The numbers $s_n$ are the singular values of the integral operator $K$ with the kernel $k$. This chapter asks two questions about them. The first one is how fast they fall. The answer is in the smoothness of the kernel: each derivative gives one more power of $\frac1n$, and an analytic kernel gives a geometric sequence.

The second question is what this speed means for the equation $K f = g$ with the unknown function $f$. Here a fast fall is bad. A small error of the data in the direction number $n$ is divided by $s_n$, so it can destroy the solution. We find out for which $g$ there is a solution, and we replace the equation by a stable one.

Between the two halves stands an inequality of Hermann Weyl for kernels that are not symmetric. It bounds the eigenvalues by the singular values. The last section is about kernels with positive values.

## Goals

After this chapter you can:

- write a kernel in $L^2$ as a series of products of singular functions, and compute the series with a quadrature rule;
- say how well a kernel can be approximated by $N$ products, and prove that nothing is better;
- bound the singular values of a kernel from its derivatives or from its analytic continuation;
- bound the eigenvalues of a general compact operator by its singular values;
- decide with Picard's criterion if an equation of the first kind has a solution, and say how it reacts to errors;
- compute a stable substitute with Tikhonov's method, and choose its parameter from the size of the errors;
- find the largest eigenvalue of a positive kernel and its positive eigenfunction, with bounds from both sides.

## Prerequisites

This chapter goes on from the chapter on compact operators in N7. You need the singular values of a compact operator and the Schmidt expansion (@def:cst-singular-values, @thm:cst-schmidt), and Hilbert-Schmidt operators and their kernels (@prop:cst-hs-compact, @thm:cst-hilbert-schmidt-kernel). You also need the spectral theorem for compact self-adjoint operators and the min-max principle (@thm:cst-spectral, @thm:cst-min-max). Two examples are used again and again: the kernel $\min(x, y)$ and the operator $V$ of integration (@prop:cst-min-kernel, @prop:cst-volterra-norm).

@sec:hske-weyl uses the Riesz theory of eigenvalues with multiplicity (@prop:fred-chains, @thm:fred-spectrum) and the triangular form of a matrix (@thm:spec-schur, @thm:jor-decomposition). @sec:hske-jentzsch uses Schauder's fixed point theorem (@thm:fred-schauder-fixed-point) and the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli). From N3 you need the Chebyshev polynomials (@def:sw-chebyshev-polynomial), from N5 the Laurent series (@thm:laur-laurent), and from N6 the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini) and absolutely continuous functions (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc).

Functions have complex values if the text does not say "real". The scalar product $\langle f, g \rangle = \int \overline{f} g$ is linear in the second place. Functions in $L^2$ that are equal almost everywhere are the same. The letter $\lambda$ stands before the operator, as in $u - \lambda K u = g$, and $\mu$ is an eigenvalue of $K$. So $\mu = \frac1\lambda$ at a value $\lambda$ for which $u - \lambda K u = 0$ has a solution $u \ne 0$.
