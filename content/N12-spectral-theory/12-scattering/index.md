---
title: "Scattering theory and wave operators"
---

Send a wave packet at a potential well. Part of it goes through, part comes back, and for large times both parts move like free packets (@fig:scat-opening). This chapter compares the motion $e^{-itH}$ with the free motion $e^{-itH_0}$ for large $|t|$. The comparison gives the wave operators and the scattering operator, and in one dimension the transmission and reflection coefficients, which can be computed.

::: figure fig:scat-opening {fig=n12-scat-opening width=0.95}
The density $|\psi(x, t)|^2$ of a packet with mean wave number $0.4$ that starts at $x = -48$, under $H = -\frac{d^2}{dx^2} - \operatorname{sech}^2 x$, at $t = 0, 30, 60, 90, 120$ (bottom to top). The well is drawn at the bottom. At $t = 120$ the mass $0.736$ lies to the right of the well and $0.264$ to the left.
:::

## Goals

After this chapter you can:

- define the wave operators and prove that they intertwine $H$ and $H_0$;
- prove that they exist by Cook's method, for instance for $V \in L^2(\mathbb{R}^3)$;
- state asymptotic completeness and its main theorems;
- compute the transmission and reflection coefficients of point interactions, square wells and the $\operatorname{sech}^2$ well;
- find resonances as poles of $t(k)$, and compute coefficients by transfer matrices.

## Prerequisites

From Chapters 3 to 5: the spectral subspaces $\mathcal{H}_{ac}$ and $\mathcal{H}_{pp}$ (@def:spbd-spectral-types), the Laplacian as a multiplier (@prop:spub-laplacian), Stone's theorem and the RAGE theorem (@thm:ston-stone, @thm:ston-rage). From Chapter 7: the theorem of Kato and Rellich (@thm:krel-kato-rellich) and the point interaction (@prop:krel-delta). From N8: the Schrödinger kernel and its dispersive bound (@prop:fpde-dispersion).

As before, $\langle x, y \rangle$ is linear in $y$, and $-\Delta$ is the multiplier $4\pi^2 |\xi|^2$. $H_0 = -\Delta$ on $H^2(\mathbb{R}^n)$, so $u(t) = e^{-itH_0} f$ solves $i u_t + \Delta u = 0$. In one dimension a plane wave is $e^{ikx}$, and it has the energy $k^2$.
