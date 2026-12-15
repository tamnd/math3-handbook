---
title: Binomial coefficients
---

Row 4 of Pascal's triangle reads 1, 4, 6, 4, 1. F1 Chapter 7 built it by Pascal's rule, each entry the sum of the two above it. Chapter 2 met the same numbers as counts: there are 6 ways to choose 2 of 4 people. Add up row 4 and you get 16, the number of all subsets of a set of four. Add it up with alternating signs, $1 - 4 + 6 - 4 + 1$, and you get 0. Each such fact is an identity, and each identity has a reason. This chapter gives the reasons.

::: figure fig:subset-layers {fig=d1-subset-chain width=0.8}
The eight subsets of $\{1, 2, 3\}$ as the corners of a cube, seen along its long diagonal and drawn by size from bottom to top. An edge joins two subsets that differ in one element. The levels hold $1, 3, 3, 1$ subsets, which is row 3 of Pascal's triangle. The four subsets without 3 form the grey face, the four with 3 form the coloured face, and the dashed edges add the element 3.
:::

A binomial coefficient has two meanings, a rule and a count, and Section 1 proves that they agree; @fig:subset-layers shows the idea on a cube. Then the chapter proves identities in two styles. A proof by counting finds a set that both sides count. A proof by algebra expands a power of $1 + x$ and compares coefficients. The middle of the row gets special attention: the central coefficient $\binom{2n}{n}$ is the largest entry of its row, and we bound it by powers of 4. Lattice paths that must stay below a line lead to the reflection principle and to the ballot problem, a question about an election. The chapter ends with the triangle modulo a prime, where rows of length $2^k$ make a pattern of triangles inside triangles.

## Goals

After this chapter you can:

- prove that Pascal's rule and the count of $k$-subsets define the same numbers $\binom{n}{k}$;
- prove binomial identities by counting a set in two ways, among them symmetry, the hockey stick and Vandermonde's identity;
- prove identities with the binomial theorem, by putting values in for $x$ or by taking derivatives;
- bound the central binomial coefficient $\binom{2n}{n}$ between $4^n/(2n+1)$ and $4^n$;
- count the lattice paths that avoid a line by the reflection principle, and solve the ballot problem;
- compute binomial coefficients modulo a prime with Lucas's theorem, and explain the pattern of the triangle modulo 2.

## Prerequisites

You need Chapter 2: [[combination|combinations]], the formula $\binom{n}{k} = n!/(k!\,(n-k)!)$ of @thm:count-combinations, and the lattice paths of Section 2.2. You need Chapter 1 for the [[sum-rule|sum rule]], [[bijective-proof|bijective proofs]] and [[double-counting|double counting]]. From F1 Chapter 7 you need the [[binomial-coefficient|binomial coefficients]] defined by Pascal's rule, [[pascal-triangle|Pascal's triangle]] and the binomial theorem. Section 6 uses congruences modulo a prime from F1 Chapter 9.
