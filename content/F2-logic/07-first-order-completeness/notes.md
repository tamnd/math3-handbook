---
title: Notes
---

## History

K. Gödel proved the completeness theorem in 1930, for the axioms and rules of first-order logic of his time [@godel1930]. His proof brings a formula to prenex form and reduces the question to a sequence of propositional formulas (@exr:henk-godel). L. Henkin published the proof of this chapter in 1949 [@henkin1949]. Its new constants as witnesses and its model built from the terms of the language are the method that most books now follow. The same method proves completeness for other logics, as the notes of later volumes show. A. Church proved in 1936 that no effective method decides validity in first-order logic [@church1936], and A. Turing proved it independently with his machines [@turing1937].

## Where it goes

Chapter 8 draws the first consequences of the theorem. Compactness follows from it as in @exr:henk-compactness, and @cor:henk-countable-model is the first theorem of Löwenheim and Skolem. Chapter 8 also gives a second proof of compactness with ultraproducts, which does not use derivations. Chapter 9 studies complete theories, which decide each sentence as the theory $T^{*}$ of @thm:henk-lindenbaum does. Chapters 10 and 11 work in Peano arithmetic, and the comparison of @sec:henk-consequences returns there. The volume F5, Computability, proves Church's theorem, and F8, Model Theory, builds models with the method of this chapter and with the term models of other theories.

## Other books

D. van Dalen, *Logic and Structure* [@vandalen2013], proves completeness for natural deduction by Henkin's method, with witnesses and a term model as in this chapter. H. Enderton, *A Mathematical Introduction to Logic* [@enderton2001], gives the same proof for a Hilbert system. H.-D. Ebbinghaus, J. Flum and W. Thomas, *Mathematical Logic* [@ebbinghaus2021], prove it for a sequent calculus, and use the term model for theories with and without witnesses. R. M. Smullyan, *First-Order Logic* [@smullyan1968], proves completeness with analytic tableaux and Hintikka sets (@exr:henk-hintikka). There a failed search for a derivation gives the countermodel directly.
