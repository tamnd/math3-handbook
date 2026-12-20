---
title: Notes
---

## History

Bénabou defined categories with a multiplication in 1963. In the same year Mac Lane stated the pentagon and the hexagons and proved that they imply all the other diagrams [@maclane1963natural]. Kelly showed in 1964 that some of Mac Lane's axioms follow from the others, which left the pentagon and the triangle of @def:mcc-monoidal.

Eilenberg and Kelly defined closed categories in 1966, with the internal hom as a functor of two variables [@eilenbergkelly1966]. Lawvere put adjoint functors at the base of logic, and he read the exponential of a cartesian closed category as implication [@lawvere1969]. Lambek showed in the following years that the typed $\lambda$-calculus and cartesian closed categories describe the same thing, and his book with Scott gives the full account [@lambek1986].

## Where it goes

The volume F14 develops monoidal categories: string diagrams, Hopf algebras as monoid objects, braidings from the braid groups and enriched categories. Chapter 12 returns to presheaves, on the open sets of a space. The volume F10 studies toposes, which are cartesian closed. The volume A6 proves the closed structure of modules over a commutative ring, the tensor-Hom adjunction.

The package `monoidal` implements @alg:mcc-kronecker, @alg:mcc-pentagon and @alg:mcc-curry. Its tests check the swap of $\mathbb{Q}^2 \otimes \mathbb{Q}^3$, the pentagon on the dimensions $1$, $2$, $2$ and $3$, and the $81$ maps from a set of $4$ elements to a set of $3$.

## Mathlib

In Mathlib [@mathlib2026] a monoidal category is the class `MonoidalCategory`, with `tensorObj`, `tensorUnit`, `associator`, `leftUnitor` and `rightUnitor`. The axioms are `MonoidalCategory.pentagon` and `MonoidalCategory.triangle`. The coherence theorem is in the free monoidal category `FreeMonoidalCategory`, where `FreeMonoidalCategory.subsingleton_hom` says that there is at most one morphism between two words. Lax and strong monoidal functors are `Functor.LaxMonoidal` and `Functor.Monoidal`.

Braided and symmetric categories are `BraidedCategory` and `SymmetricCategory`. A monoid object is `MonObj`, and @thm:mcc-endofunctor-monads is `Monad.monadMonEquiv`. A closed monoidal category is `MonoidalClosed`, with `ihom`, `ihom.adjunction` and `ihom.ev`. The vector spaces of @thm:mcc-vect-closed give `ModuleCat.monoidalClosedHomEquiv`.

Mathlib has no separate class for a cartesian closed category. It uses `CartesianMonoidalCategory`, the monoidal structure of products, together with `MonoidalClosed`, and an exponentiable object is `Closed`. The instances are `Cat.cartesianClosed`, the closed structure of `Type`, and `FunctorToTypes.monoidalClosed` for @thm:mcc-presheaf-ccc. Distributivity is `isMonoidalDistrib.of_symmetric_monoidal_closed`.

## Other books

[@maclane1998, Chapters VII and XI] treats monoidal categories, coherence, monoid objects and closed categories. [@lambek1986, Part I] proves the equivalence of typed $\lambda$-calculi and cartesian closed categories.
