---
title: "Bounded operators and dual spaces"
---

Take $f(x) = x$ on $[0, 1]$ and apply the three operators of this book that act on functions. The Volterra operator gives $Vf = x^2/2$, the multiplication operator gives $Mf = x^2$, and the operator of the string gives $Kf = (x - x^3)/6$. @fig:bop-opening shows the four functions. In $L^2[0, 1]$ the function $f$ has the norm $1/\sqrt3$, and the three images have the norms $1/(2\sqrt5)$, $1/\sqrt5$ and $\sqrt{2/945} \approx 0.0460$.

::: figure fig:bop-opening {fig=n7-bop-opening width=0.7}
The function $f(x) = x$ on $[0, 1]$ and its images $Vf = x^2/2$, $Mf = x^2$ and $Kf = (x - x^3)/6$. Each operator makes $f$ smaller in the norm of $L^2[0, 1]$, and $K$ makes it smallest.
:::

So $V$ stretches this $f$ by the factor $0.387$, $M$ by $0.775$ and $K$ by $0.0797$. The operator norm is the largest such factor over all $f \ne 0$. This chapter finds it: it is $2/\pi \approx 0.637$ for $V$, $1$ for $M$ and $1/\pi^2 \approx 0.101$ for $K$. No function attains the norm of $M$. The function $\cos(\pi x/2)$ attains the norm of $V$, and $\sin(\pi x)$ attains the norm of $K$.

The chapter has two halves. The first half studies the space $B(X, Y)$ of bounded operators, its norm, and the operators that have bounded inverses. The second half studies the bounded linear functionals, the case $Y = \mathbb{R}$. They form the dual space $X^*$, and we find it for $\ell^p$, $c_0$ and $C[0, 1]$. At the end we compare two spaces by the maps that keep the norm.

## Goals

After this chapter you can:

- compute the norm of a matrix, a shift and a multiplication operator, and bound the norm of an integral operator by the Schur test;
- prove Hilbert's inequality, and find the norm $2/\pi$ of the Volterra operator;
- invert $I - \lambda V$ by the Neumann series, and solve a Volterra integral equation;
- identify the duals of $\ell^1$, $\ell^p$ and $c_0$, and compute the norm of a functional on $C[0, 1]$ from its measure;
- decide whether the range of an operator is closed, and show that an operator bounded below has a closed range;
- build an isometric isomorphism of $\ell^2$ onto $L^2[0, 1]$.

## Prerequisites

From N3 you need bounded linear maps and the operator norm (@def:nsp-bounded-operator, @def:nsp-operator-norm, @thm:nsp-bounded-continuous), the Neumann series (@prop:cmap-neumann) and the Riesz representation theorem on $C[a, b]$ (@thm:bv-riesz). From N6 you need Hölder's inequality (@thm:lsp-holder), Tonelli's theorem (@thm:fub-tonelli), the dual of $C_0(X)$ (@thm:rmk-dual) and the fundamental theorem of calculus for the Lebesgue integral (@thm:ldiff-ftc). From A2 you need dual spaces (@def:dual-space) and unitary operators (@def:cip-unitary). From Chapter 1 you need $\ell^p$ and $c_0$, and from Chapter 2 orthonormal bases of a Hilbert space.

All the spaces of this chapter have real scalars, as in Chapter 1. $L^2[0, 1]$ is the space $L^2$ of Lebesgue measure on $[0, 1]$, and $\lVert f \rVert$ is its norm when no other norm is named.
