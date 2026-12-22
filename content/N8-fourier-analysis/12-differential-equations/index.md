---
title: "First applications to differential equations"
---

To solve $u - u'' = f$ on the line, we did not integrate twice. Chapter 5 took transforms, divided by $1 + 4\pi^2 \xi^2$, and went back. The path through the frequencies is longer, but each step on it is easy (@fig:fpde-opening). This chapter takes the same path for four equations of physics: heat, waves, a steady temperature in a half-plane, and the motion of a free quantum particle.

::: figure fig:fpde-opening {fig=n8-fpde-opening width=0.9}
Two ways to apply $\Delta$. The direct way differentiates. The other way takes the transform, multiplies by $-4\pi^2 |\xi|^2$, and takes the inverse transform. Both give the same result.
:::

After the transform each equation is an ordinary differential equation in the time $t$, with one equation for each frequency $\xi$. Its solution is a number that depends on $t$ and $\xi$, and this number carries the character of the equation. For heat it is $e^{-4\pi^2 t |\xi|^2}$, which kills high frequencies. For waves it is a cosine and a sine, which keep the energy. For the Schrödinger equation it has absolute value $1$, so the norm in $L^2$ stays the same while the solution spreads.

## Goals

After this chapter you can:

- solve the heat equation on $\mathbb{R}^n$ for data in $\mathcal{S}$, $L^p$, $L^\infty$ and $\mathcal{S}'$, and say in which sense the solution tends to the data;
- prove uniqueness for solutions of polynomial growth, and explain why some bound is needed;
- solve the wave equation by two multipliers, derive d'Alembert's formula, and prove that the energy is constant;
- find the bounded harmonic function in a half-plane with given boundary values, and its harmonic conjugate with the Hilbert transform;
- define Fourier multipliers on $\mathcal{S}'$ and on $L^2$, and show that $u - \Delta u = f$ gains two derivatives in the scale $H^s$;
- solve the free Schrödinger equation, and prove that its solutions decay in size while their $L^2$ norm is constant.

## Prerequisites

From Chapter 5 you need inversion (@thm:ftr-inversion), the convolution theorem (@thm:ftr-convolution) and the Gaussian kernel (@eq:ftr-gauss-kernel). From Chapter 6 you need Plancherel's theorem (@thm:plch-plancherel) and the Hilbert transform (@def:plch-hilbert). From Chapter 8 you need tempered distributions (@def:tdis-tempered), functions of temperate growth (@def:tdis-temperate-growth), the rules for the transform (@prop:tdis-rules, @thm:tdis-isomorphism) and the Sobolev spaces (@def:tdis-sobolev). Section 4.5 solves the heat equation on the circle.

From N2 you need the [[heat-equation|heat equation]] and the [[laplacian|Laplacian]]. From N5 you need harmonic functions with the reflection principle (@thm:harm-schwarz-reflection) and Liouville's theorem (@cor:harm-liouville). From N6 you need dominated convergence (@thm:mct-dominated), differentiation under the integral sign (@thm:mct-parameter-derivative), Young's inequality (@prop:lsp-young-convolution) and the continuity of translation in $L^p$ (@prop:lsp-translation).
