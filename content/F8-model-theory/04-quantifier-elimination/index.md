---
title: Quantifier elimination
---

For which numbers $b$ and $c$ does the equation $x^2 + bx + c = 0$ have a solution? The points $(b, c, x)$ that satisfy the equation form a surface over the plane of $b$ and $c$. A point $(b, c)$ of the plane belongs to the answer if some point of the surface lies above or below it. So the answer is the shadow of the surface, and @fig:qelm-opening shows it over the real numbers.

::: figure fig:qelm-opening {fig=f8-qelm-opening width=0.68}
The surface $x^2 + bx + c = 0$ over the real numbers, and its shadow on the plane of $b$ and $c$. The surface has a fold, and the shadow ends at the curve $b^2 = 4c$ under the fold. The picture shows a bounded part of the surface, and it leaves out the axis of $x$.
:::

The shadow can be described without speaking of $x$: it is the set $b^2 - 4c \geq 0$. We started with the formula $\exists x \, (x^2 + bx + c = 0)$ and ended with an inequality between $b$ and $c$. The quantifier is gone. To test the first formula for given $b$ and $c$, we have to search through all real numbers $x$. To test the second one, we compute one number.

A theory *eliminates quantifiers* if this can be done for each formula. F2 proved it for dense orders with an algorithm. This chapter gives a test that finds more examples without an algorithm, and it draws the consequences. We learn which sets are definable, which embeddings are elementary, and which theories are complete. For the integers with addition we do have an algorithm, and at the end we run it.

Section 4.1 looks at the shadow over three fields. Section 4.2 collects what an elimination gives, and Section 4.3 has the test. Section 4.4 asks for less: each embedding between models is elementary. Sections 4.5 and 4.6 treat sets, vector spaces, ordered groups and the integers. Sections 4.7 and 4.8 look for models in which all possible equations have solutions, and for the axioms of these models. Section 4.9 turns the proof for the integers into a program.

## Goals

After this chapter you can:

- read an existential quantifier as a projection, and find the shadow of a set in examples;
- prove that a theory eliminates quantifiers by comparing two of its models over a common substructure;
- describe the definable sets in an infinite set, a vector space and an ordered divisible group;
- prove that a theory is complete because one structure embeds in all its models;
- decide sentences about the integers with addition, by hand in small cases and by a program;
- find the existentially closed models of a theory, and decide in examples if a theory has a model companion.

## Prerequisites

From F2 you need the definition of [[quantifier-elimination|quantifier elimination]] (@def:dfn-quantifier-elimination), the reduction to one quantifier (@lem:dfn-qe-one) and the example of dense orders (@thm:dfn-dlo-qe). Section 4.6 answers a question about Presburger arithmetic (@def:pa-presburger) that F2 left open. From Chapter 1 you need new constants (@lem:mstr-new-constants), diagrams (@prop:mstr-diagram), small elementary substructures (@thm:mstr-downward) and elementary chains (@thm:mstr-elementary-chain). Sections 4.7 and 4.8 use universal and inductive theories from Chapter 2 (@thm:cpct-universal-part, @thm:cpct-chang-los-suszko), and Section 4.4 uses @thm:cpct-los-tarski.
