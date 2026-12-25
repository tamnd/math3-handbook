---
title: Notes
---

## History

Itô proved his formula in 1951 for processes of the form $X_t = X_0 + \int_0^t a_s \, dB_s + \int_0^t b_s \, ds$ and functions $f(t, x)$ with continuous derivatives [@ito1951]. Kunita and Watanabe proved it in 1967 for continuous square integrable martingales plus processes of finite variation, with the covariation in place of $dt$, which is the form of @thm:itof-ito [@kunitawatanabe1967]. McKean's book of 1969 presented the calculus with its applications to Brownian motion in several dimensions [@mckean1969]. Doléans-Dade introduced in 1970 the exponential $\mathcal{E}(X)$ of a semimartingale, also with jumps, and proved that it is the one solution of $Z = 1 + \int Z \, dX$ [@doleansdade1970]; for continuous $X$ this is @thm:itof-exponential.

## Where it goes

Chapter 4 uses Itô's formula with the exponential martingales of Section 3.5 to prove Lévy's characterization: a continuous local martingale $M$ with $\langle M \rangle_t = t$ is a Brownian motion. This proves that the process $W$ of @eq:itof-bessel is a Brownian motion. The same chapter applies Itô's formula to $\lvert M \rvert^p$ for the inequalities of Burkholder, Davis and Gundy. Chapter 5 solves the equations $dX = \sigma(X) \, dB + b(X) \, dt$, and Itô's formula is the tool for every computation with their solutions, as in Section 3.7. Chapter 7 uses $\mathcal{E}(L)$ as the density of a change of measure; whether $\mathbb{E} \mathcal{E}(L)_t = 1$, the question of part 2 of @thm:itof-exponential, decides whether the change is possible. Chapter 9 extends the formula to $f(x) = \lvert x \rvert$, where the second derivative is a point mass, and the extra term is local time. Chapter 11 applies @cor:itof-time to the price of an option, and Chapter 12 turns @prop:itof-heat into the formula of Feynman and Kac. The backward heat equation of @prop:itof-heat is the heat equation of N9 Chapter 5 with time reversed.

## Other books

[@karatzasshreve1991, Section 3.3] proves the formula for continuous semimartingales by Taylor's formula and localization, and treats Bessel processes in Section 3.3 as well. [@revuzyor1999, Chapter IV] proves it by the product rule and polynomial approximation, as this chapter does, and [@revuzyor1999, Chapter XI] studies Bessel processes and squared Bessel processes in depth. [@legall2016, Chapter 5] proves it in a short form and goes on to the exponential martingales and Lévy's characterization.

Mathlib has the Hermite polynomials of probabilists as `Polynomial.hermite`, with `Polynomial.hermite_eq_deriv_gaussian`, which expresses them by the derivatives of the Gaussian density. It has no stochastic integral and no Itô formula at the commit used for this volume [@mathlib2026]. Outside Mathlib, Degenne, Ledvinka, Marion and Pfaffelhuber build Brownian motion in Lean [@degenneledvinkamarionpfaffelhuber2025], and Coelho builds the Itô integral against Brownian motion on top of their work [@coelho2026]. Both were preprints, not refereed, on 2026-12-24. @exr:itof-discrete-product proves the algebraic identity behind @thm:itof-product in Lean.
