---
title: Notes
---

## History

Dependent types entered proof checking with Automath, the language that de Bruijn began in Eindhoven in 1967 [@debruijn1970]. Martin-Löf made the Π-types and Σ-types of this chapter the core of a theory of constructive mathematics [@martinlof1975; @martinlof1984]. His first theory had a type of all types, and Girard showed that it is inconsistent [@girard1972]. The theory of 1975 has a sequence of universes in its place, the plan that Lean follows.

Coquand and Huet joined the dependent types of Automath with the impredicative quantifier of System F in the calculus of constructions [@coquand1988]. Barendregt set the eight systems at the corners of the λ-cube [@barendregt1991]. Berardi and Terlouw gave the general form with sorts, axioms and rules, as Barendregt reports in his survey, which also proves the properties of @lem:dept-pts-basic for every pure type system [@barendregt1992].

Normalization by evaluation began with Berger and Schwichtenberg, who normalized simply typed terms by an inverse of evaluation [@berger1991]. Coquand used values with closures and the read back to check conversion in a dependent type theory [@coquand1996], the plan of the checker of this chapter. The two modes of bidirectional checking were made popular by the local type inference of Pierce and Turner [@pierce2000]. Dunfield and Krishnaswami survey the method, with its soundness and completeness [@dunfield2021].

## Where it goes

Chapter 8 adds inductive types such as `Nat` and `Vec`, and Chapter 9 joins them to the calculus of constructions. Chapter 10 studies the universes of Lean, Chapter 11 the identity type, and Chapter 12 the kernel of Lean and its definitional equality.

## Other books

[@nederpelt2014] climbs the λ-cube one corner at a time, with derivations in full. [@barendregt1992] proves the theory of pure type systems in full.
