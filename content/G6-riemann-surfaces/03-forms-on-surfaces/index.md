---
title: Differential forms on a surface
---

A function can be evaluated at the points of a surface, and a differential $f(z) \, dz$ can be integrated along its paths. On a compact Riemann surface the holomorphic functions are the constants, but there can be holomorphic differentials that are not $0$. @fig:sdf-opening shows the first one, $dz$ on a torus. Its integrals along the loops of the torus give back the lattice. This chapter studies differentials through their zeros, poles, residues and integrals. The Riemann-Roch theorem and the Abel-Jacobi theorem are built on them.

::: figure fig:sdf-opening {fig=g6-sdf-opening width=0.9}
The differential $dz$ on a torus. Each arrow is the tangent vector $v$ with $dz(v) = 1$, up to a common scale. (a) In a parallelogram of the lattice the arrows are all equal, so they match along the glued sides. (b) On the torus they form a field of tangent vectors without zeros. The torus in space changes lengths, so the arrows look unequal there.
:::

Section 3.1 works out four differentials in charts, and Sections 3.2 and 3.3 give the general definitions and more examples. Sections 3.4 to 3.6 count zeros and poles, integrate along loops, and prove the residue theorem. Section 3.7 defines the star operator and the inner product of $1$-forms, which Chapter 4 needs.

## Goals

After this chapter you can:

- split a $1$-form into its two types, and compute $\partial$ and $\bar{\partial}$ in a chart;
- change the chart of a differential, and find its zeros, poles and residues, also at the points over $\infty$;
- write $g$ linearly independent holomorphic differentials on $y^2 = h(x)$ and on a smooth plane curve of genus $g$;
- explain why a period depends only on a homology class, and compute periods by the arithmetic-geometric mean and with the Go package `periods`;
- use the residue theorem to exclude functions with given poles;
- compute $\star \omega$ and $\| \omega \|^2$, and prove $\dim \Omega(X) \leq g$ on a compact surface.

## Prerequisites

From Chapter 1 you need charts and orders (@def:rsurf-complex-chart, @eq:rsurf-order), the identity theorem (@prop:rsurf-identity), @thm:rsurf-compact-constant, plane curves (@thm:rsurf-affine-curve, @thm:rsurf-projective-curve) and the surface $y^2 = x^5 - 1$ with @eq:rsurf-second-chart. From Chapter 2 you need the multiplicities and the degree of a holomorphic map (@def:brc-multiplicity, @thm:brc-degree), the Riemann-Hurwitz formula (@thm:brc-riemann-hurwitz), and the genus of $y^2 = h(x)$ and of a smooth plane curve (@prop:brc-hyperelliptic-genus, @prop:brc-plane-curve-genus). From G4 you need differential forms, the exterior derivative (@def:dfm-k-form, @def:dfm-exterior-derivative), Stokes's theorem (@thm:stk-stokes) and de Rham's theorem (@thm:drc-de-rham). From G5 you need $H_1$ and the Hurewicz theorem (@thm:shom-hurewicz). From N5 you need the Wirtinger derivatives (@def:hol-wirtinger), residues (@def:res-residue, @thm:res-residue-theorem) and the arithmetic-geometric mean (@def:ell-agm, @thm:ell-agm-period). From A2 you need the Hodge star (@def:wedge-hodge-star).
