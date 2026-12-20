---
title: Notes
---

## History

The λ-calculus of 1932 was meant as a logic [@church1932], and Kleene and Rosser proved it inconsistent [@kleenerosser1935]. Church's answer of 1940 was the simple theory of types, in which each variable carries a type and a function can be applied only to an argument of its domain [@church1940]. His terms are the Church-style terms of @sec:stlc-rules, with the logical constants of higher-order logic added. Curry had given types to the combinators in 1934, and he saw that the types of $K$ and $S$ are the axioms of implicational logic [@curry1934]; his types are assigned to untyped terms, in the style of @sec:stlc-rules that has his name. Curry and Feys develop this theory of functionality in their treatise [@curry1958].

Robinson found the unification algorithm of @sec:stlc-inference in 1965, for proofs by resolution in first-order logic [@robinson1965]. Hindley applied it to the types of combinatory logic and proved that every typable term has a principal type [@hindley1969]. Milner found the same algorithm for the language ML and added $\operatorname{let}$ [@milner1978], and Damas and Milner proved in 1982 that the algorithm W finds principal types [@damasmilner1982].

The proof of weak normalization in @sec:stlc-weak is in a note of Turing that he did not publish, and Gandy published it in 1980 [@gandy1980turing]. Tait introduced the reducible terms of @sec:stlc-tait in 1967, for Gödel's System T [@tait1967]. Girard extended the method to System F in 1971, with reducibility candidates [@girard1971], and in his thesis of 1972. His lectures with Lafont and Taylor give the form with CR1 to CR3 used here [@girard1989]. Schwichtenberg found the functions definable at the type $N$ in 1975 [@schwichtenberg1975].

## Where it goes

Chapter 3 reads the types of this chapter as propositions and the typed terms as proofs. The type $A \to B$ becomes the implication, the product the conjunction and the sum the disjunction, and a β-step becomes the removal of a detour from a proof of natural deduction. @thm:stlc-strong-normalization then says that every proof has a normal form, and the closed normal terms of @lem:stlc-closed-normal and @exr:stlc-closed-normal become the normal proofs of a proposition. Chapter 4 proves cut elimination for a sequent calculus, a normalization theorem for another form of proofs. Chapter 5 adds type variables that can be bound, the System F of Girard, in which the principal type $(\alpha \to \alpha) \to \alpha \to \alpha$ of $\overline{2}$ becomes the one type $\forall \alpha.(\alpha \to \alpha) \to \alpha \to \alpha$ of all the numerals, and Chapter 6 proves its strong normalization by Girard's form of Tait's method. Chapters 7 and 8 let types depend on terms and add inductive types with their recursors, of which System T is the simplest case, and Chapter 12 returns to the kernel of Lean, which checks definitional equality by reduction, with more rules than β.

## Other books

[@hindley2008, Chapters 10 to 12] treats simple types in the styles of Church and Curry, for λ-terms and for combinators, with the principal types of @sec:stlc-inference, and [@hindley2008, Appendix A3] has proofs of strong normalization by Tait's method. [@girard1989] is the shortest account of the proofs of @sec:stlc-weak and @sec:stlc-tait: Chapter 4 proves weak normalization by degrees, Chapter 6 strong normalization by reducibility, and Chapter 7 treats System T. Barendregt's book on the untyped calculus [@barendregt1984] has an appendix on typed λ-calculus.

Lean 4 is described by de Moura and Ullrich [@demoura2021]. Its elaborator fills in the types that the user leaves out, by a unification of the kind in @sec:stlc-inference, and its kernel checks the result in the style of Church.
