---
title: "Locally compact abelian groups and Pontryagin duality"
---

The volume has used four Fourier transforms so far: on the circle, on $\mathbb{Z}$, on the line, and on the finite group $\mathbb{Z}/N\mathbb{Z}$. @fig:pont-opening shows the four groups, each with one of its waves. Each wave turns a sum in the group into a product of complex numbers.

::: figure fig:pont-opening {fig=n8-pont-opening width=0.95}
The real part of one wave on each of the four groups. Top left: $\cos 2\pi x \xi$ on $\mathbb{R}$ with $\xi = \frac34$. Top right: $\cos 3\theta$ on the circle, for $-\pi \le \theta \le \pi$. Bottom left: $\cos n\theta$ on $\mathbb{Z}$ with $\theta = \frac{\pi}{5}$. Bottom right: $\cos \frac{2\pi jk}{8}$ on $\mathbb{Z}/8\mathbb{Z}$ with $k = 3$.
:::

This chapter treats the four together. The setting is a group $G$ with a topology in which each point has a compact neighbourhood, and the invariant measure of N6 replaces $dx$. The waves of $G$ form a second group of the same kind, its dual, on which the transforms of the functions on $G$ are defined. Duality says that the dual of the dual is $G$ again. So the four transforms come in pairs: the circle with $\mathbb{Z}$, the line with itself, and $\mathbb{Z}/N\mathbb{Z}$ with itself.

## Goals

After this chapter you can:

- recognize locally compact abelian groups, and compute with their Haar measures;
- find the characters of the line, the circle, the integers, the finite groups and their products;
- explain the Fourier transform on such a group as the Gelfand transform of $L^1(G)$;
- decide whether a function is positive definite, and prove Bochner's theorem on $\mathbb{R}^n$;
- scale the measure of the dual group so that inversion and Plancherel's theorem hold;
- prove Pontryagin duality for products of $\mathbb{R}^n$, the circle, $\mathbb{Z}$ and finite groups, and state it in general.

## Prerequisites

From G1 you need topological groups (@def:spq-topological-group), locally compact spaces (@def:tcpt-locally-compact) and the compact-open topology (@def:fsp-compact-open). From N6 you need the Riesz theorem (@thm:rmk-riesz) and the Haar measure (@def:rmk-haar, @thm:rmk-haar). From N7 you need the Banach-Alaoglu theorem (@thm:wtop-alaoglu) and Banach algebras (@def:gelf-banach-algebra).

From this volume you need the theorems on inversion and Plancherel (@thm:fser-absolute-convergence, @thm:ltwo-riesz-fischer, @thm:ftr-inversion, @thm:plch-plancherel) and Herglotz's theorem (@thm:ltwo-herglotz). We recall what we use of Chapter 9.
