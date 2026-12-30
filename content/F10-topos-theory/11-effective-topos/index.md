---
title: Realizability and the effective topos
---

A proof of "for each $n$ there is $m$ with $n = 2m$ or $n = 2m + 1$" gives more than a truth value. It gives a program that takes $n$ and returns $m$ and the case. Realizability makes this the meaning of truth: a statement is true when some program answers it, and one program must answer for all values of the variables. This chapter builds a topos in which truth means exactly this. Its logic is intuitionistic, its maps from numbers to numbers are the functions that a program computes, and its sheaves for double negation are the ordinary sets. @fig:eftp-opening shows the answers of the program for the first eight numbers.

::: figure fig:eftp-opening {fig=f10-eftp-opening width=0.92}
The sentence $\forall n \, \exists m \, (n = 2m \vee n = 2m + 1)$ and the answers of a program that realizes it. For each $n$ the program returns a witness $m$ and a tag: $\mathsf{tt}$ for the first case and $\mathsf{ff}$ for the second. The program of the figure computes the answers by the recursion of Section 11.9 and checks each equation.
:::

Section 11.1 explains the idea. Section 11.2 defines partial combinatory algebras, the algebras of programs, and writes pairs, cases, numbers and recursion in them. Section 11.3 gives two algebras, the graph model and Kleene's first algebra. Section 11.4 studies assemblies, sets with realizers. Section 11.5 builds the realizability tripos, the logic of predicates with realizers. Sections 11.6 and 11.7 build the realizability topos and prove that it is a topos that contains the assemblies. Section 11.8 finds the sets inside it and proves that it is not a Grothendieck topos. Section 11.9 computes its numbers, its functions and its arithmetic.

## Goals

After this chapter you can:

- compute in a partial combinatory algebra with abstraction, pairs, cases, numerals and recursion;
- compute application in the graph model, and check the axioms of $\mathsf{k}$ and $\mathsf{s}$ there;
- prove entailments in the realizability tripos by giving realizers;
- compute finite limits, subobjects and power objects in a realizability topos;
- identify the assemblies and the double negation sheaves inside a realizability topos;
- find the realizers of a sentence of arithmetic, and show that a sentence has none.

## Prerequisites

From Chapter 4 you need equivalence relations, kernel pairs and sums of sheaves (@def:gira-equivalence-relation, @prop:gira-sums). From Chapter 3 you need the definition of a Grothendieck topos (@def:shfs-grothendieck-topos). From Chapter 5 you need the definition of a topos, images, exponentials and natural numbers objects (@def:etop-topos, @thm:etop-image, @thm:etop-ccc, @def:etop-nno). From Chapter 6 you need the interpretation of formulas, the rules of deduction and Diaconescu's theorem (@def:intl-interpretation, @def:intl-deduction, @def:intl-choice, @thm:intl-diaconescu). From Chapter 8 you need sheaves and separated objects for a topology, and the double negation topology (@def:lawt-sheaf, @prop:lawt-separated, @def:lawt-double-negation, @thm:lawt-associated-sheaf). From F6 you need adjunctions (@thm:adj-unique, @thm:adj-preserves-limits). Part 1 of @thm:eftp-functions and some exercises use computability theory; no other proof uses it.
