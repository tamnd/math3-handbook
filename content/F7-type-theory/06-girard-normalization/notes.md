---
title: Notes
---

## History

Tait introduced reducibility in 1967 to prove that the terms of Gödel's System T normalize [@tait1967], the method of Chapter 2. Girard extended it to System F in a talk at the Second Scandinavian Logic Symposium, published in 1971 [@girard1971]. There he defined the reducibility candidates, read $\forall X$ as an intersection over all of them, and used the result to prove cut elimination for second-order arithmetic. The same paper extended Gödel's interpretation to second-order arithmetic, as its title says. His thesis of 1972 extended the method to System F$\omega$, gave in full the interpretation of second-order arithmetic in System F behind @thm:girsn-unprovable, and characterized the functions that the terms define [@girard1972].

The function of @prop:girsn-ackermann goes back to Ackermann's function of three arguments [@ackermann1928]. The form of two arguments in @def:prec-ackermann comes from Péter and Robinson [@peter1935; @robinson1948].

Gallier compared the conditions that different authors put on candidates, for System F and its extensions [@gallier1990]. @exr:girsn-gallier1990 follows one of these comparisons, with saturated sets.

## Where it goes

Chapter 7 states the strong normalization of the calculus of constructions, whose proofs extend the candidates of this chapter. Chapter 10 returns to the impredicativity of `Prop`, which made the definitions of @sec:girsn-lean possible. Chapter 13 places Girard's theorem among the results that measure the strength of a type theory by the arithmetic that proves it consistent.

## Other books

[@girard1989] gives the proof of this chapter in Girard's own form, with the conditions CR1 to CR3. It also gives the representation theorem in outline. [@gallier1990] is a long survey of the variants of the method for System F and its extensions.
