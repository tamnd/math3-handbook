---
title: "Computably enumerable sets and the recursion theorem"
---

Chapter 6 listed the halting set $K$ by dovetailing, although no program decides it. @fig:cenum-opening shows the list. Each member of $K$ turns up after a finite time, but a number that has not turned up yet may still come. This chapter studies the sets that a program can list in this way, the computably enumerable sets. They are the sets that F2 called listable, and the theorems of a theory with listable axioms form one of them.

::: figure fig:cenum-opening {fig=f5-cenum-opening width=1.0}
Dovetailing lists $K$. Top, the numbers $0$ to $29$ in their order. Bottom, the $29$ members of $K$ that the stages $0$ to $30$ list, in the order in which their runs halt. A line joins each number to its place in the list. The lines cross at $9$ and $10$, at $20$ and $21$ and at $27$ and $28$, and $22$, whose program $\mathrm{dec}(0, 1)$ never halts, gets no line.
:::

The second half of the chapter is about programs that use their own number. Kleene's recursion theorem says that every computable transformation of programs leaves the function of some program unchanged. It gives programs that print their own text, and a second proof of Rice's theorem.

The Go package `examples/F5/ce` lists sets, decides a set from two listers, holds a Go program that prints its own text, and runs the fixed point of the recursion theorem.

## Goals

After this chapter you can:

- define computably enumerable sets and prove that four forms of the definition agree;
- prove that a set is decidable exactly when it and its complement are computably enumerable, and place $K$ and its complement;
- show that the theorems of a theory with listable axioms form a computably enumerable set, and that a complete such theory is decidable;
- use the Rice-Shapiro theorem to show that a class of functions has no listable set of indices;
- state and prove Kleene's recursion theorem, and write a program that prints its own text;
- prove that two disjoint computably enumerable sets can be such that no decidable set separates them.

## Prerequisites

From Chapter 6 you need the domains $W_e$ (@def:halt-index), the halting set $K$ (@def:halt-halting-set, @thm:halt-halting), the universal function $\Phi$ (@thm:halt-universal), the s-m-n theorem (@thm:halt-smn), padding (@prop:halt-padding) and dovetailing (@prop:halt-dovetail). From Chapter 7 you need many-one reductions (@def:rice-many-one), $K \equiv K_0$ (@prop:rice-k-k0), the completeness of $K$ (@exr:rice-k-complete), Rice's theorem (@thm:rice-rice) and Church's theorem (@thm:rice-church). From Chapter 4 you need Kleene's T predicate (@def:murec-t-predicate), the normal form (@thm:murec-normal-form) and graphs of computable functions (@exr:murec-graph). From Chapter 5 you need the fixed point combinator (@thm:lcalc-fixed-point). From F2 you need the listing of the valid sentences (@prop:henk-listable), complete theories (@def:dfn-complete-theory) and the diagonal lemma (@thm:inc-diagonal).
