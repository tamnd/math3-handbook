---
title: Notes
---

## History

Poincaré stated the duality $b_k = b_{n-k}$ for closed orientable manifolds in his Analysis situs of 1895 [@poincare1895]. Heegaard criticised the proof and the definitions in 1898. Poincaré answered in his first complement of 1899 with the dual cells of Section 11.1, and he compared the incidence matrices of a triangulation and of its dual [@poincare1899b]. The torsion coefficients followed in his second complement, and with them the duality of torsion in the degrees $k$ and $n - k - 1$ that @cor:pdual-betti-symmetry proves.

Veblen's Colloquium lectures of 1922 gave the first systematic account of the combinatorial theory, with duality for manifolds that are given by complexes [@veblen1922]. In the same year Alexander proved a duality for the complement of a complex in a sphere, which extends the separation theorem of Jordan and Brouwer [@alexander1922]. Lefschetz built the intersection of cycles in 1926, extended duality to manifolds with boundary, and used it to count fixed points [@lefschetz1926]. De Rham proved in 1931 that the periods of closed forms give the real cohomology of a smooth manifold [@derham1931], the theorem of Section 11.7.

The cap product appeared with the cup product in Whitney's paper of 1938 [@whitney1938b]. The proof of Section 11.5, by compact supports and induction over open sets, works for topological manifolds that have no triangulation.

## Where it goes

Chapter 12 counts fixed points with traces. On a closed oriented manifold the Lefschetz number of a map is the intersection number of its graph with the diagonal, by duality on $M \times M$. G6 uses the intersection form on $H_1$ of a closed surface for the periods of holomorphic forms. Differential topology defines the degree and the intersection numbers of submanifolds by transversality, and identifies them with the pairings of this chapter. The Thom isomorphism of a vector bundle generalizes @thm:pdual-duality, and the signature of the intersection form is a characteristic number of a $4$-manifold.

In Mathlib [@mathlib2026], the determinant is `Matrix.det` and nondegenerate bilinear forms are `LinearMap.BilinForm.Nondegenerate`. The orientations of a real vector space, the local picture of @def:pdual-orientation, are `Orientation`. Singular cohomology, the cap product, the fundamental class and Poincaré duality are not yet in Mathlib.

## Other books

Hatcher [@hatcher2002, Section 3.3] proves duality with compact supports, as this chapter does, and treats orientations with the cover $M_R$. Bredon [@bredon1993, Chapter VI] treats the cap product and duality, with the intersection product and the Lefschetz fixed point theorem in the same chapter.
