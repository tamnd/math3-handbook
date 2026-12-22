---
title: Modules over a ring
---

Four modules sit side by side in @fig:lmod-opening. The clock $\mathbb{Z}/12$ is a module over $\mathbb{Z}$: an integer $n$ moves a point $n$ steps. The plane $k^2$ with a matrix $A$ is a module over $k[x]$: a polynomial $f$ acts as $f(A)$. The columns $k^2$ are a module over the ring $M_2(k)$ of all $2 \times 2$ matrices. And the quaternions act on $\mathbb{R}^4$ by multiplication from the left. A4 handled the first two, since $\mathbb{Z}$ and $k[x]$ are commutative. The last two need a ring in which $rs \neq sr$, and they are as natural as the first two.

::: figure fig:lmod-opening {fig=a6-lmod-opening width=0.95}
Four modules. From left to right: $\mathbb{Z}/12$ as a clock, with $5$ acting as five steps. The plane $\mathbb{Q}^2$ with the matrix $\operatorname{diag}(1, 2)$, which keeps the two axes and turns the vector $(1, 1)$ to $(1, 2)$. The columns $k^2$ with the matrix $E_{12}$ of $M_2(k)$, which sends $e_2$ to $e_1$ and $e_1$ to $0$. The quaternions acting on $\mathbb{R}^4$, with $i$ sending $1 \mapsto i \mapsto -1$ and $j \mapsto k \mapsto -j$.
:::

This chapter defines modules over any ring and checks which facts of A4 survive. It starts with abelian groups, a vector space with one matrix, and a vector space with two matrices that commute. Then it allows matrix rings, group algebras $k[G]$, the quaternions and the Weyl algebra. A module over such a ring has a side, and the opposite ring $R^{\mathrm{op}}$ moves between left and right modules. The ring of endomorphisms of a module reverses the order of products, turns a free module into matrices, and finds the direct summands through its idempotents. Quivers give rings whose modules are pictures of vector spaces and matrices. The chapter ends with a surprise: over the ring of endomorphisms of a vector space with a countable basis, $R \cong R^2$, so a free module need not have a rank. A short Go package computes the commutant of a list of matrices and lists the submodules of a finite module, and the later chapters use it.

## Goals

After this chapter you can:

- give the module structures on a small abelian group, on a vector space with one matrix, and on a vector space with two commuting matrices, and list their submodules;
- check whether a given action is a left module, a right module or a bimodule, and pass between right $R$-modules and left $R^{\mathrm{op}}$-modules;
- say which results of A4 hold over any ring, and give examples where $\operatorname{Hom}_R(M, N)$ is not a module and $rM$ is not a submodule;
- compute $\operatorname{End}_R(M)$ for small modules, prove $\operatorname{End}_R(R) \cong R^{\mathrm{op}}$ and $\operatorname{End}_R(R^n) \cong M_n(R^{\mathrm{op}})$, and find direct summands from idempotents;
- describe a representation of a quiver as a module over its path algebra, and split a representation of one arrow by the rank;
- prove that a ring with a map to a division ring has invariant basis number, and write out the isomorphism $R \cong R^2$ for the ring of endomorphisms of a space of countable dimension.

## Prerequisites

From A4 you need [[ring|rings]], [[ideal|ideals]] and the center of a ring (Chapter 1), and maximal ideals (Chapter 2). You also need the whole of Chapter 8 on [[module|modules]] over a commutative ring: [[submodule|submodules]], [[quotient-module|quotient modules]], [[module-homomorphism|homomorphisms]], [[module-direct-sum|direct sums]] and [[free-module|free modules]]. From A4, Chapter 10, or A2, Chapter 7, you need the module $V_A$ of a matrix. From A3 you need groups and their actions (Chapter 4). From A1 you need matrices, the rank and the exchange lemma.
