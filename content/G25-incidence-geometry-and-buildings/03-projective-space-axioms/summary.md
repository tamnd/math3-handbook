---
title: Summary
---

- A synthetic projective space has points and lines with three axioms. Two different points are on exactly one line. A line that meets two sides of a triangle, not at their common corner, meets the third side. Each line has at least three points (@def:vebl-space, @lem:vebl-triangle). The subspaces of dimension $1$ and $2$ of a vector space give one (@prop:vebl-linear).
- If $U$ is a nonempty subspace and $P$ a point outside, then $\langle U, P \rangle$ is the union of the lines from $P$ to the points of $U$ (@lem:vebl-join). So bases behave as in linear algebra, and each subspace has a dimension (@thm:vebl-basis).
- For subspaces of finite dimension $\dim U + \dim W = \dim \langle U, W \rangle + \dim (U \cap W)$, where the empty set has the dimension $-1$ (@thm:vebl-dimension-formula). Each line meets each hyperplane (@prop:vebl-hyperplane).
- In a space of dimension at least $3$ the figure of Desargues always closes, also for two triangles in one plane (@thm:vebl-desargues). So a plane is a part of such a space if and only if it is a plane over a division ring (@cor:vebl-embedding).
- In a space of dimension at least $3$ all possible central collineations exist (@thm:vebl-central).
- Each synthetic projective space of dimension at least $3$, finite or infinite, is $\mathbf{P}(V)$ for a right vector space $V$ over a division ring, and it determines this ring (@thm:vebl-veblen-young). The finite ones are the spaces $\mathbf{P}^d(\mathbb{F}_q)$ (@cor:vebl-finite).
- $\mathbb{F}_q^n$ is the union of subspaces of dimension $m$ that meet only in $0$ if and only if $m$ divides $n$ (@thm:vebl-spread).
- The $35$ lines of $\mathbf{P}^3(\mathbb{F}_2)$ fall into seven spreads of five lines, and this solves the puzzle of the fifteen girls (@ex:vebl-kirkman).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{P}$ | a synthetic projective space | @sec:vebl-axioms |
| $AB$ | the line through the points $A$ and $B$ | @sec:vebl-axioms |
| $\mathbf{P}(V)$ | the space of the subspaces of dimension $1$ of $V$ | @sec:vebl-axioms |
| $\langle S \rangle$ | the smallest subspace that contains $S$ | @sec:vebl-dimension |
| $\dim U$ | the dimension, one less than the number of points in a basis | @sec:vebl-dimension |
| $\Gamma(C, H)$ | the collineations that fix the points of $H$ and the lines through $C$ | @sec:vebl-central |
| $T$, $T_C$ | the elations with the axis $H$, and those with the centre $C$, each with $1$ | @sec:vebl-veblen-young |
| $T_k$ | the union of the groups $T_C$ with $C$ on the line $k$ | @sec:vebl-veblen-young |
| $K$ | the endomorphisms of $T$ that keep each $T_C$ | @sec:vebl-veblen-young |
