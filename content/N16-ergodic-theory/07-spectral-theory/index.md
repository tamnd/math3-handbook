---
title: "Spectral theory of measure-preserving systems"
---

Take three sequences of the numbers $1$ and $-1$. The first follows a rotation of the circle: $s_k = 1$ if $k\alpha \bmod 1$ lies in $[0, \frac12)$, and $s_k = -1$ if not. The second comes from the tosses of a coin. In the third $s_k = 1$ if $k$ has an even number of ones in base $2$. @fig:kpm-opening shows the means of the products $s_{k+n}s_k$. Can one theory explain the three pictures?

::: figure fig:kpm-opening {fig=n16-kpm-opening width=0.95}
The correlations $\gamma(n)$ of the three sequences for $0 \le n \le 64$. Left: the rotation by $\alpha = \frac12(\sqrt5 - 1)$. Middle: coin tosses. Right: the parity of the ones in base $2$.
:::

The first list comes back close to $1$ again and again. The second is $0$ from $n = 1$ on. The third does neither. Each list consists of the Fourier coefficients of one measure on the circle, and the three measures are of three different kinds. This chapter finds this measure for each function on a system, and asks what the measures know about the system.

## Goals

After this chapter you can:

- find the spectral measure of a function from its correlations;
- write a unitary operator as a multiplication by $e^{2\pi i x}$ on spaces $L^2(\sigma_n)$;
- read ergodicity, weak mixing and mixing from the spectral measures;
- prove that an ergodic system with a basis of eigenfunctions is a rotation of a compact group;
- find the largest factor of a system that is such a rotation;
- prove that all two-sided Bernoulli shifts have the same operator;
- prove that the measure of the Thue-Morse sequence has no atoms and no density.

## Prerequisites

You need the Koopman operator and factors (@prop:mps-koopman, @def:mps-factor), the mean ergodic theorem (@thm:bkh-von-neumann), and mixing, weak mixing and eigenfunctions (@def:wmx-mixing, @thm:wmx-forms, @thm:wmx-eigenfunctions). @sec:kpm-discrete uses rotations of compact groups (@thm:uqe-group-rotation), and @sec:kpm-morse uses the system of a substitution (@thm:uqe-substitution). From N6 and N7 you need the measures of positive functionals (@thm:rmk-riesz), the Lebesgue decomposition (@thm:radn-lebesgue-decomposition), weak-star limits (@prop:wtop-sequential) and orthogonal projections (@thm:hilb-decomposition).

In this chapter $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ is the circle, $m$ is Lebesgue measure on it, and $e_n(x) = e^{2\pi i n x}$. All measures on $\mathbb{T}$ are finite Borel measures. We write $U$ for the operator $U_T$, and $\sigma$ for measures on the circle. So a shift is written $T$ here. The map $T$ need not be invertible, unless we say so.
