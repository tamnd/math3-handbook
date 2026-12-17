---
title: Notes
---

## History

The oldest result of the chapter is Descartes's theorem that the angle defects of a convex polyhedron add up to eight right angles, $4\pi$ in our units (@thm:ggb-descartes). It is in a short manuscript on the elements of solids from about 1630. The manuscript was lost, and it is known from a copy that Leibniz made in Paris in 1676, which was found and printed in the nineteenth century. Federico's book has the text, a translation and a commentary [@federico1982]. Descartes also has the relation between the numbers of corners, faces and plane angles that, read with care, gives $V - E + F = 2$. He did not name the edges, and he did not state the formula in this form.

Euler stated the formula $V - E + F = 2$ in a letter to Goldbach in 1750, and he published it in his Elementa doctrinae solidorum [@euler1758]. The edges are his own idea: he calls them acies, and he is the first to count them. A second paper in the same volume tries to prove the formula by cutting off the corners of the polyhedron one at a time, and this proof has gaps. Legendre gave the first complete proof in his Éléments de géométrie [@legendre1794]. He projects the polyhedron onto a sphere from an interior point and adds the areas of the spherical polygons, as in @thm:ggb-euler-polyhedra. Richeson's book tells the long story of the formula and its many proofs [@richeson2008].

Gauss proved in 1827 that the angles of a geodesic triangle add up to $\pi$ plus its integral curvature. Bonnet, in his memoir of 1848 on the general theory of surfaces, introduced the geodesic curvature of a curve on a surface and extended the theorem to any region of the type of a disc [@bonnet1848]. This is the local theorem of the last chapter. The form for a compact surface, @thm:ggb-gauss-bonnet, needs the Euler characteristic of a surface, and it came later in the century.

Möbius showed in 1863 that each closed orientable surface in space is related, by what he called an elementary relationship, to a sphere with handles [@mobius1863]. The proofs of the classification that meet modern standards use triangulations, and Radó proved in 1925 that each surface has one [@rado1925].

Poincaré, in the third part of his memoir on curves defined by differential equations [@poincare1885], studied the zeros of a vector field on a closed surface of genus $p$. He proved that nodes, foci and saddles satisfy $N + F - C = 2 - 2p$ (@exr:ggb-poincare1885). Hopf extended the theorem to manifolds of any dimension [@hopf1927]: the sum of the indices of a vector field is the Euler characteristic (@exr:ggb-hopf1927). This is why @thm:ggb-poincare-hopf carries both names.

## Where it goes

Volume G5 (Algebraic Topology) proves that the Euler characteristic of a compact surface does not depend on the smooth structure, defines it for any finite cell complex, and proves the classification of compact surfaces that this chapter states. Volume G8 (Riemannian Geometry) proves the Gauss-Bonnet theorem for compact surfaces with any Riemannian metric, not only for surfaces in $\mathbb{R}^3$, and uses it in comparison theorems. Volume G11 (Characteristic Classes) proves the theorem of Chern and Gauss and Bonnet: on a compact oriented Riemannian manifold of even dimension, the integral of a polynomial in the curvature is a multiple of the Euler characteristic. Volume D1, Chapter 13, proves Euler's formula for [[plane-graph|plane graphs]], and Volume D3, Chapter 12, uses the Euler characteristic of a surface to define the [[graph-genus|genus of a graph]]. In geometry processing the discrete theorem of @sec:ggb-discrete is used to check that a mesh is closed and to find its genus.

## Other books

[@docarmo2016, Section 4-5] has the local and the global Gauss-Bonnet theorem, regular regions, triangulations and the Euler characteristic, and the index of a vector field with the theorem of Poincaré. It states the existence of triangulations and the classification without proof, as this chapter does. [@pressley2010, Chapter 13] has the Gauss-Bonnet theorem for simple closed curves and curvilinear polygons, the Euler number of a compact surface, holonomy, and the singular points of vector fields. [@richeson2008] is a history of Euler's formula from Descartes to modern topology, with many proofs. Mathlib has the fundamental theorem of algebra as `Complex.exists_root`, which @exr:ggb-index-power proves with indices [@mathlib2026]. We found no triangulations of surfaces, no Euler characteristic of a surface, no Gauss-Bonnet theorem and no hairy ball theorem in it.
