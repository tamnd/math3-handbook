---
title: Notes
---

## History

Coquand and Huet defined the calculus of constructions [@coquand1988], and Coquand and Paulin added inductive types to it, each with its constructors and its recursor [@coquand1990]. Paulin-Mohring set out the rules of inductive definitions in Coq, with the restrictions on elimination from `Prop` [@paulinmohring1993]. Werner proved strong normalization for the calculus of constructions with inductive types and strong elimination of the small ones, and confluence with η on typed terms [@werner1994]. Giménez gave the guard condition for fixpoints in the calculus of constructions, and translated guarded fixpoints to recursors [@gimenez1995].

Lean 4 has a kernel with recursors, no cumulativity and proof irrelevance by definition [@demoura2021]. Carneiro set out the rules of the kernel of Lean 3, built a model that proves it consistent, and showed that its definitional equality is not transitive and is undecidable [@carneiro2019]. Abel and Coquand built a typed term with no normal form in a theory with an impredicative sort `Prop` of propositions and a proof-irrelevant equality, which refuted a conjecture of Werner [@abel2020].

## Where it goes

Chapter 10 builds the hierarchy of universes, the impredicative `Prop` and the rule that says which propositions eliminate into every sort, and runs the paradox of a type of all types. Chapter 11 reads equality as an inductive family. Chapter 12 reads the kernel of Lean 4, with its expressions, its checks of definitional equality and its quotient types, and extends the kernel of this chapter to the declarations that Lean exports.

## Other books

[@avigad2024tpil] presents the inductive types of Lean 4, mutual and nested types, and the recursors that the kernel makes. [@nederpelt2014] climbs the λ-cube to the calculus of constructions and adds definitions and the δ-steps, as in @sec:cic-rules.
