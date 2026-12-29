---
title: "Diffusions, generators and the Feynman-Kac formula"
---

A Brownian path on $[0, 1]$ spends a random fraction $A_1$ of its time above $0$, and $A_1$ has the arcsine law. In 1949 Mark Kac derived this law by solving an ordinary differential equation. His idea: a mean over the paths of a diffusion solves a partial differential equation, and a solution of the equation is a mean over the paths. This chapter proves that idea in its main forms.

::: figure fig:fkac-arcsine {fig=p6-fkac-arcsine width=0.75}
The arcsine density $1/(\pi \sqrt{a(1 - a)})$ on $(0, 1)$, with its least value $2/\pi$ at $a = \frac12$. The mass $0.2048$ on $[0, 0.1]$ is shaded dark, and the mass $0.0638$ on $[0.45, 0.55]$ is shaded light.
:::

A diffusion $dX = b(X) \, dt + \sigma(X) \, dB$ has a generator $\mathcal{L}$, a differential operator that tells how $f(X_t)$ moves on average (Section 12.2). The mean $\mathbb{E}_x f(X_t)$ solves the backward equation $\partial_t u = \mathcal{L} u$ (Section 12.3), and with a potential $V$ the mean $\mathbb{E}_x[e^{-\int_0^t V(X_s) \, ds} f(X_t)]$ solves $\partial_t u = \mathcal{L} u - V u$. This is the formula of Feynman and Kac, the milestone of the volume (Section 12.4). Section 12.5 finds the arcsine law with it, and Section 12.6 solves the Dirichlet problem with exit times. Section 12.7 makes the means a semigroup on $C_0$, whose dual, the equation of Fokker and Planck, moves densities. Section 12.8 finds invariant laws, samples a double well, and runs a diffusion backward in time, the idea behind score-based models. The Link (Section 12.9) writes the formula as a product formula for semigroups.

## Goals

After this chapter you can:

- compute the generator of an Itô diffusion and use Dynkin's formula with stopping times;
- prove that a bounded smooth solution of the backward equation is a mean over the paths;
- state and prove the formula of Feynman and Kac, and solve the quadratic example with a Gaussian guess;
- derive the arcsine law from the formula, as Kac did;
- solve the Dirichlet problem and compute mean exit times by Brownian motion;
- show that the semigroup of a diffusion is a Feller semigroup, and derive the equation of Fokker and Planck;
- find invariant laws, sample them with the Langevin equation, and write the reversed equation of a diffusion.

## Prerequisites

From Chapter 2: the integral and its isometry (@thm:itoi-integral, @cor:itoi-isometry). From Chapter 3: Itô's formula and its form with time, the product rule and the space-time polynomials (@thm:itof-ito, @cor:itof-time, @thm:itof-product, @eq:itof-space-time). From Chapter 5: strong solutions (@def:ssde-strong-solution, @eq:ssde-lipschitz, @thm:ssde-existence), Grönwall's lemma (@lem:ssde-gronwall), moments and flows (@prop:ssde-moments, @thm:ssde-flow), the Markov property (@eq:ssde-semigroup, @prop:ssde-feller, @thm:ssde-markov), the test of Khasminskii (@thm:ssde-khasminskii) and the linear equations (@prop:ssde-ou, @eq:ssde-gbm-equation). From Chapter 6: weak solutions (@def:wsol-weak-solution). From N6: convergence theorems (@thm:mct-monotone, @thm:mct-dominated, @thm:mct-vitali, @thm:mct-parameter-derivative), the π-λ theorem (@thm:salg-pi-lambda) and Fubini's theorem (@thm:fub-fubini). From N3: the theorem of Weierstrass and its trigonometric form (@thm:sw-weierstrass, @cor:sw-trigonometric). From P3: the scaling and the increments of Brownian motion (@thm:brown-invariance, @prop:brown-increments). From P4: optional stopping (@thm:ctm-optional-stopping), hitting times (@prop:ctm-hitting-times), the strong Markov property (@thm:ctm-strong-markov), Dynkin's formula for Brownian motion (@thm:ctm-dynkin), the exit of an interval (@eq:ctm-exit-transform) and the arcsine law (@prop:dnsk-arcsine). The Link uses N12 (@thm:ston-trotter).

The filtration $(\mathcal{F}_t)$ satisfies the usual conditions, and $B$ is an $m$-dimensional $(\mathcal{F}_t)$ Brownian motion. For a matrix $\sigma$, $\lvert \sigma \rvert = (\sum_{ij} \sigma_{ij}^2)^{1/2}$, and $a = \sigma \sigma^T$. $C^2_c$ is the class of $C^2$ functions with compact support, and $C^2_b$ is the class of bounded $C^2$ functions with bounded first and second derivatives. $C^{1,2}$ is the class of functions of $(t, x)$ with one continuous derivative in $t$ and two in $x$. $\varphi$ and $\Phi$ are the standard normal density and distribution function.
