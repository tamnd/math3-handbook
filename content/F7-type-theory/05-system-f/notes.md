---
title: Notes
---

## History

Girard defined System F in his thesis of 1972 [@girard1972]. His aim was a functional interpretation of second-order arithmetic, after Gödel's interpretation of first-order arithmetic by the terms of System T. He proved that every term normalizes, by the reducibility candidates of Chapter 6, and that the functions on numerals that the terms define are the functions that second-order arithmetic proves total. The same thesis showed that a system with a type of all types is inconsistent, the paradox of Chapter 10.

Reynolds found the same calculus at the same time, from the side of programming [@reynolds1974]. He wanted one program for each polymorphic function, as in @sec:sysf-why, and a precise sense in which a program that uses an abstract type does not depend on how the type is represented. His answer came in 1983 with the relational interpretation and the abstraction theorem [@reynolds1983], in the form of @sec:sysf-parametricity. The next year he showed that System F has no model in which the types are sets and the arrow is the full function space [@reynolds1984], the theorem of @sec:sysf-impredicative and of @exr:sysf-reynolds1984. Wadler read the abstraction theorem as a source of equations from types, under the title "Theorems for free!" [@wadler1989b].

Type inference for the style of Curry was an open problem from the 1970s. Wells proved in 1994 that typability and type checking are undecidable, and published the full proof in 1999 [@wells1999]. Programming languages therefore restrict polymorphism, as ML does with the types of Hindley and Milner, or ask for annotations, as Lean does.

## Where it goes

Chapter 6 proves strong normalization for System F with Girard's reducibility candidates, and with it the consistency announced in @sec:sysf-logic. Chapter 7 adds types that depend on terms; System F is one corner of the λ-cube there. Chapter 10 returns to impredicativity, in `Prop` of Lean, and to the paradox of a type of all types. Inductive types in Chapter 8 replace the encodings of @sec:sysf-encodings by types with constructors and recursors.

## Other books

The chapters on System F of [@girard1989] give the encodings, the reducibility candidates and the representable functions, with Girard's own view of the subject. [@sorensen2006] treats System F together with second-order logic, in the setting of the Curry-Howard correspondence of Chapter 3.
