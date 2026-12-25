---
title: "Trace ideals and the Weyl law for the Dirichlet Laplacian"
---

Let $U \subset \mathbb{R}^n$ be open with finite measure, and let $\lambda_1 \le \lambda_2 \le \cdots$ be the eigenvalues of $-\Delta_U$. The trace $\sum_k e^{-t\lambda_k}$ of $e^{t\Delta_U}$ behaves like $|U| / (4\pi t)^{n/2}$ as $t \to 0$, and for a square its next terms see the boundary and the corners (@fig:trid-opening). This chapter builds the trace from singular values, and then turns its behaviour into Weyl's law for every open set of finite measure.

::: figure fig:trid-opening {fig=n12-trid-opening width=0.95}
(a) The heat trace of the square of side $\pi$ (solid) against the first one, two and three terms of @eq:trid-square-trace (dashed). (b) The base-10 logarithms of the errors. With three terms the error is $7 \cdot 10^{-5}$ at $t = 1$ and below $10^{-20}$ for $t \le 0.2$.
:::

## Goals

After this chapter you can:

- use the Schatten classes, Hölder's inequality and duality;
- compute a trace in any orthonormal basis;
- count bound states with the Birman-Schwinger principle;
- find the heat trace up to $O(\sqrt t)$ and deduce Weyl's law;
- bound sums of Dirichlet eigenvalues from below, and compute heat traces.

## Prerequisites

From Chapters 4 to 9: compact resolvents, the Dirichlet Laplacian $-\Delta_U$ (@def:qfrm-dirichlet-laplacian), the domination of heat operators (@prop:qfrm-domination), $-\Delta + V$ and the counting function (@def:mmax-counting-function). From N7: singular values and trace class operators. From N8: the Fourier transform, the heat kernel $K_t$ and the theta identity (@thm:psum-theta).

As in Chapter 8, $\langle x, y \rangle$ is linear in $y$, and $-\Delta$ is the multiplier $4\pi^2 |\xi|^2$. $\omega_n$ is the volume of the unit ball in $\mathbb{R}^n$, and $\lambda_k = \mu_k(-\Delta_U)$. We write $J$ for the Volterra operator, which N7 calls $V$.
