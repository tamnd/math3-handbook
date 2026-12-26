---
title: "Itô's formula"
---

The chain rule of ordinary calculus fails along a Brownian path. For a function $f$ in $C^2$, the process $f(B_t)$ is not $f(B_0) + \int_0^t f'(B_s) \, dB_s$: it has the extra term $\frac12 \int_0^t f''(B_s) \, ds$, because the squared increments of $B$ add up to the elapsed time and not to $0$. For $f(x) = x^2$ this is the identity $B_t^2 = 2 \int_0^t B \, dB + t$ of Chapter 2, and @fig:itof-taylor shows the gap for $f(x) = e^x$ along one path. Itô's formula gives the extra term for every function in $C^2$ and every continuous semimartingale, in any number of dimensions. It is the rule of calculation of the whole volume.

::: figure fig:itof-taylor {fig=p6-itof-taylor width=0.95}
(a) The path of @ex:itof-exp. (b) The change $e^{B_t} - 1$ (solid), the prediction $\int_0^t e^{B} \, dB$ of the chain rule (dashed), and the prediction plus $\frac12 \int_0^t e^{B} \, ds$ (dotted, almost hidden under the solid curve), which follows the solid curve. The gap between the solid and the dashed curve grows like $\frac12 \int_0^t e^{B_s} \, ds$.
:::

The chapter proves the product rule first, from sums along partitions (Section 3.2). Polynomials follow by induction, and every function in $C^2$ by approximation (Section 3.3). Time enters in Section 3.4, which links Brownian motion to the heat equation and to harmonic functions. Section 3.5 solves the linear equation $Z = 1 + \int Z \, dX$ by the stochastic exponential. Section 3.6 writes the distance of a Brownian motion in $\mathbb{R}^d$ from $0$ as the solution of an equation, and Section 3.7 computes the moments of Brownian motion with no density at all.

## Goals

After this chapter you can:

- compute the differential of a product of two continuous semimartingales;
- apply Itô's formula in several variables, with the table $dB^i \, dB^j = \delta_{ij} \, dt$;
- decide when $f(t, B_t)$ is a local martingale, and find the space-time polynomials;
- solve $Z = 1 + \int Z \, dX$, and decide when the solution is a martingale;
- derive the equation of a Bessel process, and prove that points are polar for $d \ge 2$;
- compute the moments of $B_t$ and its exponential moments from equations for the means.

## Prerequisites

From Chapter 1: local martingales and the supermartingale property (@def:qvs-local-martingale, @prop:qvs-supermartingale), strict local martingales (@def:qvs-strict) and @ex:qvs-inverse-norm, local martingales of finite variation (@thm:qvs-fv-constant), the covariation (@def:qvs-covariation) and the bracket of a semimartingale (@thm:qvs-semimartingale-bracket). From Chapter 2: the integral against a semimartingale (@def:itoi-semimartingale-integral), its rules (@prop:itoi-stopping), dominated convergence (@thm:itoi-dominated), left sums (@prop:itoi-riemann) and the square rule (@eq:itoi-square). From P4: Brownian motion in $\mathbb{R}^d$ (@def:bmc-brownian-rd), Dynkin's formula (@thm:ctm-dynkin) and the recurrence of Brownian motion (@prop:ctm-recurrence). From N3: the Landau kernels (@lem:sw-landau-kernel).

The filtration $(\mathcal{F}_t)$ satisfies the usual conditions (@def:ctm-usual-conditions), and $B$ is an $(\mathcal{F}_t)$ Brownian motion, in $\mathbb{R}$ or in $\mathbb{R}^d$ with the components $B^1, \dots, B^d$. Semimartingales are continuous, and $X = X_0 + M + A$ is the decomposition of @def:qvs-semimartingale. For a function $f$ on an open set of $\mathbb{R}^d$, $\partial_i f$ and $\partial_{ij} f$ are its partial derivatives of first and second order, $\nabla f$ is the gradient and $\Delta f = \sum_i \partial_{ii} f$ is the Laplacian.
