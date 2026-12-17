---
title: Exact sequences and the snake lemma
---

Take two short exact sequences of modules, one above the other, and three maps down from the first to the second. Each map has a kernel and a cokernel, six modules in all. The snake lemma joins them into one exact sequence, and the joint in the middle is a map from a kernel on the right to a cokernel on the left. @fig:exsq-opening draws the path of this map through the diagram, which gives the lemma its name.

::: figure fig:exsq-opening {fig=a6-exsq-opening width=0.95}
The snake lemma. Two short exact rows $0 \to A \to B \to C \to 0$ and $0 \to A' \to B' \to C' \to 0$ are joined by the maps $a$, $b$ and $c$. Above them are the kernels of these maps and below them the cokernels. The connecting map $\delta$ runs from $\ker c$ through the diagram to $\operatorname{coker} a$.
:::

A2 and A4 used exact sequences to say that a module is built from a submodule and a quotient. This chapter makes them a tool for proofs. A diagram chase follows one element through a diagram, one step at a time, and proves the five lemma and the snake lemma. The snake lemma then counts: it gives the index of a composite map, and it turns a short exact sequence of complexes into a long exact sequence of homology. Between these, the chapter asks when a short exact sequence splits, and in how many ways a module can be built from two given ones. The Go package of the chapter computes the homology of a complex of free $\mathbb{Z}$-modules from Smith normal forms, and the six terms of a snake for finite abelian groups.

## Goals

After this chapter you can:

- check that a sequence of modules is exact, find the kernel and the cokernel of a map, and draw a commutative diagram for a problem;
- prove the five lemma and the snake lemma by a diagram chase, and compute the connecting homomorphism in examples;
- decide whether a short exact sequence splits, and prove that every short exact sequence over a division ring splits;
- list the extensions of $\mathbb{Z}/p$ by $\mathbb{Z}/p$ up to equivalence, and tell equivalent extensions from isomorphic middle terms;
- compute the index of a map with finite kernel and cokernel, and prove that the index of a composite is the product of the indices;
- compute the homology of a small complex of free $\mathbb{Z}$-modules, and use the long exact sequence of homology.

## Prerequisites

From A4, Chapter 8 you need [[module|modules]], [[quotient-module|quotient modules]], the isomorphism theorems (@thm:modh-isomorphism-theorems), [[short-exact-sequence|short exact sequences]] and the splitting lemma (@thm:modh-split). From A4, Chapter 9 you need the Smith normal form of an integer matrix (@thm:snf-smith). From A2, Chapter 2 you need [[exact-sequence|exact sequences]] of vector spaces. From Chapter 1 you need left modules over any ring.
