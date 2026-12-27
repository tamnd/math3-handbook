---
title: Closed, rigid and pivotal categories
---

Take a strand of a string diagram, bend it down and up again, and pull its ends. If the strand is a finite-dimensional vector space, it becomes straight. This one move contains the formula $v = \sum_i e^i(v) \, e_i$, the transpose of a matrix, the trace and the transport of a quantum state. For which objects of a monoidal category can a strand bend?

::: figure fig:rgpv-zigzag {fig=f14-rgpv-zigzag width=0.95}
The two zigzag equations for an object $X$ and its left dual $X^*$. A turn at the top is $\operatorname{coev} \colon I \to X \otimes X^*$, and a turn at the bottom is $\operatorname{ev} \colon X^* \otimes X \to I$. Left: the strand of $X$ is pulled straight. Right: the same for the strand of $X^*$.
:::

An object with such a pair of turns has a *dual*. In vector spaces these are the spaces of finite dimension, in modules the finitely generated projective ones, and in functors the adjoints. If each object has duals, the category is *rigid*, and the tensor product is exact in each variable.

A closed loop needs one more choice. A strand that turns twice in the same direction carries the double dual $X^{**}$, and to close it we must identify $X^{**}$ with $X$. Such a choice gives traces and dimensions. In the last section only the bent strands are left. They form an algebra, and it contains representations of the braid groups.

## Goals

After this chapter you can:

- find the dual of an object, or prove that it has none;
- bend and straighten strands in a calculation, and compute the mate of a morphism;
- show that a monoidal natural transformation is invertible on each object with a dual;
- prove exactness of the tensor product, and that the unit is simple;
- recognize an abelian category with a projective generator as a category of modules;
- explain teleportation of a quantum state by one zigzag equation;
- compute traces and dimensions, with signs and with characters;
- write planar matchings as words in normal form, and check the braid relation for them.

## Prerequisites

You need string diagrams (@thm:strd-value), monoidal functors and their transformations (@def:mnct-monoidal-transformation), and the braidings of Chapter 5 (@eq:brcr-hexagons). From F6 we use [[adjunction|adjunctions]] (@thm:adj-unit-counit), [[closed-monoidal-category|closed monoidal categories]] (@def:mcc-closed) and [[abelian-category|abelian categories]] (@def:abc-abelian). From A6 we use [[projective-module|projective modules]] (@thm:proj-equivalent). The last section counts with [[catalan-number|Catalan numbers]] (@def:catalan-number).
