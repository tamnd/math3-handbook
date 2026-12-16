---
title: The canonical forms of A2 recovered
---

A2, Chapters 6 and 7 classified the square matrices over a field up to similarity. It built the Jordan form from generalized eigenspaces and chains, and the rational canonical form from cyclic subspaces and the Smith form of $xI - A$. Each proof was made for its purpose. Chapter 9 of this book proved one theorem for every finitely generated module over a principal ideal domain. This chapter applies that theorem to the ring $F[x]$ and the module $V_A$ of a matrix, and gets both forms of A2 as corollaries.

@fig:canf-opening shows the whole path for one matrix. The matrix $A$ presents the module $V_A$ through $xI - A$. The Smith normal form of $xI - A$ gives the invariant factors, and they give the rational canonical form. Their prime power factors, the elementary divisors, give the Jordan form when the eigenvalues lie in $F$.

::: figure fig:canf-opening {fig=a4-canf-opening width=1.0}
One matrix and its three forms. Left: a $3 \times 3$ matrix $A$ of integers. Second: the Smith normal form of $xI - A$ over $\mathbb{Q}[x]$, with the one invariant factor $(x - 1)^2(x - 2)$. Third: the rational canonical form, the companion matrix of that factor. Right: the Jordan form, with the blocks $J_2(1)$ and $J_1(2)$ shaded.
:::

The chapter first reads $V_T$ as a finitely generated torsion module over $F[x]$, and proves that $xI - A$ presents it. The structure theorem then gives the rational canonical form, the test for similarity and the Jordan form. The ranks of the powers of $A - \lambda I$ count the Jordan blocks, by the counting argument of the uniqueness theorem. The Cayley-Hamilton theorem and the test for a diagonalizable matrix follow from the invariant factors. A dictionary matches the abelian groups of A3 with the operators of A2. The chapter ends with the similarity classes of the $2 \times 2$ matrices over a finite field. A Go package computes the rational form and the Jordan form of a rational matrix with the Smith normal form of Chapter 9.

## Goals

After this chapter you can:

- read an operator $T$ on a vector space as a finitely generated torsion module $V_T$ over $F[x]$, and its invariant subspaces as submodules;
- prove that $xI - A$ is a presentation matrix of $V_A$ over every field;
- get the rational canonical form of a matrix from the Smith normal form of $xI - A$, and prove its existence and uniqueness from the structure theorem;
- decide whether two matrices are similar, and show that similarity does not depend on the field;
- get the Jordan form from the elementary divisors, and count the Jordan blocks from the ranks of the powers of $A - \lambda I$;
- prove the Cayley-Hamilton theorem again, find the minimal polynomial from the invariant factors, and decide whether a matrix is diagonalizable;
- translate a statement about finite abelian groups into one about operators, and back;
- count the similarity classes of the $2 \times 2$ matrices over a finite field, and the conjugacy classes of $\mathrm{GL}_2$ over it.

## Prerequisites

From Chapter 4 you need that $F[x]$ is a [[euclidean-domain|Euclidean domain]], so a [[principal-ideal-domain|principal ideal domain]], and that an irreducible polynomial generates a [[maximal-ideal|maximal ideal]]. From Chapter 8 you need [[module|modules]], [[submodule|submodules]], [[cyclic-module|cyclic modules]], [[module-direct-sum|direct sums]], [[module-presentation|presentation matrices]] and annihilators. From Chapter 9 you need the [[smith-normal-form|Smith normal form]], the [[structure-theorem-pid|structure theorem]], [[module-invariant-factors|invariant factors]] and [[module-elementary-divisors|elementary divisors]] of a module, and the proof of @thm:snf-uniqueness. From A2 you need the [[module-of-operator|module of an operator]], [[cyclic-subspace|cyclic subspaces]], [[companion-matrix|companion matrices]], the [[minimal-polynomial|minimal polynomial]], [[jordan-block|Jordan blocks]], the [[jordan-form|Jordan form]] and the [[rational-canonical-form|rational canonical form]]. From A3 you need [[conjugacy-class|conjugacy classes]], [[centralizer|centralizers]] and the [[general-linear-group|general linear group]].
