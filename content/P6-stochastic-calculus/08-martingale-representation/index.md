---
title: "Martingale representation"
---

Chapter 2 built the integral $\int H \, dB$ from a process $H$. This chapter goes the other way. Take a random variable $F$ that depends on the path of a Brownian motion $B$ up to a time $T$, such as $B_T^3$, the sign of $B_T$ or the maximum of the path. Is $F$ a constant plus an integral $\int_0^T H \, dB$, and if so, which $H$? For the filtration of $B$ the answer is yes, for every square-integrable $F$, and the integrand is unique. Section 8.1 finds it for $B_1^3$ by hand.

Itô's theorem says this in Section 8.2. Its proof is short: the variables with a representation form a closed subspace by the isometry, and the exponentials of Chapter 3 lie in it and are dense. Section 8.3 turns the theorem into a statement about martingales: every martingale of the filtration of $B$ is an integral against $B$, so it is continuous. Section 8.4 splits the square-integrable variables into orthogonal pieces, the Wiener chaos, made of multiple integrals; on $[0, 1]$ the pieces of a function of $B_1$ are its coefficients in the Hermite polynomials. Section 8.5 gives a formula for the integrand, the formula of Clark and Ocone, by a derivative along the path. Section 8.6 asks how much of this depends on the filtration: stopping times of the Brownian filtration are predictable, and a coin added to the filtration breaks the representation.

## Goals

After this chapter you can:

- find the integrand of a functional of $B_1$ from $\mathbb{E}[F \mid \mathcal{F}_s]$ and Itô's formula;
- prove Itô's representation theorem by the density of the exponentials and the isometry;
- show that every martingale and every local martingale of the Brownian filtration is a stochastic integral, and so continuous;
- define the multiple integrals $I_n(f)$, compute their second moments, and expand a variable in the Wiener chaos;
- connect $I_n(1)$ on $[0, 1]$ with the Hermite polynomial $\mathrm{He}_n(B_1)$;
- compute the Malliavin derivative of a cylindrical functional and its integrand by the formula of Clark and Ocone;
- show that stopping times of the Brownian filtration are predictable, and that a larger filtration can carry martingales that are not integrals against $B$.

## Prerequisites

From Chapter 1: local martingales (@def:qvs-local-martingale) and the space $\mathbb{H}^2$ (@prop:qvs-h2-bracket). From Chapter 2: the integral and its isometry (@thm:itoi-integral, @cor:itoi-isometry), the stopped integral (@prop:itoi-stopping), the integral of a locally square-integrable process (@eq:itoi-localization) and associativity (@eq:itoi-associativity). From Chapter 3: Itô's formula with time (@cor:itof-time), the backward heat equation (@prop:itof-heat), the space-time polynomials $H_n(t, x)$ (@ex:itof-space-time) and the stochastic exponential (@thm:itof-exponential). From P3: uniqueness of the law of a random vector from its characteristic function (@prop:chf-vector-uniqueness). From P4: the usual conditions and càdlàg versions (@def:ctm-usual-conditions, @thm:ctm-cadlag), Doob's inequality (@prop:ctm-doob) and optional stopping (@thm:ctm-optional-stopping). From N6: the π-λ theorem (@thm:salg-pi-lambda), dominated convergence (@thm:mct-dominated), differentiation under the integral (@thm:mct-parameter-derivative) and dense classes in $L^p$ (@thm:lsp-dense). From N7: the orthogonal decomposition (@thm:hilb-decomposition).

Throughout, $T > 0$, $B$ is a Brownian motion in $\mathbb{R}$ from $0$ on a complete probability space $(\Omega, \mathcal{F}, \mathbb{P})$, and $(\mathcal{F}_t)$ is its Brownian filtration of @def:mrep-brownian-filtration; Section 8.1 needs only that $B$ is an $(\mathcal{F}_t)$ Brownian motion. $L^2(\mathcal{F}_T)$ is the space of square-integrable random variables that are measurable for $\mathcal{F}_T$, with the norm $(\mathbb{E} F^2)^{1/2}$. $L^2(B^T)$ is the space $L^2(M)$ of @eq:itoi-l2-norm for $M = B^T$, the progressive processes $H$ on $[0, T]$ with $\mathbb{E} \int_0^T H_s^2 \, ds < \infty$, and $\int_0^T H \, dB$ is $(H \cdot B)_T$. $\varphi$ and $\Phi$ are the density and the distribution function of $N(0, 1)$, and $H_n(t, x)$ are the space-time polynomials of @eq:itof-space-time, with $H_0 = 1$.
