---
title: Closed subgroups and homogeneous spaces
---

Walk along a straight line on a torus. If the slope is $2/3$, you are back at the start after a finite time. If the slope is $\sqrt 2$, you never come back, but you come as close to the start as you like, again and again. @fig:gsub-opening shows the two walks.

::: figure fig:gsub-opening {fig=g12-gsub-opening width=1.0}
Two lines through $(0, 0)$ on the torus $\mathbb{R}^2/\mathbb{Z}^2$, drawn as a square with opposite sides glued. (a) The line of slope $2/3$ closes. It is a circle of length $\sqrt{13}$. (b) The line of slope $\sqrt 2$ for $0 \le t \le 29$. The marked points of the left side have the heights $n\sqrt 2$ modulo $1$ for $n = 5$, $12$ and $29$.
:::

Both lines are subgroups of the torus. The first is a circle inside it. The second is a smooth curve, but no picture near the start shows it as one curve. The difference between the two decides which subgroups of a Lie group are again Lie groups, and which quotients are manifolds. The answer is a topological condition that is easy to test: the subgroup must be closed.

Section 3.1 studies the two lines. Section 3.2 proves that a closed subgroup of any Lie group is a Lie group, and Section 3.3 describes the subgroups that are not closed. Section 3.4 makes the set of cosets of a closed subgroup into a manifold. In Section 3.5 each orbit is such a manifold, and frames, subspaces and flags are examples. A group is a bundle over its quotient (Section 3.6), and an exact sequence compares their fundamental groups. Section 3.7 uses it for $SU(n)$, $U(n)$, $Sp(n)$ and $SO(n)$. Section 3.8 splits a group of matrices into a compact group and a vector space, and Section 3.9 computes.

## Goals

After this chapter you can:

- decide if a subgroup of a Lie group is a Lie group, and find its Lie algebra;
- tell an embedded subgroup from one that is only immersed;
- use the smooth structure of $G/H$, and find its dimension;
- describe an orbit as a quotient, and find its dimension from the Lie algebra;
- compute fundamental groups and components with the exact sequence of $H \subseteq G \to G/H$;
- find the maximal compact subgroup of a group of matrices that is given by equations;
- compute the polar factor of a matrix, with a bound for the error.

## Prerequisites

From Chapter 1: the classical groups, components and $\operatorname{Ad}$. From Chapter 2: the exponential map and the first terms of the Baker-Campbell-Hausdorff formula. From G4: Chapter 12, submersions and slice charts. From G5: the fundamental group. From A2: the polar decomposition in Chapter 9.
