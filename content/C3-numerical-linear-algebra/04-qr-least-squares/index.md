---
title: QR factorization and least squares
---

A1 computed the QR factorization in two ways, by Gram-Schmidt and by Householder reflections, and found that they differ in accuracy. This chapter measures the difference and proves where it comes from. Take a matrix of 60 rows and 12 columns whose condition number is $10^{6}$. Classical Gram-Schmidt returns a $Q$ whose columns are orthogonal to about five digits. Modified Gram-Schmidt keeps about ten digits, and Householder QR keeps all sixteen. @fig:qrl-orthogonality shows the three behaviours for every condition number from 10 to $10^{14}$.

::: figure fig:qrl-orthogonality {fig=c3-qrl-orthogonality width=0.9}
The loss of orthogonality $\lVert I - Q^{\mathsf T} Q \rVert_2$ of four methods against $\kappa_2(A)$, for matrices of 60 rows and 12 columns, on scales of powers of ten. Classical Gram-Schmidt (accent dots) stays near or below the line $u \kappa^{2}$ and loses all orthogonality from $\kappa = 10^{9}$ on. Modified Gram-Schmidt (black dots) follows $u \kappa$. Classical Gram-Schmidt run twice (grey circles) and Householder QR (black squares) stay near $u$, the dashed line.
:::

The chapter first looks at the two tools that make $Q$ without loss, the reflection and the rotation. It gives their costs and the blocked form of a product of reflections, and computes rotations without overflow. Then it proves that Householder QR is backward stable. From this proof and an observation of Björck and Paige it derives the behaviour of modified Gram-Schmidt. The second half is about least squares. It proves the perturbation bound with its term in $\kappa^{2}$, and shows when the normal equations lose and when they do not. Then it treats the augmented system and ends with matrices that are close to rank deficient, where column pivoting usually reveals the rank and fails on the Kahan matrix.

The programs are in `examples/C3/qr/`, and each figure is drawn by a program in `figs/C3/` that checks its numbers.

## Goals

After this chapter you can:

- explain why classical Gram-Schmidt, modified Gram-Schmidt and Householder QR lose orthogonality at the rates $u \kappa^{2}$, $u \kappa$ and $u$;
- choose the sign of a Householder vector, apply a reflection without forming it, count the flops of Householder QR, and build the compact WY form of a product of reflections;
- compute a Givens rotation without overflow, and factor a Hessenberg matrix by $n - 1$ rotations;
- prove that Householder QR is backward stable, column by column;
- prove that modified Gram-Schmidt is Householder QR on a matrix with a block of zeros on top;
- bound the change of a least squares solution under a change of the data, and say when the normal equations are as good as QR;
- set up and scale the augmented system of a least squares problem;
- use QR with column pivoting to find the numerical rank, and know the Kahan matrix on which it fails.

## Prerequisites

From A1 you need the [[qr-factorization|QR factorization]] (@def:qr-factorization, @thm:qr), [[gram-schmidt|Gram-Schmidt]] (@alg:gram-schmidt), the [[householder-reflection|Householder reflection]] (@def:householder-reflection, @prop:orth-householder, @alg:householder-qr), the [[normal-equations|normal equations]] (@thm:normal-equations), least squares by QR (@thm:least-squares-qr) and its sensitivity to $b$ (@prop:lsq-sensitivity), and the [[pseudoinverse|pseudoinverse]] (@thm:pseudoinverse). From A2 you need the statement @prop:nla-householder-stable, which this chapter proves. From C1 you need the condition of the normal equations (@prop:dls-normal-equations-condition) and the backward error of a triangular solve (@thm:dls-triangular-backward). From Chapter 1 you need the [[condition-number|condition number]] and the 2-norm, and from Chapter 2 the model @eq:bks-model and the rules for $\gamma_n$ (@lem:bks-gamma-rules).
