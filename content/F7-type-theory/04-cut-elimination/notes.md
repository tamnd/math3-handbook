---
title: Notes
---

## History

Gentzen introduced the sequent calculi LJ and LK in his thesis, published in two parts in 1935 [@gentzen1935; @gentzen1935b]. The first part gives the calculi and the Hauptsatz, for predicate logic, by the mix rule of @exr:cutel-gentzen1935. The second part draws the consequences: a decision method for intuitionistic propositional logic, a sharpened Hauptsatz, the consistency of arithmetic without induction, and the equivalence of the sequent calculi with natural deduction. His aim was a proof of the consistency of arithmetic, which he gave in 1936.

The calculi without structural rules come later. Ketonen found in 1944 that the rules of classical logic can be made invertible, and Kleene, in his book of 1952, gave calculi G3 in which weakening and contraction are built into the rules [@kleene1952]. Troelstra and Schwichtenberg named the forms used here G3ip and G3cp and proved height-preserving admissibility for them [@troelstra2000]. Craig proved his interpolation theorem for predicate logic in 1957 [@craig1957]. Maehara gave the proof from cut-free derivations by a split of the left side, and Schütte carried it over to intuitionistic logic.

The search in LJ loops, and three people found the remedy of @sec:cutel-g4ip. Vorob'ev described a calculus of this kind in the 1950s, Dyckhoff gave G4ip, called LJT in his paper, with a proof that every search in it stops [@dyckhoff1992], and Hudelmaier used a calculus of the same kind for a decision procedure in space $O(n \log n)$ [@hudelmaier1993]. The tactic `itauto` of Mathlib is a prover of this kind.

## Where it goes

Chapter 5 adds quantifiers over types, and its System F is second-order propositional logic; a sequent calculus for it no longer has the subformula property, since an instance of $\forall X.A$ can be any formula. F13, Proof Theory, takes up the sequent calculus for predicate logic and arithmetic: cut elimination with its bounds, which are towers of exponentials, and Gentzen's consistency proof for arithmetic. Chapter 12 returns to Lean, and to what its tactics such as `itauto` may do and what only the kernel does.

## Other books

[@troelstra2000] is the standard reference on sequent calculi: it treats LJ, LK and G4ip with all the variants of the rules, cut elimination with bounds, and interpolation. [@negri2001] builds everything on the calculi G3 of this chapter, with height-preserving admissibility as the main tool, and extends them to theories given by rules. [@sorensen2006] has a chapter on sequent calculus and its relation to natural deduction and proof terms, close to @sec:cutel-translation.
