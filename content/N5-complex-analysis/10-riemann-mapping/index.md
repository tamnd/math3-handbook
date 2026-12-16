---
title: Normal families and the Riemann mapping theorem
---

Cut the unit disc along the radius from $-1$ to $0$. The slit disc that is left does not look like the disc: it has a boundary segment that it touches from two sides. Even so, there is a bijective holomorphic map of the slit disc onto the disc, built from a square root and a few Möbius maps. @fig:rmt-opening shows how this map moves a polar grid. The Riemann mapping theorem says that the same holds for every simply connected region other than $\mathbb{C}$. The region may have a boundary as rough as a fractal, and still a conformal map takes it onto the disc.

::: figure fig:rmt-opening {fig=n5-rmt-opening width=1}
(a) The slit disc $U = \mathbb{D} \setminus (-1, 0]$ and the preimages of the circles $|w| = 0.25, 0.5, 0.75, 0.9$ and of sixteen radii under the Riemann map $f$ of $U$ with $f(1/2) = 0$ and $f'(1/2) > 0$. (b) The disc with the circles and the radii.
:::

No formula gives the map in general, so the proof must find it in another way. It looks for the map with the largest derivative at a point among the injective maps into the disc. A largest value exists because of a compactness theorem for holomorphic functions, Montel's theorem on normal families, which comes from the Arzelà-Ascoli theorem of N3. The chapter first builds the space of holomorphic functions with locally uniform convergence, then proves Montel's theorem and the mapping theorem. It ends with what happens at the boundary, the Koebe function, and an iteration of Koebe that computes the map.

## Goals

After this chapter you can:

- use the metric of locally uniform convergence on the holomorphic functions of an open set, and its completeness;
- decide whether a family of holomorphic functions is locally bounded or normal, and apply Montel's theorem;
- state and prove the Riemann mapping theorem and the uniqueness of the normalized map;
- prove that the usual conditions for a region to be simply connected are equivalent;
- find Riemann maps of half planes, strips, sectors and slit regions, and use the Koebe function;
- compute a Riemann map by Koebe's iteration, with bounds for the derivative at the base point.

## Prerequisites

From Chapter 9 you need conformal maps, the maps $\varphi_a$, the Schwarz lemma and the automorphisms of the disc (@def:conf-equivalent, @prop:conf-phi, @thm:conf-schwarz-lemma, @thm:conf-disc-automorphisms). From Chapter 7 you need Hurwitz's theorem and its consequences for injective functions (@thm:argp-hurwitz, @cor:argp-univalent-limits, @prop:argp-univalent-derivative). From Chapter 4 you need locally uniform convergence, Weierstrass's theorem on limits, Cauchy's estimates, the general form of Cauchy's theorem and the maximum modulus principle (@def:cif-locally-uniform, @thm:cif-weierstrass, @thm:cif-estimates, @thm:cif-general-formula, @thm:cif-maximum-modulus). From Chapter 3 you need simply connected regions, roots on them and primitives (@def:cint-simply-connected, @cor:cint-log-simply-connected, @thm:cint-primitive-exists). From N3 you need complete metric spaces and the Arzelà-Ascoli theorem (@def:cmpl-complete, @thm:asc-arzela-ascoli, @prop:asc-diagonal).
