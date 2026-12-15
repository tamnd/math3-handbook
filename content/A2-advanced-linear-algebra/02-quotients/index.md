---
title: Quotients
---

Let $W$ be a line through the origin in the plane. The lines parallel to $W$ fill the plane, and each point lies on exactly one of them. @fig:quo-opening draws five of them. A second line $L$ through the origin, not equal to $W$, meets each parallel line in exactly one point. So the parallel lines match the points of $L$, and the set of parallel lines is, in a precise sense, a line. This chapter makes that sense precise. The parallel lines are the cosets of $W$, they form a vector space $V/W$, and the matching with $L$ is an isomorphism.

::: figure fig:quo-opening {fig=a2-quo-opening width=0.85}
The plane cut into the lines parallel to $W$, the span of $(2, 1)$. Each parallel line is a coset $v + W$. The vertical line $L$ meets each coset once. The points $v$ and $v'$ lie on the same coset, so $v + W$ and $v' + W$ are two names of one element of $\mathbb{R}^2/W$.
:::

A quotient forgets the part of a vector that lies in $W$. It is the tool for statements of the form "$T$ is one to one once we ignore its kernel", and it gives the dimension formulas of A1 one common proof. It also needs no choice: a complement of $W$, which A1 and Chapter 1 used for the same purpose, has to be picked, while $V/W$ depends only on $V$ and $W$. That is why quotients, and not complements, carry over to rings, groups and modules in later volumes.

The chapter defines cosets and the quotient space, proves the universal property and the three isomorphism theorems, and measures the size of $W$ inside $V$ by its codimension. It ends with exact sequences, a compact way to write the dimension formulas.

## Goals

After this chapter you can:

- decide when two cosets $u + W$ and $v + W$ are equal, and describe the cosets of lines and planes;
- define the quotient space $V/W$ and the quotient map, and prove that the operations on cosets are well defined;
- compute in $F^n/W$ with a normal form for each coset;
- use the universal property to define maps on $V/W$, and prove the first, second and third isomorphism theorems;
- find the codimension of a subspace, also in infinite dimension;
- check that a sequence of linear maps is exact, and use exact sequences to count dimensions.

## Prerequisites

From A1 you need [[subspace|subspaces]], [[subspace-sum|sums of subspaces]] (Chapter 4), [[basis|bases]] and [[dimension]] (Chapter 5), and [[kernel|kernels]], [[image|images]] and the rank-nullity theorem (Chapter 6). From the companion volume on proofs you need [[equivalence-relation>|equivalence relations]] and [[quotient-set>|quotient sets]] (Chapter 6). From Chapter 1 you need bases of infinite-dimensional spaces and [[hom-space|the space of linear maps]].
