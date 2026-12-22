---
title: Summary
---

- The $r$-dimensional subspaces of $k^n$ are the points of a projective variety, the Grassmannian variety. A subspace goes to its Plücker coordinates, the $r \times r$ minors of a matrix whose rows are a basis (@thm:grsm-embedding).
- The charts $p_I \ne 0$ are affine spaces $\mathbb{A}^{r(n - r)}$. So $\mathrm{Gr}(r, n)$ is smooth, irreducible and rational, of dimension $r(n - r)$ (@prop:grsm-charts).
- The lines of $\mathbb{P}^3$ form the Klein quadric $Q = 0$ in $\mathbb{P}^5$. Two lines meet or are equal if and only if $B(p, p') = 0$. The planes in the quadric are the sets $\Pi_a$ and $\Pi_h$, and its lines are the pencils (@prop:grsm-klein).
- An incidence variety consists of pairs in a given position. The fibres of one projection give its dimension and show that it is irreducible, and the other projection answers the question (@prop:grsm-incidence).
- The lines that meet an irreducible curve in $\mathbb{P}^3$ form an irreducible variety of dimension $3$ (@prop:grsm-meeting).
- Every surface of degree $3$ in $\mathbb{P}^3$ contains a line, and a general one contains only finitely many. A general surface of degree $d \ge 4$ contains none (@thm:grsm-lines-surfaces).
- The reduced echelon form sorts the subspaces into $\binom{n}{r}$ Schubert cells, and each cell is an affine space. Over $\mathbb{F}_q$ this gives the number of the subspaces (@thm:grsm-cells). There are $(q^2 + 1)(q^2 + q + 1)$ lines in $\mathbb{P}^3$ over $\mathbb{F}_q$.
- If $\Delta \ne 0$, exactly two lines meet four given lines in $\mathbb{P}^3$. In suitable coordinates the transversals belong to the eigenlines of a $2 \times 2$ matrix (@thm:grsm-four-lines).
- The Schubert calculus writes "and" as a product and "or" as a sum. For lines in $\mathbb{P}^3$ it gives $\sigma_1^4 = 2\sigma_{22}$ (@prop:grsm-rules). In characteristic $0$ the numbers are correct for general flags in every Grassmannian (@thm:grsm-schubert, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_a$ | the line of the points $[sa : ta]$, a common transversal of $L_1$, $L_2$ and $L_3$ | @sec:grsm-opening |
| $\mathrm{Gr}(r, n)$ | the Grassmannian, the variety of the $r$-dimensional subspaces of $k^n$ | @sec:grsm-variety |
| $p_I$, $p_{ij}$ | the Plücker coordinates of a subspace, of a line | @sec:grsm-variety |
| $G_I$ | the chart $p_I \ne 0$ | @sec:grsm-variety |
| $Q$ | the quadratic form of the Klein quadric | @sec:grsm-klein |
| $B$ | the symmetric bilinear form of $Q$ | @sec:grsm-klein |
| $\Pi_a$, $\Pi_h$ | the lines through the point $a$, the lines in the plane $h$ | @sec:grsm-klein |
| $\mathrm{Fl}(r_1, \dots, r_m; n)$ | the variety of the chains of subspaces of these dimensions | @sec:grsm-incidence |
| $\mathcal{L}(X)$ | the variety of the lines on the surface $X$ | @sec:grsm-lines |
| $C_I$ | the Schubert cell of the subspaces with the pivots $I$ | @sec:grsm-schubert |
| $d(I)$ | the dimension of the cell $C_I$ | @sec:grsm-schubert |
| $X_I$ | the Schubert variety, the closure of $C_I$ | @sec:grsm-schubert |
| $\Delta$ | the determinant that decides whether four lines have exactly two transversals | @sec:grsm-four-lines |
| $\sigma_1$, $\sigma_2$, $\sigma_{11}$, $\sigma_{21}$, $\sigma_{22}$ | the conditions on a line in the Schubert calculus | @sec:grsm-four-lines |
