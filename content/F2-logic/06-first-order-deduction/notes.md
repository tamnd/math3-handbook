---
title: Notes
---

## History

G. Gentzen's paper of 1935 gives the rules of natural deduction for the quantifiers together with the rules for the connectives of Chapter 3 [@gentzen1935]. The word *Eigenvariable* is his: it names the free variable of a step of ${\forall}\mathrm{I}$ or ${\exists}\mathrm{E}$, the variable that belongs to that step. In his calculus the free and the bound variables are written with different letters, and @exr:fnd-gentzen compares this with the rules of this chapter.

## Where it goes

Chapter 7 proves the converse of @thm:fnd-soundness: each consequence $\Gamma \models \varphi$ has a derivation. The proof builds a structure from the closed terms of a consistent theory. It uses the rules for equality of @sec:fnd-equality to make the quotient of the terms by the provable equations well defined, and the rules for $\exists$ to add witnesses. Chapter 8 draws the consequences for the sizes of models, and Chapter 9 uses theories and their models to study definable sets. Chapters 10 and 11 work in one theory, the arithmetic of Peano, where derivations become numbers that the theory can talk about. The volume F13, Proof Theory, studies the form of derivations, such as the subformula property of @exr:fnd-gentzen.

## Other books

D. van Dalen, *Logic and Structure* [@vandalen2013], gives natural deduction for first-order logic in the tree form of this chapter, and treats intuitionistic logic and its Kripke models, which @exr:fnd-drinker-intuitionistic uses. H. Enderton, *A Mathematical Introduction to Logic* [@enderton2001], and H.-D. Ebbinghaus, J. Flum and W. Thomas, *Mathematical Logic* [@ebbinghaus2021], use other calculi: a Hilbert system in the first, as in @exr:fnd-hilbert, and a sequent calculus in the second. Their soundness and completeness theorems are the same as in this volume, so each of these calculi derives the same consequences.
