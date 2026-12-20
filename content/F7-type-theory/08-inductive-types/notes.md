---
title: Notes
---

## History

Gödel defined System T in 1958, in the paper that gave his Dialectica interpretation of arithmetic [@godel1958]. Tait proved that its terms normalize, with the method of Chapter 2 [@tait1967]. Martin-Löf stated the rules of each type of his theory as formation, introduction, elimination and equality, and added the W-types of well-founded trees [@martinlof1984].

Coquand and Paulin added inductive types to the calculus of constructions, and showed that a constructor that is positive but not strictly positive gives a contradiction there [@coquand1990]. Paulin-Mohring set out the rules of inductive definitions in Coq, with parameters, the recursor and the restrictions on elimination from `Prop` [@paulinmohring1993]. Dybjer gave a scheme for inductive families with indices, with its rules of elimination and equality [@dybjer1994]. Mendler added inductive types to the second-order λ-calculus, with conditions of positivity on the types [@mendler1991]. Lean 4 checks inductive declarations in its kernel by the rules of this chapter, and compiles recursive definitions to recursors [@demoura2021].

## Where it goes

Chapter 9 puts the declarations of this chapter into the rules of the calculus of inductive constructions, reduces nested and mutual types to plain ones, and sets Lean's recursors beside the guarded fixpoints of Coq. Chapter 10 explains which inductive propositions may eliminate into `Type`, the rule behind `Acc`. Chapter 11 reads equality as an inductive family and returns to function extensionality and the W-types, and Chapter 12 proves `funext` from the quotients of the kernel.

## Other books

[@martinlof1984] gives the rules of the W-types and of the other types of the theory. [@girard1989] treats System T, its normalization and the functions it defines, beside System F.
