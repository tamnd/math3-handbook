---
title: Notes
---

## History

Riemann counted the cuts that make a surface simply connected in 1857 [@riemann1857]. For a closed orientable surface this order of connectivity is twice the genus. Möbius showed in 1863 that each closed orientable surface in space is related to a sphere with handles [@mobius1863]. Listing and Möbius found the one-sided band at about the same time, and Listing generalized Euler's formula $V - E + F = 2$ to complexes in space [@listing1862].

Dehn and Heegaard wrote the article on analysis situs for the encyclopedia of Klein in 1907 [@dehn1907]. They built complexes from cells, glued the polygon of a surface, and reduced its word to a normal form by cutting and pasting, as in @sec:cw-classification. Brahana gave the first complete proof of the reduction in 1921 [@brahana1921], with the Betti numbers and the torsion coefficients as the invariants. These invariants are the rank and the torsion of the abelianization in @prop:cw-surface-groups. Kerékjártó's book of 1923 [@kerekjarto1923] was the first book on topology, and it classified the open surfaces too. Radó proved in 1925 that each surface has a triangulation [@rado1925], which removed the last gap in the classification of all closed surfaces.

Whitehead defined CW complexes in 1949 [@whitehead1949]. The C stands for closure finite: each closed cell meets only finitely many cells. The W stands for the weak topology of condition 3 of @def:cw-complex. He proved that a map between CW complexes that induces isomorphisms on all homotopy groups is a homotopy equivalence. CW complexes became the standard spaces of homotopy theory.

## Where it goes

Chapter 6 builds homology from simplices, and its first examples are the torus, $\mathbb{R}P^2$ and the Klein bottle of @sec:cw-surfaces, cut into triangles. Chapter 6 also proves that $H_1$ is the abelianization of $\pi_1$, so @prop:cw-surface-groups computes $H_1$ of each closed surface. Chapter 8 computes homology from the cells of a CW complex, with one free generator for each cell. There the counts of cells become the Euler characteristic of any finite CW complex, and $\mathbb{R}P^n$, $\mathbb{C}P^n$ and the closed surfaces are the main examples. Chapter 11 proves Poincaré duality for closed manifolds, and the surfaces of @thm:cw-classification are its first test.

In Mathlib [@mathlib2026], a CW complex in a topological space is `Topology.CWComplex`, a special case of the relative notion `Topology.RelCWComplex`. The skeleta are `RelCWComplex.skeleton` and `skeletonLT`, and the subcomplexes are `RelCWComplex.Subcomplex`. A finite complex is `RelCWComplex.Finite`, with `finite_iff_finite_cells`, and `isCompact_closedCell` is the fact of @exr:cw-lean-closed-cell. The category of spaces has its own abstract version, `TopCat.CWComplex`. The homotopy extension property of @thm:cw-hep and the classification of surfaces are not yet in Mathlib.

## Other books

Massey [@massey1991, Chapter 1] proves the classification by cutting and pasting, as this chapter does, and also treats surfaces with boundary. Hatcher [@hatcher2002, Chapter 0] introduces CW complexes with many pictures, and his Appendix proves their topological properties, among them the Hausdorff property and local contractibility. Stillwell [@stillwell1993] tells the history of the subject with the words of polygons and the groups of surfaces.
