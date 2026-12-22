---
title: Riemann surfaces and holomorphic maps
---

The function $\sqrt{z}$ has two values at each point $z \neq 0$, and $\log z$ has infinitely many. Riemann's answer was to spread the function over a surface that lies above the plane, with one point for each value. On that surface the function has one value at each point. @fig:rsurf-opening shows the surface of $\sqrt{z}$: two copies of the plane, cut along the positive real axis and glued crosswise. This chapter makes such surfaces into spaces of their own, the Riemann surfaces, and studies the holomorphic maps between them.

::: figure fig:rsurf-opening {fig=g6-rsurf-opening width=0.7}
The surface of $\sqrt{z}$ over the disc $|z| < 1$. Two sheets are cut along the segment $[0, 1)$. The upper edge of the cut on each sheet is glued to the lower edge on the other sheet, so a loop once around $0$ moves from one sheet to the other. The height of a point is $\operatorname{Im} \sqrt{z}$, which has opposite signs on the two sheets. It is $0$ over the cut, where the drawing in space must let the sheets cross.
:::

Section 1.1 builds the surfaces of $\sqrt{z}$ and $\log z$ from the analytic continuation of N5. Section 1.2 defines a Riemann surface by charts with holomorphic transition maps, and Section 1.3 gives the first examples: open sets of $\mathbb{C}$, the Riemann sphere $\mathbb{P}^1$ and the tori $\mathbb{C}/\Lambda$. Sections 1.4 and 1.5 carry over the theory of holomorphic functions and maps of N5, from the identity theorem to the local form $z \mapsto z^k$. Sections 1.6 and 1.7 build Riemann surfaces from plane curves, affine and projective. Section 1.8 defines the genus of a compact Riemann surface, and Section 1.9 meets the surfaces of G3.

## Goals

After this chapter you can:

- build a Riemann surface from an atlas of complex charts, and check that a given space with charts is one;
- prove that a Riemann surface is an orientable smooth surface, and that a holomorphic function on a compact Riemann surface is constant;
- compute the order of a meromorphic function at each point of $\mathbb{P}^1$, including $\infty$, and use the local form $z \mapsto z^k$ of a holomorphic map;
- find the automorphisms of $\mathbb{C}$ and of $\mathbb{P}^1$;
- show that a plane curve is smooth, write its charts, and follow the values of $y$ along a path in the $x$-plane, by hand and with the Go package `continuation`;
- find the genus of $\mathbb{P}^1$ and of a torus from the classification of surfaces.

## Prerequisites

From N5 you need the Riemann sphere (@def:hol-riemann-sphere), the identity theorem and the maximum modulus principle (@thm:cif-identity, @thm:cif-maximum-modulus). You need poles, their orders and the point at infinity (@def:laur-order, @def:laur-meromorphic, @def:laur-infinity, @thm:laur-rational). You also need the local form of a holomorphic function (@thm:argp-local-form, @thm:argp-open-mapping) and Möbius maps (@thm:conf-mobius-group). Last come analytic continuation (@def:gz-function-element, @thm:gz-monodromy) and the tori $\mathbb{C}/\Lambda$ (@def:ell-torus). From G4 you need atlases and maximal atlases (@def:smf-atlas, @thm:smf-maximal-atlas), orientations (@def:stk-orientation) and the triangulation theorem (@thm:pou-triangulation). From G5 you need covering maps (@def:covr-covering), the classification of surfaces (@thm:cw-classification) and the top homology of a closed manifold (@thm:pdual-top-homology). From N2 you need the implicit function theorem (@thm:implicit-function).
