---
title: Notes
---

## History

Church introduced the λ-notation in 1932, as part of a system of logic in which formulas and functions are both terms [@church1932]. Kleene and Rosser, his students, proved in 1935 that this system and the combinatory logic of Curry are inconsistent [@kleenerosser1935]. The part of the system that survived is the calculus of this chapter. In 1936 Church and Rosser proved its consistency in the form of @prop:ulc-unique-normal-form, with the theorem that now has their names [@churchrosser1936]. In the same year Church used λ-definability to give an exact meaning to "effectively calculable", and proved, in this sense, that no algorithm decides whether a term has a normal form [@church1936a]. Turing showed that the λ-definable functions are the functions that his machines compute [@turing1937]. Church's own account of the calculus is his book of 1941 [@church1941], which treats the λI-calculus of @exr:ulc-church1941 beside the full calculus.

Curry and Feys wrote the treatise on combinatory logic and the λ-calculus [@curry1958]. Their definition of substitution by cases, with the renaming of clause 5, is the one of @def:ulc-substitution, and they gave the standardization theorem behind @thm:ulc-normalization. Tait and Martin-Löf found the proof of confluence with parallel reduction in the early 1970s, and Takahashi added the complete development $M^*$ and the triangle property, which shorten it to the proof of @sec:ulc-confluence [@takahashi1995]. De Bruijn introduced his indices in 1972, for the proof checker Automath [@debruijn1972]. Barendregt's book of 1984 became the reference work of the field [@barendregt1984]; the variable convention of @sec:ulc-terms is his.

## Where it goes

Chapter 2 gives each term a type, rules out $\lambda x.x x$, and proves that every typed term is strongly normalizing. So the questions of @sec:ulc-strategies, which strategy finds the normal form, disappear for typed terms. Chapter 3 reads the typed terms as proofs, and the step β as the removal of a detour from a proof. Chapters 5 and 6 add polymorphic types, and Chapters 7 to 10 add dependent types, inductive types and universes, up to the type theory of Lean. Each of these calculi keeps the terms of @def:ulc-term, the substitution of @def:ulc-substitution and the rule β, and the later proofs of confluence follow the plan of @sec:ulc-confluence. Chapter 12 returns to the kernel of Lean, which stores terms with the de Bruijn indices of @sec:ulc-de-bruijn and decides definitional equality by reduction to weak head normal form. The Go package `examples/F7/ulc` is the base of the checkers of the later chapters.

## Other books

[@hindley2008, Chapter 1 and Appendices A1 and A2] treats terms, substitution, α-conversion and the proofs of confluence at the level of this chapter, and its Chapter 2 treats combinatory logic, the system of @exr:ulc-takahashi. [@barendregt1984] is the reference work: Chapters 2 and 3 for conversion and reduction, and Part III for the theory of reduction, with the Church-Rosser theorem, the conservation theorem for the λI-calculus and standardization in Chapter 11, and strategies in Chapter 13.

Lean 4 is described by de Moura and Ullrich [@demoura2021]. Mathlib has the theory of relations of @sec:ulc-confluence [@mathlib2026]. `Relation.ReflTransGen r` is zero or more steps of a relation `r`, `Relation.ReflGen r` is at most one step, and `Relation.Join r a b` says that `a` and `b` have a common `r`-reduct. The theorem `Relation.church_rosser` is @lem:ulc-tiling in a stronger form, with a weaker hypothesis: if one step of `r` and one step can always be joined by at most one step on one side and any number on the other, then any two reductions can be joined.
