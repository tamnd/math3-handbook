---
title: Notes
---

## History

Hakim studied toposes with a sheaf of rings, toposes ringed in local rings, and the spectrum of such a ringed topos [@hakim1972]. Section 10.7 meets toposes ringed in local rings again. Makkai and Reyes gave an early full account of geometric and coherent logic, of the syntactic site, and of the classifying topos of a theory [@makkaireyes1977]. Their book also proves the completeness theorem for coherent logic.

Barr showed that each Grothendieck topos receives a surjection from a topos of sheaves on a complete Boolean algebra [@barr1974]. So a geometric sequent that holds in all Boolean models is provable, even when the theory has no model in sets. Butz and Johnstone showed which full first-order theories have a classifying topos, and built it for them. Their Example 6.2 is the Sierpiński topos of @exr:clto-sierpinski [@butzjohnstone1997]. Butz and Moerdijk showed that each topos with enough points is the classifying topos of a topological groupoid [@butzmoerdijk1998]. In the language of this chapter, the groupoid has the models of a theory as its points and their isomorphisms as its arrows.

Caramello made the Morita equivalences of Section 10.9 into a method. Two theories with one classifying topos are linked by each invariant of the topos, and her book develops these bridges with many examples [@caramello2017]. Breiner built a spectrum of a first-order theory, in analogy with the spectrum of a ring, and he uses products of toposes on the way [@breiner2014].

## Where it goes

F8 treats the models of first-order theories, and the Fraïssé limits there give more toposes like those of @exr:clto-dlo and @thm:clto-schanuel. In G13 the structure sheaf of a scheme is a local ring in the sense of @thm:clto-local-rings. A locally ringed space is a space with a model of this theory in its sheaves. F23 treats theories whose models form higher groupoids. Chapter 11 builds a topos that is not a Grothendieck topos, so it classifies no geometric theory. Chapter 12 records that Mathlib has no classifying topos yet.

## Other books

[@maclanemoerdijk1992] treats the classifying toposes of rings and of local rings in Chapter VIII, and geometric logic with its classifying toposes in Chapter X. [@johnstone2002] treats geometric logic, syntactic sites and classifying toposes in full in Parts D1 to D3. [@caramello2017] starts from the classifying topos and develops the method of bridges. [@makkaireyes1977] treats categorical logic in the language of model theory.
