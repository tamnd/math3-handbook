---
title: The paradoxes and the axioms of ZFC
---

In F1 you formed sets freely. You wrote $\{x \in \mathbb{R} : x^2 < 2\}$, you took the power set of a set and the set of all functions from one set to another, and each of these was a set. F1 also showed, in @thm:russell, that the freedom has a limit: the collection of all sets that are not members of themselves cannot be a set. So which collections are sets? This chapter answers with a short list of axioms, the axioms of Zermelo-Fraenkel set theory with choice. Each axiom says that a set of a certain kind exists, and each one is safe in a way that the rule "each property defines a set" is not. @fig:zfc-opening shows the axioms as a kit of tools: from the empty set and the set $\omega$ of natural numbers, each tool makes new sets from old ones.

::: figure fig:zfc-opening {fig=f3-zfc-opening width=0.95}
The axioms of ZFC as a kit. Each box is an axiom, and the arrow under it shows what it makes from the sets that you give it. Separation cuts a part out of one set; pairing and union join sets; power set collects the subsets; replacement takes the image of a set; infinity gives the first infinite set $\omega$. Extensionality, foundation and choice make no new sets from old ones, but they fix the properties that sets have.
:::

The axioms are the rules for all the later chapters. Every set in this book, from the natural numbers of Chapter 2 to the ordinals and cardinals of Chapters 3 to 8, is built by these tools, and every proof uses only them and logic. The chapter states the axioms one at a time, with the sets that each one makes and the facts that follow from it. It ends with a small world of sets, the hereditarily finite sets, in which every axiom except infinity holds, and in which a computer can work with sets as natural numbers.

## Goals

After this chapter you can:

- explain the paradoxes of Russell and Cantor, and say how the axioms avoid them;
- write a property of sets as a formula in the language of $\in$ and $=$, and tell sets from proper classes;
- state each axiom of ZFC, and say which sets it gives;
- prove that the empty set is unique, that there is no set of all sets, and that no set is a member of itself;
- derive separation and pairing from replacement;
- code the hereditarily finite sets by natural numbers, and compute unions, pairs and power sets on the codes;
- read the axioms as statements about the type `ZFSet` of Mathlib.

## Prerequisites

You need Chapter 4 of F1: sets, subsets, the operations on sets and power sets, and Russell's paradox (@thm:russell). You need Cantor's theorem (@thm:cantor-power-set) from Chapter 10 of F1, and induction and strong induction (@thm:strong-induction) from Chapter 7. Section 1.2 uses the quantifiers of F1, Chapter 2. Section 1.8 uses the Lean of F1, Chapter 12. The questions of @sec:f3-are-you-ready test this material.
