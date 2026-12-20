---
title: "From the cube to Lean"
---

The calculus of constructions of @def:dept-coc has two sorts, $*$ and $\square$, and its only types are sorts, variables, applications and Π-types. Natural numbers, lists and equality must be coded in it by impredicative encodings, as in System F, and these codes have no induction principle. Chapter 8 added inductive types to Lean as new constants with their own rules. The **calculus of inductive constructions** is the calculus of constructions with three additions. It has a hierarchy of universes above `Prop`, a global environment of constants that holds definitions and inductive declarations, and ι-steps and δ-steps in conversion.

Coquand and Huet defined the calculus of constructions [@coquand1988]. Coquand and Paulin added inductive types to it [@coquand1990], and Lean has the same core [@demoura2021]. @fig:cic-family draws the family.

::: figure fig:cic-family {fig=f7-cic-family width=1.0}
The family of the calculus. The calculus of constructions is a corner of the λ-cube. Inductive types and universes give the calculus of inductive constructions, and Coq and Lean are two versions of it.
:::

The two systems differ in four places. First, Coq has the sorts `Prop`, `Set` and `Type i` with $\mathrm{Type}\,i \subseteq \mathrm{Type}\,(i+1)$, so a type of one universe is also a type of each larger one; this is cumulativity. Lean has the sorts $\mathrm{Sort}\,u$ with no cumulativity: each type has one sort. Second, recursion. In Coq a recursive function is a fixpoint `fix` with a pattern match, and the kernel checks a guard condition on its recursive calls. In Lean the kernel knows only recursors (@prop:indt-compile). Third, proofs. In Lean two proofs of the same proposition are equal by definition, and in Coq they are not. Fourth, Lean adds quotient types to the kernel, a subject of Chapter 12.

This chapter follows Lean where the two differ, with the guard condition of Coq in @sec:cic-recursion. The universes and proof irrelevance are the subject of Chapter 10. Here a universe is a number, as in the kernel of the chapter, and Lean also has universe variables.
