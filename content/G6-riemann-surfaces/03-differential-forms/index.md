---
title: Differential forms on a surface
---

A function can be evaluated at the points of a surface, and a differential $f(z) \, dz$ can be integrated along its paths. On a compact Riemann surface the holomorphic functions are the constants, but there can be holomorphic differentials that are not $0$. @fig:sdf-opening shows the first one, $dz$ on a torus. Its integrals along the loops of the torus give back the lattice. This chapter studies the differentials on a surface through their zeros, poles, residues and integrals. They are the tool that the Riemann-Roch theorem and the Abel-Jacobi theorem are built on.

::: figure fig:sdf-opening {fig=g6-sdf-opening width=0.9}
The differential $dz$ on a torus. Each arrow is the tangent vector $v$ with $dz(v) = 1$, up to a common scale. (a) In a parallelogram of the lattice the arrows are all equal, so they match along the glued sides. (b) On the torus they form a field of tangent vectors without zeros. The torus in space changes lengths and angles, so the arrows look unequal there.
:::

Section 3.1 works out four differentials in charts. Section 3.2 splits the forms of G4 into the types $(1, 0)$ and $(0, 1)$ and the exterior derivative into $\partial + \bar{\partial}$. Section 3.3 defines holomorphic and meromorphic differentials and writes down $g$ independent holomorphic ones on hyperelliptic surfaces and on smooth plane curves. Section 3.4 proves that a meromorphic differential has $2g - 2$ more zeros than poles. Section 3.5 integrates differentials along loops and computes periods, one of them by the arithmetic-geometric mean of Gauss. Section 3.6 proves the residue theorem on a compact surface. Section 3.7 defines the star operator and the inner product of $1$-forms, which Chapter 4 needs.

## Goals

After this chapter you can:

- split a $1$-form into its parts of type $(1, 0)$ and $(0, 1)$, and compute $\partial$ and $\bar{\partial}$ in a chart;
- change the chart of a differential, and find its zeros, poles and residues, also at the points over $\infty$;
- write $g$ linearly independent holomorphic differentials on $y^2 = h(x)$ and on a smooth plane curve of genus $g$;
- compute the genus of a surface from the zeros and poles of one differential;
- explain why the period of a closed form depends only on a homology class, and compute periods by the arithmetic-geometric mean and with the Go package `periods`;
- prove the residue theorem on a compact surface, and use it to exclude functions with given poles;
- compute $\star \omega$ and $\| \omega \|^2$, and prove that a compact surface of genus $g$ has at most $g$ independent holomorphic differentials.

## Prerequisites

From Chapter 1 you need charts and orders (@def:rsurf-complex-chart, @eq:rsurf-order), the identity theorem (@prop:rsurf-identity) and constant functions on compact surfaces (@thm:rsurf-compact-constant). You also need plane curves (@thm:rsurf-affine-curve, @thm:rsurf-projective-curve) and the surface $y^2 = x^5 - 1$ with @eq:rsurf-second-chart. From Chapter 2 you need the multiplicities and the degree of a holomorphic map (@def:brc-multiplicity, @thm:brc-degree), the Riemann-Hurwitz formula (@thm:brc-riemann-hurwitz), and the genus of $y^2 = h(x)$ and of a smooth plane curve (@prop:brc-hyperelliptic-genus, @prop:brc-plane-curve-genus). From G4 you need differential forms, the exterior derivative (@def:dfm-k-form, @def:dfm-exterior-derivative), Stokes's theorem (@thm:stk-stokes) and de Rham's theorem (@thm:drc-de-rham). From G5 you need $H_1$ and the Hurewicz theorem (@thm:shom-hurewicz). From N5 you need the Wirtinger derivatives (@def:hol-wirtinger), residues (@def:res-residue, @thm:res-residue-theorem) and the arithmetic-geometric mean (@def:ell-agm, @thm:ell-agm-period). From A2 you need the Hodge star (@def:wedge-hodge-star).
