---
title: Propositional formulas and truth tables
---

In F1 you wrote $(p \wedge q) \Rightarrow \neg r$ and filled in its truth table, row by row. You treated the formula as a name for a statement, and you cared about its truth value. In this chapter the formula itself is the object. It is a string of ten symbols, and we ask questions about strings. Which strings are formulas? Can one string be read in two ways? How does a program compute the value of a formula that it reads as text? @fig:plf-opening shows the three faces of one formula that the chapter connects: the string, its formation tree, and its truth table.

::: figure fig:plf-opening {fig=f2-plf-opening width=0.95}
The formula $((p \wedge q) \to \neg r)$ drawn three ways. Left: the string of its ten symbols. Middle: its formation tree, with the main connective $\to$ at the root. Right: its truth table, with the value 0 only in the row where $p$, $q$ and $r$ all take 1.
:::

The answers need care, because everything later in the book rests on them. A proof in Chapter 3 is a tree of formulas, and a program checks it symbol by symbol. The theorems of Chapters 4 and 7 say that every formula has a property, and their proofs go by induction on formulas. The definition of truth in Chapter 5 is a recursion on formulas. So this chapter sets up the three tools that the book uses most. They are the unique readability theorem, which says that a formula has exactly one formation tree, proof by induction on formulas, and definition by recursion on formulas. Then it defines truth assignments, satisfiable sets and semantic consequence, the meaning side of propositional logic, and it ends with the cost of truth tables, which leads to Chapters 2 and 3.

## Goals

After this chapter you can:

- decide if a string of symbols is a formula, and draw the formation tree of a formula;
- prove the unique readability theorem, and use it to read a formula by a program;
- prove a fact about all formulas by induction on formulas, and define a function on formulas by recursion;
- compute the value of a formula under a truth assignment, and prove that it depends only on the variables that occur in the formula;
- decide if a set of formulas is satisfiable and if $\Gamma \models \varphi$, and move between consequence and unsatisfiability;
- substitute formulas for variables and replace a subformula by an equivalent one, and say what each operation keeps;
- count the truth functions of $n$ variables, and explain why truth tables do not scale.

## Prerequisites

You need Chapter 1 of F1: the connectives (@def:connective), truth tables and @alg:truth-table, tautologies (@def:tautology), logical equivalence (@def:logical-equivalence) and valid arguments (@def:stmt-valid-argument). From Chapter 7 of F1 you need induction, strong induction (@thm:strong-induction) and recursive definitions, and from Chapter 11 the recursion theorem (@thm:recursion-theorem). From Chapter 5 of F1 you need functions and finite sequences. The questions of @sec:f2-are-you-ready test this material.
