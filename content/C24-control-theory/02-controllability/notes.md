---
title: Notes
---

## History

Kalman made controllability a subject of its own. His paper of 1960 on optimal control [@kalman1960b] and his paper of 1963 on the description of linear systems [@kalman1963] are among the works that Sontag's notes in Section 3.10 name for this step. Earlier work on control had used similar conditions only as side assumptions for results on optimal control. The abstract of the paper of 1963 states that the relations between inputs and outputs determine only the part of a system that is completely controllable and completely observable. Chapter 3 returns to this.

The test of @thm:ctrb-hautus carries the name of Hautus [@hautus1969]. By Sontag's notes in Section 3.10, it appeared first in a book of Popov and in a book of Belevitch. The book of Popov came out in Romanian in 1966, and the test is Theorem 1 on page 320 of its English translation. Hautus was the first to stress how widely it applies, and a later paper of his extended it to stabilization. The names of Popov, Belevitch and Hautus give the other name, the PBH test.

Hermann's paper of 1963 on the accessibility problem [@hermann1963] asks which states a nonlinear system reaches. Sontag's notes in Section 4.7 count it among the earlier works on which the systematic study of nonlinear controllability in the early 1970s built. The same notes in Section 3.10 trace @thm:ctrb-bounded and the rate of @prop:ctrb-short-time for one input to papers of 1980 and 1988.

## Where it goes

Chapter 3 treats observability, the dual property, and meets the Gramian again for the outputs. Chapter 4 places the roots of $\det(sI - A - BK)$ where we like, exactly for controllable pairs. For stabilization it uses the block $A_{22}$ of @thm:ctrb-decomposition, the test of Hautus, and a Gramian with $e^{-As}$. Section 11.8 applies @cor:ctrb-local along a curve that is not constant.

## Other books

Chapter 3 of the book of Sontag [@sontag1998] treats the rank condition, the test of Hautus, systems that change with time, local controllability and bounded controls, close to the order of this chapter. Chapter 3 of the book of Trentelman, Stoorvogel and Hautus [@trentelmanstoorvogelhautus2001] treats controllability and its tests, in a book that works with subspaces. The book of Hespanha [@hespanha2018] treats controllability and the Gramians in the language of the state. Part 1 of the book of Coron [@coron2007] begins with a survey of linear systems of finite dimension, and then turns to partial differential equations.

In Mathlib [@mathlib2026], `Matrix.rank` is the rank of a matrix, and `Matrix.rank_mul_eq_right_of_isUnit_det` says that an invertible factor does not change it. The theorem of Cayley and Hamilton is `Matrix.aeval_self_charpoly`. `Matrix.fromCols` puts blocks side by side, as in $[B, AB]$. For @cor:ctrb-local, `HasStrictFDerivAt.map_nhds_eq_of_surj` says that a map with an onto derivative sends neighbourhoods onto neighbourhoods.
