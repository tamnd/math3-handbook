---
title: Notes
---

## History

Godement used a monad in his book on sheaves, under the name "standard construction", to build resolutions of sheaves [@godement1958]. Huber showed in 1961 that every adjunction gives a monad. In 1965 Eilenberg and Moore [@eilenbergmoore1965] and Kleisli [@kleisli1965] showed independently that every monad comes from an adjunction. Eilenberg and Moore used the algebras, and Kleisli used the free algebras. The name "triple" was common for a monad until the 1980s, and some authors still use it.

Beck proved the monadicity theorem in his thesis of 1967 [@beck1967], which circulated for decades before it was printed. Manes found the ultrafilter monad and proved that its algebras are the compact Hausdorff spaces [@manes1969]. So the compact Hausdorff spaces are the algebras of a monad on $\mathsf{Set}$, although no bound on the arity of their operations suffices. Moggi proposed monads as a model of programs with effects [@moggi1991], and Wadler made them a method of functional programming [@wadler1995]. Haskell adopted the `Monad` class soon after, and Lean took it from there.

## Where it goes

Chapter 9 studies additive and abelian categories, where the coequalizers of this chapter become cokernels. Chapter 10 shows that a monad is a monoid object in the category of endofunctors, with composition as the product, which makes precise the analogy of @sec:mnd-examples. Algebras for a monad on $\mathsf{Set}$ also give the varieties of universal algebra: groups, rings and modules, as @prop:mnd-grp-monadic shows.

The package `monad` checks the laws of a monad on finite sets by @alg:mnd-laws and composes Kleisli morphisms by @alg:mnd-kleisli. It lists the algebras of a monad on a finite set by @alg:mnd-algebras, and the ultrafilters of a finite set by @alg:mnd-ultrafilter. Its tests check the maybe, power set and group action monads. They find the $4$ monoid structures on a $2$-set as list algebras, $2$ up to isomorphism. They also check a Kleisli composite of partial maps on a $4$-set, the $3$ ultrafilters of a $3$-set and a program in the state monad.

## Mathlib

In Mathlib [@mathlib2026] a monad is `CategoryTheory.Monad`, with the fields `η` and `μ` and the laws `assoc`, `left_unit` and `right_unit`, and a comonad is `CategoryTheory.Comonad`. @thm:mnd-from-adjunction is `Adjunction.toMonad` and `Adjunction.toComonad`. An algebra is `Monad.Algebra` and its morphisms are `Monad.Algebra.Hom`. The adjunction of @thm:mnd-eilenberg-moore is `Monad.adj`, between `Monad.free` and `Monad.forget`. The Kleisli category is `CategoryTheory.Kleisli`, with the adjunction `Kleisli.Adjunction.adj`. The comparison functor is `Monad.comparison`, and a monadic functor is the class `MonadicRightAdjoint`. @thm:mnd-beck is `Monad.monadicOfCreatesGSplitCoequalizers`, with the converse `Monad.createsGSplitCoequalizersOfMonadic`. A split coequalizer is `CategoryTheory.IsSplitCoequalizer`.

## Other books

[@maclane1998, Chapter VI] treats monads, algebras, the comparison functor and Beck's theorem, and proves that compact Hausdorff spaces are monadic over sets. [@riehl2016, Chapter 5] gives many examples and a proof of the monadicity theorem with the same steps as @thm:mnd-beck.
