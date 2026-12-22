---
title: Notes
---

## History

Stone announced the theorem in 1930, in a note on operational methods and group theory in Hilbert space, and published the proof in 1932 [@stone1932b]. His book of the same year develops the theory of unbounded self-adjoint operators that the proof needs [@stone1932]. In the same volume of the Annals, von Neumann showed that a weakly measurable unitary group on a separable space is already strongly continuous, so that measurability is enough for the theorem [@vonneumann1932c]. Bochner's theorem on positive definite functions appeared in 1932 too, and @exr:ston-stone-announcement derives the theorem from it.

Wiener proved the theorem on atoms in his book on the Fourier integral, as a statement about the Fourier-Stieltjes transform of a measure [@wiener1933]. Ruelle used it to characterize bound states and scattering states by their motion, for Hamiltonians with a compactness property of the kind in @exr:ston-ruelle [@ruelle1969]. Amrein and Georgescu gave the time-mean form for a compact operator $K$ [@amreingeorgescu1973], and Enss made the theorem a tool of scattering theory, in his proof of asymptotic completeness for short-range potentials [@enss1978]. Reed and Simon named the theorem after these four authors.

For matrices the product formula goes back to Lie. Trotter proved it for strongly continuous contraction semigroups on a Banach space whose generators have a sum that generates a semigroup [@trotter1959]. Kato later proved the version for the form sum of two positive self-adjoint operators, which @sec:ston-trotter states without proof. Strang analysed the symmetric splitting for difference schemes in 1968. Cooper's theorem on semigroups of isometries, quoted in @exr:ston-half-line, is from 1947.

## Where it goes

Chapter 6 builds self-adjoint operators from forms and studies the heat semigroups $e^{-tA}$, for which @prop:ston-euler and @eq:ston-fractional are the first tools. Chapter 7 proves the Kato-Rellich theorem, which makes @thm:ston-trotter apply to $-\Delta + V$ for unbounded $V$. Chapter 10 uses the dilation group of @prop:ston-dilation for the virial theorem, and Chapter 12 builds scattering theory on the time evolution and on the RAGE theorem. The products of @sec:ston-trotter become path integrals in the probability volumes of the P shelf, through the formula of Feynman and Kac.

## Other books

[@reedsimon1972, Sections VIII.4 and VIII.8] proves Stone's theorem through the resolvent and the Trotter product formula as in @thm:ston-trotter. [@reedsimon1979, Section XI.17] describes the method of Enss, and the appendix to that section proves the RAGE theorem. [@teschl2014, Chapter 5] treats Stone's theorem, the RAGE theorem and the Trotter formula together, close to the order of this chapter. [@schmudgen2012, Chapter 6] covers unitary groups and contraction semigroups, with the invariant-domain criterion for cores.

Mathlib has the exponential `NormedSpace.exp` in Banach algebras, and `selfAdjoint.expUnitary` sends a self-adjoint element of a C*-algebra to the unitary $e^{ia}$, with the group law `Commute.expUnitary_add` for commuting elements; @exr:ston-exp-unitary uses both. These cover bounded generators only. Mathlib has no strongly continuous unitary groups with unbounded generators and no Stone's theorem [@mathlib2026].
