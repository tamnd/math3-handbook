---
title: Derived functors between derived categories
---

The matrix algebras in @fig:tdrf-opening have different modules, and even different global dimensions. Can their derived categories be the same?

::: figure fig:tdrf-opening {fig=a10-tdrf-opening width=0.95}
Two algebras and their indecomposable modules. Left: a row of two arrows, with six indecomposable modules. Right: the same row with the relation that the composite of the arrows is $0$. The module that lives on all three vertices is lost.
:::

A functor between derived categories answers this question. Such functors do more than the groups $R^iF(A)$: they can be composed, they have adjoints, and some of them are equivalences where no equivalence of modules exists.

## Goals

After this chapter you can:

- state the universal property of $\mathbf{R}F$, and compute $\mathbf{R}F(A)$ from one good resolution;
- decide when $\mathbf{R}(GF)$ is $\mathbf{R}G \circ \mathbf{R}F$, and get a spectral sequence from it;
- compute with $\mathbf{R}\operatorname{Hom}$ and the derived tensor product, and use their adjunction with its sign;
- dualize a perfect complex, and change the ring;
- write the Leray sequence as one isomorphism;
- test a tilting module, and find the images of modules under its equivalence;
- explain what a derived category forgets.

## Prerequisites

You need Chapter 12: roofs, K-injective and K-projective complexes, and perfect complexes. From Chapter 11 we use triangulated functors, their adjoints and the Verdier quotient. Section 13.3 uses exact couples (@thm:spsq-derived-couple), and Section 13.6 uses the cohomology of the circle (@prop:drvf-circle).
