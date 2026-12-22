---
title: Branched coverings and the Riemann-Hurwitz formula
---

Near each point, a nonconstant holomorphic map of Riemann surfaces looks like $z \mapsto z^k$ for some $k \ge 1$, by the local normal form @thm:rsurf-local-normal-form. Where $k = 1$ the map is a local homeomorphism. Where $k \ge 2$, the $k$ sheets over a small punctured disc join at one point (@fig:brc-opening). On a compact surface the points with $k \ge 2$ are finite in number, so the map is a covering map away from finitely many points. This chapter applies the covering spaces of G5 to such maps. The main result, the Riemann-Hurwitz formula, computes the genus of a surface from a map of it onto a simpler one.

::: figure fig:brc-opening {fig=g6-brc-opening width=0.62}
The map $z \mapsto z^3$ near $0$. On the left, the disc $|z| < 1$ is cut into three sectors of angle $2 \pi / 3$; on the right, each sector is mapped onto the whole disc $|w| < 1$ minus a ray. A point $w \ne 0$ has three preimages, one in each sector, and they meet at $0$ when $w = 0$. A small loop round $w = 0$ lifts to arcs that carry each preimage to the next one.
:::

Sections 2.1 to 2.3 set up the degree and the monodromy of a map. Section 2.4 proves the formula and applies it to hyperelliptic surfaces. Section 2.5 builds the surface of an algebraic function and finds the genus of a smooth plane curve, and Section 2.6 builds a surface from given monodromy. Section 2.7 divides a surface by a finite group, and Section 2.8 links the chapter to F6.

## Goals

After this chapter you can:

- compute the multiplicities and the degree of a holomorphic map;
- describe a branched covering by its monodromy permutations round the branch points, by hand and with the Go package `monodromy`;
- prove the Riemann-Hurwitz formula, and use it to compute the genus of $y^2 = h(x)$, of the Fermat curves and of each smooth plane curve;
- build the compact Riemann surface of an algebraic function, and a branched covering of $\mathbb{P}^1$ with given monodromy;
- divide a surface by a finite group of automorphisms, and prove that a surface of genus $g \ge 2$ has at most $84(g - 1)$ automorphisms.

## Prerequisites

From Chapter 1 you need Riemann surfaces (@def:rsurf-riemann-surface), holomorphic maps (@def:rsurf-holomorphic-map, @thm:rsurf-local-normal-form), the running surfaces (@thm:rsurf-projective-curve) and the genus (@def:rsurf-genus). From G5 you need covering spaces: lifting (@thm:covr-homotopy-lifting, @cor:covr-path-lifting, @cor:covr-simply-connected-lift), the action on a fibre and the permutations of the sheets (@lem:covr-sheets-constant, @cor:covr-permutations), and the classification (@thm:covr-classification). From G5 you also need the Euler characteristic of a CW complex and of a covering (@thm:cell-euler-invariance, @prop:cell-covering-euler), and from G4 the triangulation of a smooth surface (@thm:pou-triangulation). From N5 you need the local form of a holomorphic function (@thm:argp-local-form), the function $\wp$ (@def:ell-wp, @prop:ell-distinct-roots), and analytic continuation (@def:gz-continuation-path, @thm:gz-monodromy). From G1 you need the orbit space (@def:spq-orbit-space).
