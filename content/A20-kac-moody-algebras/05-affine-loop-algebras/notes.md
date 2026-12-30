---
title: Notes
---

## History

In 1969 Moody studied the algebras that this volume calls affine, under the name Euclidean Lie algebras [@moody1969]. Sun credits Garland (1980) with the existence of universal central extensions of perfect Lie algebras. He credits Kassel (1984) with the universal central extensions of untwisted multiloop algebras, built from Kähler differentials [@sun2010]. For the realization by loop algebras we follow [@kac1990, Chapters 7 and 8] and [@kleshchev2007, Chapters 7 and 8].

## Where it goes

Chapter 6 studies the integrable modules of $\mathfrak{g}(A)$. By @prop:afla-k-zero, those with a highest weight of level $k \ne 0$ have infinite dimension, and for $X^{(1)}$ @prop:afla-weights lists their highest weights.

In Mathlib [@mathlib2026], `LieAlgebra.loopAlgebra R A L` is the algebra `AddMonoidAlgebra R A ⊗[R] L`, the loop algebra for $A = \mathbb{Z}$. The definition `LieAlgebra.LoopAlgebra.twoCocycleOfBilinear` builds the cocycle $\psi$ from an invariant symmetric form. `LieAlgebra.Extension.ofTwoCocycle` builds the central extension of @prop:afla-extensions.

## Other books

[@kac1990, Chapter 7] proves the realization of the untwisted algebras, and [@kac1990, Chapter 8] treats the twisted ones. [@kleshchev2007] gives the same constructions in lecture notes. [@chari2010] surveys the modules of finite dimension of loop algebras.

## Talk about it

1. Why does the proof of @thm:afla-cohomology need Whitehead's lemma only for modules of finite dimension, when $L\dot{\mathfrak{g}}$ has infinite dimension?
2. Without $d$, the algebra $\hat L$ has the same generators $e_i$, $f_i$ (@exr:afla-derived). Which part of @prop:kmal-recognition fails for $\hat L$?
3. Explain to a friend why $K$ acts by $0$ on modules of finite dimension, and why the Heisenberg relation $[x, y] = 1$ has no solution in matrices.
4. Small project: extend the program `examples/A20/loop` to the twisted loop algebra of $\mathfrak{sl}_4$, and test which Cartan matrix its generators give.
