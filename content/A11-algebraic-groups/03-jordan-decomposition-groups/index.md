---
title: The Jordan decomposition
---

Let $k$ be algebraically closed. An invertible matrix $g$ is the product $g = g_sg_u$ of a diagonalizable matrix $g_s$ and a matrix $g_u$ with $g_u - 1$ nilpotent, and the two factors commute. The matrix $u = 1 + E_{12}$ is its own unipotent factor. In characteristic $3$ its powers run through three matrices, and in characteristic $0$ they are infinitely many points on a line (@fig:jdgr-opening).

::: figure fig:jdgr-opening {fig=a11-jdgr-opening width=0.8}
The powers $u^m = 1 + mE_{12}$, drawn by the entry $m$. Left: in characteristic $3$ the powers $1$, $u$, $u^2$ form a cycle, and $u^3 = 1$. Right: in characteristic $0$ the points $m \in \mathbb{Z}$ lie on the line $\mathbb{G}_a$, and their closure is the whole line.
:::

This chapter proves that the two factors of an element of an algebraic group $G \subseteq \mathrm{GL}_n$ lie in $G$. They do not depend on the choice of the embedding, and each homomorphism keeps them. So "semisimple" and "unipotent" are properties of the elements of $G$. We then study the groups whose elements are all unipotent: they fix a flag, so they are nilpotent. A commutative group is the product of its semisimple part and its unipotent part. In characteristic $0$ each unipotent element lies on a copy of $\mathbb{G}_a$, and in characteristic $p$ it has finite order.

## Goals

After this chapter you can:

- find the semisimple and the unipotent part of an element of $\mathrm{GL}_n$ and of its closed subgroups;
- prove that homomorphisms and differentials keep the Jordan decomposition;
- put a group of unipotent matrices into upper triangular form, and prove that it is nilpotent;
- split a commutative group as $G_s \times G_u$;
- say how unipotent elements differ in characteristic $0$ and in characteristic $p$;
- decide which sets of elements and which conjugacy classes are closed.

## Prerequisites

From Chapter 2 you need [[linear-algebraic-group|linear algebraic groups]], [[rational-module-algebraic-group|rational modules]], the embedding @prop:lnag-embedding, the [[identity-component-algebraic-group|identity component]] (@thm:lnag-identity-component), images of homomorphisms (@prop:lnag-image) and the [[lie-algebra-of-algebraic-group|Lie algebra]] with the differential (@thm:lnag-lie-algebra). From F14 you need the multiplicative Jordan decomposition of one invertible map (@lem:tnag-jordan), [[comodule|comodules]] and the fundamental theorem of coalgebras (@thm:rphf-finiteness). From A2 you need the [[jordan-chevalley-decomposition|Jordan-Chevalley decomposition]] (@thm:minp-jordan-chevalley), [[semisimple-operator|semisimple]] and [[nilpotent-operator|nilpotent operators]], and common eigenvectors (@prop:inv-common-eigenvector). From A6 you need [[semisimple-module|semisimple modules]] (@thm:ssm-equivalent) and [[schur-lemma|Schur's lemma]] over an algebraically closed field (@prop:ssm-schur-closed). From A3 you need the [[unitriangular-group|unitriangular group]] and [[nilpotent-group|nilpotent groups]].

## Conventions

As in Chapter 2, $k$ is algebraically closed, and $p$ is its characteristic exponent, so $p = 1$ when $\operatorname{char} k = 0$. All groups are linear algebraic groups over $k$, and $k[G]$ is the coordinate ring of $G$. For a closed subgroup $H$ of $G$ we write $J_H$ for its ideal. Matrices act on column vectors, and $E_{ij}$ is the matrix unit. An operator on a finite-dimensional space is *semisimple* when it is diagonalizable, as in A2. An invertible operator $T$ is *unipotent* when $T - 1$ is nilpotent. We write $T = T_s + T_n$ for the Jordan-Chevalley decomposition of A2, and $T = T_sT_u$ for the multiplicative one of F14, with $T_u = 1 + T_s^{-1}T_n$. On $k[G]$ the right translation is $(\rho_gf)(x) = f(xg)$, and the left translation is $(\lambda_gf)(x) = f(g^{-1}x)$. The commutator of two elements is $(x, y) = xyx^{-1}y^{-1}$.
