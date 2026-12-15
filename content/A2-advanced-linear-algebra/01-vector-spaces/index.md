---
title: Vector spaces over a field
---

The plane over the field $\mathbb{F}_3$ has nine points. Each coordinate is 0, 1 or 2, and the arithmetic is the arithmetic of remainders after division by 3. A line through the origin is the set of multiples $t(a, b)$ of one nonzero vector, so it has three points. @fig:fld-opening shows the four lines of this plane that pass through the origin. They look broken, because a line leaves the square on one side and comes back on the other side. But each of them is a subspace in the sense of A1: it contains $0$, and it is closed under sums and under multiples.

::: figure fig:fld-opening {fig=a2-fld-opening width=0.95}
The plane over $\mathbb{F}_3$. (a) The nine points and the four lines through the origin, the multiples of $(1, 0)$, $(0, 1)$, $(1, 1)$ and $(1, 2)$. The line of $(1, 2)$ is drawn in two pieces, since it leaves the square and comes back. (b) The real line $y = 2x$ passes through $(0, 0)$, $(1, 2)$ and $(2, 4)$; modulo 3 the point $(2, 4)$ becomes $(2, 1)$, the third point of the line of $(1, 2)$ over $\mathbb{F}_3$.
:::

A1 used fields other than $\mathbb{R}$ only in Section 4.7, for a code over $\mathbb{F}_2$. This volume works over any field from the start, and most of A1 carries over with no change. Two things are new. A finite field gives finite spaces, so we can count vectors, lines and subspaces. And a space can have no finite basis, as the polynomials and the sequences do. Then a basis needs infinite families, and its existence needs an axiom of set theory, Zorn's lemma.

The chapter first builds the finite fields $\mathbb{F}_p$ and the characteristic of a field. It then extends independence and bases to families indexed by any set, proves with Zorn's lemma that every space has a basis, and shows that any two bases have the same size. The last two sections put the linear maps from $V$ to $W$ together in one space, and let the field change. Then $\mathbb{C}^n$ is a space over $\mathbb{R}$ of dimension $2n$, and a finite field has a prime power of elements.

## Goals

After this chapter you can:

- compute in $\mathbb{F}_p$, find inverses with the extended Euclidean algorithm, and prove that $\mathbb{Z}/n\mathbb{Z}$ is a field exactly when $n$ is a prime;
- find the characteristic and the prime field of a field;
- solve linear systems and find ranks over $\mathbb{F}_p$ and over $\mathbb{Q}$, and explain why the rank of a matrix of integers can depend on the field;
- work with families of vectors indexed by an infinite set, and with combinations of finite support;
- state Zorn's lemma and use it to prove that every vector space has a basis;
- prove that two bases of a space have the same cardinality, and show that $\mathbb{R}$ has uncountable dimension over $\mathbb{Q}$;
- count the subspaces of dimension $k$ in $\mathbb{F}_q^n$;
- give $\operatorname{Hom}(V, W)$ its structure of a vector space and find its dimension;
- change the field of scalars, and use the tower law to count the elements of a finite field.

## Prerequisites

From A1 you need [[vector-space|vector spaces]] and [[subspace|subspaces]] (Chapter 4), the definition of a [[field]] and the field $\mathbb{F}_2$ (Section 4.7), [[linear-independence|independence]], [[basis|bases]] and [[dimension]] (Chapter 5), and [[linear-map|linear maps]] with their [[matrix-of-map|matrices]] (Chapter 6). From the companion volume on proofs you need [[congruence>|congruences]] and [[bezout-identity>|Bézout's identity]] (Chapters 8 and 9), [[indexed-family>|indexed families]], [[partial-order>|partial orders]] and [[maximal-element>|maximal elements]] (Chapter 6), and [[countable-set>|countable sets]] and [[cardinality>|cardinality]] (Chapter 10).
