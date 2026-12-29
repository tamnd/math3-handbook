---
title: Notes
---

## History

Martin-Löf gave his intuitionistic theory of types at the Logic Colloquium of 1973, and the paper appeared in 1975 [@martinlof1975]. It has a sequence of universes in place of a type of all types. It also has the identity types with their eliminator [@hottbook2013, Chapter 2, Notes]. The lectures that he gave in Padua in June 1980 became the book [@martinlof1984], with notes by Sambin.

The theory has an intensional version and an extensional version. In the extensional version a path gives a judgement, and each type behaves like a set. The 2013 book builds on the intensional version. It takes the η-rule of functions as a judgement, and leaves out the η-rules of pairs and of paths [@hottbook2013, Chapter 1, Notes]. Streicher named axiom K after J, the old name of the eliminator of identity types [@hottbook2013, Chapter 7, Notes]. The rule with one end fixed is due to Paulin-Mohring. Hofmann derived it from J with no use of a universe [@hottbook2013, Chapter 1, Notes].

Hofmann and Streicher read each type as a groupoid, and gave a type with two different loops at a point. So K does not follow from the rules [@hofmann1998]. The paper appeared in 1998. Awodey and Warren read the identity type of a type as its path object in a model category [@awodey2009]. The univalence axiom is due to Voevodsky [@hottbook2013, Chapter 2, Notes], and Kapulkin and Lumsdaine wrote out his model in Kan simplicial sets [@kapulkin2021].

## Where it goes

Chapter 2 composes paths, reverses them, applies functions to them and moves elements along them, and proves the groupoid laws by path induction. Chapter 3 turns the pairs of maps of @sec:mltt-data into equivalences. Chapter 4 states the univalence axiom of @sec:mltt-axioms, proves function extensionality from it, and counts the elements of $\mathbf{2} = \mathbf{2}$ of the opening section. Chapter 5 sorts the types by the levels of their paths, and a set is a type in which each loop is equal to $\mathrm{refl}$. Chapters 6 and 7 add the last rows of the table of @sec:mltt-axioms, the higher inductive types and the truncations. Chapter 8 uses the integers of @sec:mltt-data as the loops of the circle.

## Other books

[@hottbook2013, Chapter 1] gives the same rules in another order, with the identity types last. It does not have the type of integers there. [@hottbook2013, Appendix A] writes its rules out twice, in two formal styles. [@rijke2025] starts from the dependent type theory of Martin-Löf with no prerequisites, and has many exercises on the types of this chapter. [@martinlof1984] is the classic short account of the theory by its author.
