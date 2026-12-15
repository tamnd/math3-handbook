---
title: Notes
---

## History

Gottlob Frege's *Begriffsschrift* of 1879 was the first formal language for logic [@frege1879]. It had a precise syntax, with implication and negation as the connectives and with quantifiers, and rules of proof that look only at the form of the formulas. Its two-dimensional notation (@exr:plf-frege) did not survive, but its idea did: a formula is an object that we can write down and check. An English translation is in van Heijenoort's source book [@vanheijenoort1967].

Emil Post's paper of 1921 [@post1921] made the truth table a method of mathematics. He proved that the propositional part of *Principia Mathematica* derives exactly the tautologies: each theorem has the value 1 in each row of its table, and each such formula is a theorem (@exr:plf-post). The same paper studied which sets of connectives express all truth functions, the subject of Chapter 2.

The notation without parentheses of @sec:plf-unique-readability is due to Jan Łukasiewicz, and is called Polish notation after his country. Some calculators and programming languages use its mirror image, with the connective after its parts, because a machine can evaluate such strings with a stack.

## Where it goes

Chapter 2 groups the $2^{2^n}$ truth functions into normal forms and Boolean algebras, and attacks the cost of truth tables with the DPLL algorithm. Chapter 3 defines derivations, trees of formulas built by rules, and Chapter 4 proves that a formula has a derivation from $\Gamma$ exactly when $\Gamma \models \varphi$. Chapter 5 repeats the work of this chapter for first-order logic: terms and formulas with quantifiers, unique readability, induction and recursion on formulas, and the definition of truth by recursion. Chapter 11 codes formulas by numbers, so that arithmetic can speak about its own formulas; the distinction between object language and metalanguage is what that argument rests on.

In F4, formulas are an inductive type of Lean, and recursion on formulas is structural recursion, checked by the machine. F5 studies which questions about strings a program can decide.

## Other books

H. Enderton's *A Mathematical Introduction to Logic* [@enderton2001, Chapter 1] covers this chapter with the same proof of unique readability by counting parentheses, and with construction sequences as the definition of a formula. D. van Dalen's *Logic and Structure* [@vandalen2013, Chapter 2] defines formulas as the smallest closed set and proves the same principles of induction and recursion, before natural deduction.
