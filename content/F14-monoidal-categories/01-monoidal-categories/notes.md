---
title: Notes
---

## History

Mac Lane defined categories with an associative product in 1963, with the pentagon and a longer list of equations for the unit [@maclane1963natural]. One year later Kelly showed that part of the list follows from the rest [@kelly1964], and @thm:mnct-kelly is his result. Eilenberg and Kelly gave the definitions of monoidal functors and of monoidal natural transformations in their long paper on closed categories [@eilenbergkelly1966].

The argument with two products appears in a paper of Eckmann and Hilton on objects with a multiplication in general categories [@eckmannhilton1962]. They had examples from topology in mind, where one product comes from the paths and the other one from the space (@exr:mnct-topological-group). Kelly studied adjoint functors between categories with a structure in 1974 [@kelly1974]. @thm:mnct-adjoint is the case of monoidal categories.

The equation @eq:mnct-cocycle is older than monoidal categories. Eilenberg and Mac Lane wrote it in their work on the cohomology of groups [@eilenbergmaclane1947]. Graded spaces with a cocycle are a standard example in the book of Etingof, Gelaki, Nikshych and Ostrik [@etingof2015, Chapter 2].

## Where it goes

Chapter 2 proves that each diagram of the maps $\alpha$, $\lambda$ and $\rho$ commutes, and that each monoidal category is equivalent to a strict one. The two equations of @thm:mnct-kelly are needed for both. Chapter 3 draws the morphisms as pictures, and the commutative monoid of scalars becomes a set of boxes that can move freely in the plane. In Chapter 5 we ask which graded spaces with a cocycle have a braiding. Chapter 10 recovers a group from the category $\operatorname{Rep}_K(G)$ together with its forgetful functor to $\mathsf{Vect}_K$.

The quotient of the 3-cocycles by the coboundaries is the third cohomology group of $G$. A10 has a chapter on the cohomology of groups, and it computes these groups for cyclic groups in all degrees. The result agrees with @exr:mnct-cyclic-classes.

## Mathlib

In Mathlib [@mathlib2026] a monoidal category is an instance of `MonoidalCategory`. The unit object is `𝟙_ C`, the associator is `α_ X Y Z`, and the unit maps are `λ_ X` and `ρ_ X`. The lemma `unitors_equal` is @eq:mnct-kelly-unit.

The structures on a functor `F` are the classes `F.LaxMonoidal`, `F.OplaxMonoidal` and `F.Monoidal`, and `NatTrans.IsMonoidal` says that a transformation is monoidal. For an adjunction, `Adjunction.rightAdjointLaxMonoidal` gives the lax structure on the right adjoint, as in part 1 of @thm:mnct-adjoint. The transport of @prop:mnct-transport for an equivalence is `Monoidal.transport`. The argument of @thm:mnct-eckmann-hilton is in the namespace `EckmannHilton`.

## Other books

[@maclane1998, Chapter VII] introduces monoidal categories with the same direction of $\alpha$, and proves the coherence theorem. [@etingof2015, Chapter 2] treats monoidal categories, functors and transformations for categories that are linear over a field, with graded spaces and cocycles as the main example. In that book the definition of the unit is different: the unit is an object $1$ with an isomorphism $1 \otimes 1 \to 1$ such that the functors $1 \otimes -$ and $- \otimes 1$ are equivalences.
