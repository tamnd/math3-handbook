---
title: Notes
---

## History

J. H. C. Whitehead studied equations in semisimple Lie algebras in 1936 [@whitehead1936] and in 1937 [@whitehead1937]. The two lemmas of @sec:lieh-whitehead have his name. Chevalley and Eilenberg defined the cohomology of a Lie algebra by @eq:lieh-ce in 1948, in a paper that starts from Lie groups [@chevalleyeilenberg1948]. The splitting of the radical is older: E. E. Levi's paper is from 1905 [@levi1905], and Wedderburn's paper on algebras is from 1908 [@wedderburn1908].

Hochschild introduced his groups in 1945 [@hochschild1945]. Gerstenhaber connected them with the deformations of rings in 1964 [@gerstenhaber1964]. The theorem on differential forms is from 1962 [@hochschildkostantrosenberg1962]. See also [@weibel1999].

## Where it goes

Chapter 10 has a spectral sequence for a normal subgroup, and there is one of the same form for an ideal of a Lie algebra. For a compact connected Lie group the real cohomology of its Lie algebra is that of the space, which explains the group $H^3(\mathfrak{sl}_2, k)$. Deformations of varieties and of complex manifolds follow the same scheme, with first order deformations in one group and obstructions in the next. Hochschild homology is the start of cyclic homology [@loday1998].

Mathlib [@mathlib2026] has `UniversalEnvelopingAlgebra`, extensions of Lie algebras in `LieAlgebra.Extension`, and separable algebras as `Algebra.IsSeparable` for fields. `LieModule.Cohomology` has cochains of low degree. We found no Hochschild cohomology.

## Other books {#sec:lieh-other-books}

Weibel [@weibel1994, Chapters 7 and 9] has both theories. Jacobson [@jacobson1962] proves the theorems on Lie algebras with explicit cocycles. Loday [@loday1998] is the reference for Hochschild homology. Compare the signs of @eq:lieh-ce first.
