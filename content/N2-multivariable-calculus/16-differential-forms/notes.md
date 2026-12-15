---
title: Notes
---

## History

Grassmann introduced in 1844 a product of extensive quantities that changes sign when two factors change places [@grassmann1844]. It is the algebra behind the wedge product of @def:wedge-product. Poincaré integrated expressions in several differentials over surfaces in 1887 [@poincare1887]. He derived the conditions under which such an integral depends only on the boundary curve of the surface. In our language these conditions say $d\omega = 0$.

Volterra wrote the theorems of Green, Gauss and Stokes as one formula in any dimension in two notes of 1889, and he said that the proof gives no difficulty [@volterra1889a]. In a third note of the same year he proved that the integrability conditions are also sufficient for a form to come from a form of lower degree [@volterra1889b]. This is the statement that we call the Poincaré lemma. Poincaré stated it ten years later without a proof [@poincare1899]. Samelson tells this story and argues that the lemma should carry the name of Volterra [@samelson2001].

Cartan wrote products of differentials with the rule $dx \, dy = -dy \, dx$ in 1899. In the same paper he defined the derived expression $dA_1 \, dx_1 + \dots + dA_n \, dx_n$ of a 1-form [@cartan1899]. He defined the derivative of forms of each degree in 1901 [@cartan1901]. The general formula $\int_{\partial M} \omega = \int_M d\omega$ appears in Cartan's book of 1945 [@cartan1945]. Katz describes the route from the classical theorems to this formula [@katz1979].

De Rham proved in his thesis of 1931 that on a closed manifold a closed form whose integrals over all cycles are 0 is exact [@derham1931]. He also proved that the integrals over independent cycles can take any given values. Today this result is called de Rham's theorem, and it is stated with cohomology, a word that de Rham did not use.

## Where it goes

The volume G4 Manifolds defines forms on manifolds, proves Stokes's theorem for manifolds with boundary, and builds de Rham cohomology. In this theory the closed forms modulo the exact forms measure the holes of a space, as @exr:df-annulus and @exr:df-sphere-not-exact show for the punctured plane and punctured space. In physics the electromagnetic field is a 2-form $F$ on space-time, and two of Maxwell's equations become the one equation $dF = 0$.

## Other books

[@spivak1965, Chapter 4] is the source of @sec:df-stokes-cubes: it defines singular cubes, chains and their boundaries, and proves Stokes's theorem for chains with the same steps. It also proves the Poincaré lemma with the cone operator. [@munkres1991] develops forms on $\mathbb{R}^n$ with alternating tensors before it moves to manifolds. [@hubbard2015, Chapter 6] defines forms as functions of parallelograms and links them to work, flux and mass, as in @eq:df-grad-curl-div.

In Mathlib a $k$-form on a normed space $E$ is a map `E → E [⋀^Fin k]→L[𝕜] F`, and the exterior derivative is `extDeriv`. The lemma `extDeriv_extDeriv` is @thm:d-squared-zero, and `extDeriv_pullback` is @thm:pullback-commutes-d [@mathlib2026]. For 1-forms on a convex set, the Poincaré lemma is `Convex.exists_forall_hasFDerivAt_of_fderiv_symmetric`.
