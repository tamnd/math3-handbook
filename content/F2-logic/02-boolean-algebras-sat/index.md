---
title: Normal forms, Boolean algebras and the satisfiability problem
---

Chapter 1 ended with a count: there are $2^{2^n}$ truth functions of $n$ variables, and a truth table with $2^n$ rows is the only test we had. This chapter takes two steps from there. The first step brings order to the formulas. Each formula is equivalent to one of a standard shape, an "and" of "or"s or an "or" of "and"s. The formulas modulo equivalence form an algebra with the same laws as the subsets of a set. The second step looks at cost. To decide if a formula in the standard shape can be true is the satisfiability problem, and good algorithms for it test far fewer assignments than the table. @fig:bool-opening shows such an algorithm at work on six clauses in four variables: it makes one guess, and the rules of the algorithm do the rest.

::: figure fig:bool-opening {fig=f2-bool-opening width=0.95}
The DPLL algorithm on the six clauses at the top. It guesses $p = 1$ first. Unit propagation then forces $r = 1$ and $r = 0$ at once, and the branch closes. On the branch $p = 0$ unit propagation forces $q$, $s$ and $r$ in turn, and all six clauses are satisfied. The algorithm visits 3 nodes, and the truth table has 16 rows.
:::

The algebra and the algorithm come from the same source. A Boolean algebra is the algebra of the values 0 and 1 and of the sets of assignments, and Stone's theorem says that each Boolean algebra is an algebra of sets. Its proof needs ultrafilters, which come back in Chapter 8 to build ultraproducts. The algorithm part ends with Cook's theorem, which says that the satisfiability problem is as hard as a wide class of problems. It also gives a family of formulas on which the DPLL algorithm needs exponential time.

## Goals

After this chapter you can:

- put a formula into disjunctive and conjunctive normal form, by its truth table and by rewriting, and say why the second can be long;
- decide if a set of connectives is functionally complete;
- compute in a Boolean algebra, and prove its laws from the axioms;
- find the atoms of a finite Boolean algebra and prove that it is isomorphic to the power set of its atoms;
- work with filters and ultrafilters, and prove Stone's representation theorem for a countable Boolean algebra;
- decide a Horn formula in linear time, and turn a formula into a CNF of linear size that is satisfiable exactly when the formula is;
- run the DPLL algorithm by hand and in a program, and explain why the pigeonhole formulas are hard for it.

## Prerequisites

You need Chapter 1 of this book. From F1 you need Chapter 1 on connectives, truth tables and logical equivalence, with De Morgan's laws (@prop:de-morgan-logic) and the laws of logic (@prop:stmt-laws), and the exercises on normal forms and complete sets. We cite these exercises (@exr:stmt-dnf, @exr:stmt-complete-sets, @exr:stmt-nand) and do not repeat them. From F1 you also need power sets, partial orders (@def:partial-order), equivalence classes and quotient sets (@def:quotient-set), and countable sets (@def:countable).
