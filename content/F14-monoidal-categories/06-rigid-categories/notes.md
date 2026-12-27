---
title: Notes
---

## History

Kelly and Laplaza proved in 1980 what the free compact closed category on a category is [@kellylaplaza1980]. Freyd and Yetter studied strict pivotal categories in 1989 [@freydyetter1989; @barrettwestbury1999]. Barrett and Westbury introduced spherical categories [@barrettwestbury1999].

Temperley and Lieb met the relations @eq:rgpv-tl-relations in 1971, when they solved models on planar lattices [@temperleylieb1971]. Jones found the same relations independently in his work on subfactors [@jones1983], and he defined a polynomial of knots with them [@jones1985]. The normal words @eq:rgpv-normal are due to him, and Wenzl introduced the idempotents of @exr:rgpv-idempotent [@ridoutsaintaubin2014]. Kauffman saw the algebra as an algebra of pictures, and he computed the polynomial of Jones by the sum in @fig:rgpv-bracket [@kauffman1987; @abramsky2009].

Bennett and five others described teleportation in 1993 [@bennettetal1993]. Abramsky and Coecke formulated it in compact closed categories in 2004 [@abramskycoecke2004]. Joyal, Street and Verity defined a trace as an extra structure, for categories that need not have duals [@joyalstreetverity1996].

## Where it goes

Chapter 9 finds duals and pivotal structures for the modules of a Hopf algebra from its antipode. Chapter 10 uses @thm:rgpv-transformation-iso and @lem:rgpv-generator to find a finite group again from its representations.

## Mathlib

Mathlib [@mathlib2026] has `ExactPairing`, `HasRightDual` and `RigidCategory`, with the names of the sides as in @pit:rgpv-sides. Mates are `rightAdjointMate`, the adjunctions are `tensorLeftAdjunction` and `tensorRightAdjunction`, and @prop:rgpv-braided-duals is in the file `Rigid/Braided.lean`. We found no pivotal categories, categorical traces or planar matchings there.

## Other books

[@etingof2015] has duals in Section 2.10 and tensor categories in Chapter 4. Section 4.7 there treats traces. Its left trace is our right trace, and its spherical categories are defined by $\dim V = \dim V^*$. [@heunenvicary2019] develops duals and teleportation in pictures. [@delignemilne1982] treats symmetric rigid categories and functors to vector spaces. Its Proposition 1.17 is the symmetric case of @prop:rgpv-unit-simple.
