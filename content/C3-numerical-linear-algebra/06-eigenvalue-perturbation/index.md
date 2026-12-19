---
title: Perturbation theory for eigenvalues
---

@fig:ept-opening shows the eigenvalues of a Jordan block of order 16 after one entry of size $10^{-16}$ was added in its corner. The eigenvalue 0 has split into 16 eigenvalues on the circle of radius 0.1.

::: figure fig:ept-opening {fig=c3-ept-opening width=0.9}
The eigenvalue 0 of the Jordan block $J$ of order 16 (black), and the 16 eigenvalues of $J + E$, where $E$ has the single entry $10^{-16}$ in the corner $(16, 1)$ (accent). They lie on the circle $\lvert z \rvert = 0.1$ (dashed); the computed values have modulus 0.1 to 12 digits.
:::

A computed eigenvalue is the exact eigenvalue of a nearby matrix, so its accuracy is a question of perturbation theory. How far can the eigenvalues of $A + E$ lie from those of $A$?

For a normal matrix the answer is at most $\lVert E \rVert_2$. For other matrices it depends on how far the matrix is from normal, which we measure by the condition numbers of the eigenvalues, the departure from normality and the pseudospectra. Hermitian matrices get sharp bounds for eigenvalues and invariant subspaces. The last section studies the field of values and the transient growth of $\lVert A^k \rVert$ and $\lVert e^{tA} \rVert$.

The programs are in `examples/C3/pspec/`.

## Goals

After this chapter you can:

- compute the left and right eigenvectors of a simple eigenvalue and its condition number;
- bound the eigenvalues of $A + E$ by the Bauer-Fike theorem and by Henrici's departure from normality;
- bound the eigenvalues of a perturbed Hermitian matrix by Weyl, Hoffman-Wielandt and Kato-Temple;
- find the canonical angles between two subspaces and bound the rotation of an invariant subspace by the sin theta theorem;
- define the pseudospectra in three equivalent ways and compute them on a grid;
- compute the field of values, and read the transient growth of $\lVert A^k \rVert$ and $\lVert e^{tA} \rVert$ from it and from the pseudospectra.

## Prerequisites

From A2 you need [[eigenvalue|eigenvalues]] and [[eigenvector|eigenvectors]], the [[schur-form|Schur form]] (@thm:spec-schur), [[normal-operator|normal]] and [[self-adjoint-operator|Hermitian]] matrices, Gershgorin's theorem (@thm:man-gershgorin), the Bauer-Fike theorem (@prop:man-bauer-fike), and the theorems of Courant-Fischer and Weyl (@thm:man-courant-fischer, @cor:man-weyl). From C1 you need the [[eigenvalue-condition-number|condition number of an eigenvalue]] (@def:evc-eigenvalue-condition, @prop:evc-condition-first-order) and the perturbed Jordan block (@prop:evc-jordan-perturbation). From A1 and Chapter 5 you need the [[singular-value|singular values]] and the [[spectral-norm|spectral norm]].
