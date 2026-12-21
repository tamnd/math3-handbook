---
title: "The identity type and a glimpse of univalence"
---

Chapter 8 declared equality as an inductive family with one constructor, and Chapter 9 checked it in a kernel. This chapter asks what a proof of $a = b$ is, and gives two answers. In Lean a proof of an equation carries no content: an equation is a proposition, and any two of its proofs are equal. In the type theory of Martin-Löf a proof of an equation can carry information, and the right picture is a path between two points of a space. @fig:idty-opening shows the picture.

::: figure fig:idty-opening {fig=f7-idty-opening width=1.0}
Two points $a$ and $b$ of a space with a hole, and two paths $p$ and $q$ from $a$ to $b$. Each path is a proof of $\mathrm{Id}_A(a, b)$. On the left the two paths go round the same side of the hole, and a homotopy, drawn as the shaded band, moves $p$ to $q$: it is a proof of $\mathrm{Id}_{\mathrm{Id}_A(a, b)}(p, q)$. On the right they go round different sides, and no homotopy joins them.
:::

The chapter states the rules of the identity type with its eliminator J, proves by path induction that paths form a groupoid, and moves terms along paths by transport. It then asks whether any two proofs of an equation are equal. The rules do not decide this question, and a model of Hofmann and Streicher shows it. Function extensionality is not decided either. The last part reads types as spaces, defines equivalences, and states the univalence axiom of Voevodsky, which says that equivalent types are equal. Univalence contradicts Lean, and the chapter proves this in Lean. The Go package `examples/F7/idty` adds the identity type to the kernel of Chapter 9 and checks the proofs of the groupoid laws by path induction.

## Goals

After this chapter you can:

- state the rules of the identity type, with J and its computation rule, and use path induction;
- prove the groupoid laws of paths, and compute transport along a path;
- state uniqueness of identity proofs and axiom K, prove that they are equivalent, and say why the rules do not prove them;
- say what function extensionality adds and where Lean gets it;
- define contractible types, propositions, sets and bi-invertible maps, and state the univalence axiom;
- prove that univalence is inconsistent with Lean, and say what Mathlib uses in its place.

## Prerequisites

From F4 you need equality in Lean and the rewrite as an elimination (@prop:tac-rw-is-eq-rec), and function extensionality from quotients (@prop:sfq-funext-from-quot). From Chapter 7 you need Π-types (@def:dept-pi), Σ-types (@def:dept-sigma) and conversion (@def:dept-conversion). From Chapter 8 you need recursors (@def:indt-recursor) and inductive families (@def:indt-family). From Chapter 9 you need the rules of the calculus (@def:cic-judgement) and its kernel (@alg:cic-kernel).
