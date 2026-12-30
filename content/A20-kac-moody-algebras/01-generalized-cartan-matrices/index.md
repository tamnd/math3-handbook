---
title: Generalized Cartan matrices
---

A complex semisimple Lie algebra has a Cartan matrix, a square matrix of integers with $2$ on the diagonal. This chapter starts from the other end. It takes any square matrix of integers with $2$ on the diagonal, entries $a_{ij} \le 0$ off it, and $a_{ij} = 0$ exactly when $a_{ji} = 0$. Each such matrix is of exactly one of three types: finite, affine or indefinite. We find all matrices of the first two types, with their diagrams, their marks and the two Coxeter numbers $h$ and $h^\vee$. The matrices of finite type are the Cartan matrices of A9. The rest of the volume builds a Lie algebra from each matrix and studies it.

::: figure fig:gcmx-opening {fig=a20-gcmx-opening width=0.95}
The vectors $v$ with $Pv \ge 0$, for the four matrices $P_1$, $P_2$, $P_3$ and $P_4$ of @sec:gcmx-opening. For $P_1$ they fill a wedge in the positive quadrant. For $P_2$ and $P_3$ they fill the line of a positive vector $\delta$ with $P\delta = 0$. For $P_4$ the wedge lies in the negative quadrant.
:::

## Goals

After this chapter you can:

- tell whether a matrix is a generalized Cartan matrix, draw its diagram, and pass between the convention $a_{ij} = \langle \alpha_i^\vee, \alpha_j \rangle$ of this volume and the matrix $C$ of A9;
- decide whether a matrix is symmetrizable from the products around its cycles, and compute the diagonal matrix $D$;
- prove that an indecomposable matrix is of exactly one of the three types;
- find its type from the Perron root of $2I - A$, from a positive vector, or from the form $B$;
- state and prove the lists of the matrices of finite and of affine type;
- compute the marks, the comarks, $h$ and $h^\vee$ of each affine diagram, and build the diagram of type $X^{(1)}$ from the highest root of type $X$;
- decide whether a matrix is hyperbolic, and prove that $E_{10}$ is hyperbolic with determinant $-1$.

## Prerequisites

You need the [[cartan-matrix|Cartan matrix]] of a [[root-system|root system]] (@def:dynk-cartan-matrix), its [[dynkin-diagram|Dynkin diagram]], and the classification of the connected diagrams (@thm:dynk-diagrams) from A9. @sec:gcmx-marks uses the [[highest-root|highest root]] (@def:dynk-highest-root) and the [[root-system-coxeter-number|Coxeter number]] (@prop:wgrp-coxeter-table). From A2 you need the [[perron-root|Perron root]] of a nonnegative [[irreducible-matrix|irreducible matrix]] (@thm:man-perron-frobenius), [[positive-definite|positive definite]] and [[positive-semidefinite|positive semidefinite]] forms, the [[signature|signature]] of a form, and Sylvester's law of inertia (@thm:form-sylvester).
