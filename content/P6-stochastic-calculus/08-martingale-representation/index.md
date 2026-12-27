---
title: "Martingale representation"
---

Chapter 2 built the integral $\int H \, dB$ from a process $H$. This chapter goes the other way. Take a variable $F$ that depends on the path of a Brownian motion $B$ up to a time $T$, such as $B_T^3$ or the sign of $B_T$. Is $F$ a constant plus an integral $\int_0^T H \, dB$, and which $H$? For the filtration of $B$ the answer is yes, for every square-integrable $F$, with one $H$. Section 8.1 finds it for $B_1^3$ by hand.

Itô's theorem in Section 8.2 says this. Its proof is short: the represented variables form a closed subspace by the isometry, and the exponentials of Chapter 3 lie in it and have a dense linear span (@fig:mrep-dense).

::: figure fig:mrep-dense {fig=p6-mrep-dense width=0.95 panels=2}
(a) The represented variables $R$ form a closed subspace of $L^2(\mathcal{F}_T)$, here a plane, with the exponentials of step functions in it. A variable $Z$ orthogonal to $R$ stands at a right angle to the plane. (b) The steps of the proof: the exponentials lie in $R$ by Itô's formula, $R$ is closed by the isometry, and a $Z$ orthogonal to the exponentials is $0$.
:::

Section 8.3 shows that every martingale of the filtration of $B$ is an integral against $B$, and so continuous. Section 8.4 splits the square-integrable variables into the orthogonal Wiener chaoses of multiple integrals; on $[0, 1]$ the pieces of a function of $B_1$ are its Hermite coefficients. Section 8.5 names the integrand by a derivative along the path, the formula of Clark and Ocone. Section 8.6 shows that stopping times of the Brownian filtration are predictable, and that a coin added to the filtration breaks the representation.

## Goals

After this chapter you can:

- find the integrand of a functional of $B_1$ from $\mathbb{E}[F \mid \mathcal{F}_s]$ and Itô's formula;
- prove Itô's representation theorem, and that every local martingale of the Brownian filtration is an integral;
- expand a variable in the Wiener chaos, and connect $I_n$ on $[0, 1]$ with $\mathrm{He}_n(B_1)$;
- compute a Malliavin derivative and the integrand of Clark and Ocone;
- show that stopping times of the Brownian filtration are predictable, and that a larger filtration can carry martingales that are not integrals against $B$.

## Prerequisites

From Chapter 1: local martingales (@def:qvs-local-martingale) and $\mathbb{H}^2$ (@prop:qvs-h2-bracket). From Chapter 2: the integral and its isometry (@thm:itoi-integral, @cor:itoi-isometry), stopping (@prop:itoi-stopping), localization (@eq:itoi-localization) and associativity (@eq:itoi-associativity). From Chapter 3: Itô's formula with time (@cor:itof-time), the backward heat equation (@prop:itof-heat), the polynomials $H_n(t, x)$ (@ex:itof-space-time) and the stochastic exponential (@thm:itof-exponential). From P3: @prop:chf-vector-uniqueness. From P4: @def:ctm-usual-conditions, @thm:ctm-cadlag, @prop:ctm-doob and @thm:ctm-optional-stopping. From N6: @thm:salg-pi-lambda, @thm:mct-dominated, @thm:mct-parameter-derivative and @thm:lsp-dense. From N7: @thm:hilb-decomposition.

Throughout, $T > 0$, $B$ is a Brownian motion in $\mathbb{R}$ from $0$ on a complete probability space $(\Omega, \mathcal{F}, \mathbb{P})$, and $(\mathcal{F}_t)$ is its Brownian filtration (@def:mrep-brownian-filtration). Section 8.1 needs only that $B$ is an $(\mathcal{F}_t)$ Brownian motion. $L^2(\mathcal{F}_T)$ is the space of square-integrable variables measurable for $\mathcal{F}_T$. $L^2(B^T)$ is the space $L^2(M)$ of @eq:itoi-l2-norm for $M = B^T$: the progressive $H$ on $[0, T]$ with $\mathbb{E} \int_0^T H_s^2 \, ds < \infty$. $\varphi$ and $\Phi$ are the density and the distribution function of $N(0, 1)$, and $H_n(t, x)$ are the polynomials of @eq:itof-space-time.
