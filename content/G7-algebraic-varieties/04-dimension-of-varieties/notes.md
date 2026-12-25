---
title: Notes
---

## History

In 1882 Leopold Kronecker sorted the solutions of a system of equations by the number of their free parameters, with his method of elimination [@kronecker1882]. In the same work he proved a theorem that says in modern language that $n + 1$ hypersurfaces are enough for every algebraic set in $\mathbb{P}^n$ [@hartshornepolini2021]. The definition by chains of prime ideals is due to Wolfgang Krull. He proved the principal ideal theorem in 1928 [@krull1928b]. In geometry it is @thm:vdim-hypersurface.

Claude Chevalley defined constructible sets and proved in the seminar of Henri Cartan in 1955 that the image of a constructible set is constructible [@chevalley1955]. This is @prop:vdim-image. Serge Lang and André Weil estimated the number of the points of a variety over a finite field in 1954 [@langweil1954]. David Eisenbud and Graham Evans proved in 1973 that $n$ hypersurfaces are enough for every algebraic set in $n$-space [@eisenbudevans1973]. @exr:vdim-n-hypersurfaces gives the proof for $\mathbb{P}^n$.

## Where it goes

Chapter 5 compares the dimension of a variety with the dimension of its tangent spaces, and it uses @thm:vdim-hypersurface-model. Chapter 7 defines the degree of a projective variety and computes the degrees of the components of a cut by a hypersurface. Chapter 10 uses @thm:vdim-fibres and @thm:vdim-irreducible for linear subspaces, and it shows that every cubic surface contains a line. Chapter 11 starts from such a line and finds all $27$ lines of a smooth cubic surface. A7 has the algebra behind this chapter: @thm:nlst-dimension for the chains and @thm:kpit-height for several equations.

For schemes the definition of a finite morphism is the same, with the spectrum of a ring in the place of an affine variety. There a proper morphism with finite fibres is finite, and @prop:vdim-finite-fibres is a special case.

In Mathlib [@mathlib2026] `topologicalKrullDim` is the dimension of a topological space by chains of irreducible closed subsets. The dimension of a polynomial ring over a Noetherian ring is `MvPolynomial.ringKrullDim_of_isNoetherianRing`, and the principal ideal theorem is `Ideal.height_le_one_of_isPrincipal_of_mem_minimalPrimes`.

## Other books

Shafarevich treats finite morphisms and dimension in Chapter I, Sections 5 and 6 [@shafarevich2013]. Harris has many examples in Lectures 11 and 12, among them determinantal varieties and incidence varieties [@harris1992]. Mumford proves the theorem on the dimension of fibres in Chapter I, Section 8 [@mumford1999]. Reid defines the dimension by tangent spaces and proves in Section 6 that it is the transcendence degree of the function field [@reid1988].
