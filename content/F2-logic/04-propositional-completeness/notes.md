---
title: Notes
---

## History

E. Post's paper of 1921 used truth tables as a method, and it proved that the provable formulas of a system of axioms for propositional logic are exactly the tautologies [@post1921]. The same paper proved the second sense of completeness of @exr:psc-post: no formula that is not provable can be added as a new law without collapse.

W. Craig proved in 1957 the interpolation theorem for first-order logic [@craig1957]. @exr:psc-interpolation is its propositional case, and @exr:psc-craig follows his use of it for definitions.

N. G. de Bruijn and P. Erdős proved in 1951 that an infinite graph has a coloring with $k$ colors when each of its finite subgraphs has one [@debruijn1951]. @exr:psc-three-colors and @exr:psc-de-bruijn-erdos derive it from compactness. The coloring of infinite maps in @sec:psc-konig is a case of it.

## Where it goes

Chapter 5 extends the language with quantifiers, and Chapter 6 extends natural deduction and proves its soundness as in @sec:psc-soundness. Chapter 7 proves the completeness of first-order logic with the plan of this chapter: consistent sets, maximal consistent sets, a truth lemma, and a model read off the set. The new step there is to add witnesses for the existential sentences. Chapter 8 proves compactness for first-order logic in the same way as @thm:psc-compactness, and it uses it to build models of many sizes. F5 shows that derivability in first-order logic is not decidable, so @cor:psc-decidable has no first-order form. F13 proves completeness for other proof calculi.

## Other books

D. van Dalen, *Logic and Structure* [@vandalen2013], proves completeness for natural deduction with maximal consistent sets, as in this chapter, and it treats Kripke models for intuitionistic logic. H. Enderton, *A Mathematical Introduction to Logic* [@enderton2001], proves compactness for propositional logic first, by a direct construction with no proof system, and it proves completeness later for first-order logic with a Hilbert system.
