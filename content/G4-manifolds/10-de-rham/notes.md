---
title: Notes
---

## History

Poincaré defined the Betti numbers of a manifold in his Analysis Situs of 1895 [@poincare1895]. He named them after Betti, who had counted the cuts that a surface admits. In the same memoir he stated the duality $b_k = b_{n-k}$ for a closed oriented manifold. His first proof had gaps, and he gave a second proof with dual cell complexes in the complements that followed.

Cartan studied the integrals of invariant forms on compact homogeneous spaces, among them the compact Lie groups, in 1929 [@cartan1929]. He conjectured that the closed forms modulo the exact forms give the Betti numbers, and that a closed form whose periods are $0$ is exact. De Rham proved these statements in his thesis of 1931 [@derham1931], with triangulations and the periods of forms (@exr:drc-derham1931). The name "de Rham cohomology" came later, when the cohomology theories of the 1930s and 1940s were compared.

Brouwer defined the degree of a map between manifolds of the same dimension in 1911, and proved that it does not change under homotopy [@brouwer1911]. With it he extended the hairy ball theorem from $S^2$ to all even spheres. Hopf proved in 1927 that the sum of the indices of a vector field is the Euler characteristic [@hopf1927]. A year before, he had shown that the degree of the Gauss map of a hypersurface of even dimension is half the Euler characteristic, the integer of @sec:drc-link-g3 [@hopf1926].

Weil gave the proof of the de Rham theorem with a good cover in 1952 [@weil1952], through the double complex of forms on the intersections of the open sets. Bott and Tu made this method the base of their book [@bott1982], which proves finiteness, Künneth, Poincaré duality and the de Rham theorem by one induction on a good cover (@exr:drc-bott1982).

## Where it goes

Chapter 11 treats distributions and foliations, where closed forms reappear: a plane field $\ker\theta$ is integrable when $\theta \wedge d\theta = 0$. Chapter 12 states that the de Rham groups of a compact connected Lie group come from its invariant forms, as Cartan found, and computes them for $T^n$ and $S^3$. The Hodge theorem says that each class of a compact Riemannian manifold has exactly one harmonic form. G8, on Riemannian geometry, states it and proves that each class has at most one. The planned volume G15 proves the rest. G11 uses the de Rham classes of curvature forms, the characteristic classes, and the generalization of @eq:drc-gauss-bonnet-class to all even dimensions.

## Other books

[@lee2013, Chapters 17 and 18] is the closest source. Chapter 17 proves homotopy invariance, Mayer-Vietoris, the top degree cohomology and the degree theory. Chapter 18 proves the de Rham theorem with singular chains. [@bott1982] goes further, with compact supports, the Thom isomorphism and spectral sequences. [@tu2011, Chapters 24 to 26] is a shorter path to Mayer-Vietoris. [@guillemin1974, Chapter 3] treats the degree through intersection theory, and [@milnor1965] proves the hairy ball theorem and the degree formula in a few pages. [@hatcher2002] treats the singular and simplicial homology of @alg:drc-betti.

Mathlib states the constancy of a function with derivative $0$ as `IsOpen.is_const_of_deriv_eq_zero` (@exr:drc-lean) and `isLocallyConstant_of_fderiv_eq_zero`, with `IsLocallyConstant.apply_eq_of_isPreconnected` for connected sets [@mathlib2026]. It has homotopies of continuous maps as `ContinuousMap.Homotopy`, and singular homology as `AlgebraicTopology.singularHomologyFunctor`. Mathlib does not yet have the de Rham groups of a manifold.
