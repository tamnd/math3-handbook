---
title: Summary
---

- A linear program minimizes a linear cost over a polyhedron. Slack, surplus and split variables bring every linear program to the standard form "minimize $\langle c, x \rangle$ subject to $Ax = b$, $x \ge 0$" (@def:lpsx-linear-program, @def:lpsx-standard-form, @def:lpsx-transportation).
- A basis is a list of $m$ independent columns. The basic feasible solutions are the extreme points of the feasible set. Every polyhedron is a polytope plus a finitely generated cone, and a finite optimal value is attained at a basic feasible solution (@def:lpsx-basic-solution, @def:lpsx-basic-feasible, @prop:lpsx-bfs-extreme, @lem:lpsx-cone-generated, @thm:lpsx-minkowski-weyl, @thm:lpsx-fundamental).
- The simplex method moves from a basis to a neighbour. The reduced costs test optimality and choose the entering variable, and the ratio test chooses the leaving variable or proves that the cost is unbounded. Without degeneracy the method stops (@def:lpsx-reduced-cost, @prop:lpsx-cost-identity, @prop:lpsx-optimality-test, @prop:lpsx-ratio-test, @prop:lpsx-unbounded, @def:lpsx-tableau, @prop:lpsx-pivot, @alg:lpsx-tableau, @thm:lpsx-simplex-finite).
- At a degenerate vertex a pivot can leave the point in place, and Dantzig's rule can cycle, as on Beale's example. Bland's rule of the smallest index never cycles (@def:lpsx-degenerate, @prop:lpsx-beale-cycles, @def:lpsx-bland, @thm:lpsx-bland).
- Phase one minimizes the sum of artificial variables. It finds a basic feasible solution, deletes redundant rows, or gives a Farkas certificate of infeasibility. Every linear program is infeasible, unbounded or has an optimal basic feasible solution (@prop:lpsx-phase-one, @alg:lpsx-two-phase, @cor:lpsx-three-outcomes).
- The dual of a linear program is a linear program. Weak duality is one line, and the duality theorem needs no condition. Complementary slackness characterizes optimal pairs, the optimal dual solution is read from the last tableau, and its entries are the shadow prices of the constraints (@def:lpsx-dual, @prop:lpsx-weak-duality, @thm:lpsx-duality, @prop:lpsx-complementary-slackness, @prop:lpsx-four-cases, @prop:lpsx-shadow-prices).
- The minimax theorem for matrix games follows from duality, and a linear program computes the value and the optimal strategies. The dual of the transportation problem has prices at the plants and the markets. On the Klee-Minty cube Dantzig's rule visits all $2^n$ vertices, but on random problems the method takes few pivots (@def:lpsx-matrix-game, @thm:lpsx-minimax, @alg:lpsx-game, @prop:lpsx-transport-dual, @prop:lpsx-klee-minty).
- The revised simplex method keeps a factorization of the basis matrix in place of the tableau, updates it at each pivot, and keeps it sparse (@alg:lpsx-revised).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A_B$ | the $m \times m$ matrix of the columns of a basis $B$ | @sec:lpsx-geometry |
| $x_B$ | the basic variables, $x_B = A_B^{-1} b$ | @sec:lpsx-geometry |
| $\bar c_j$ | the reduced cost of the variable $x_j$, $\bar c_j = c_j - \langle A_j, y \rangle$ | @sec:lpsx-simplex |
| $y$ | the multipliers of a basis, $y = A_B^{-\mathsf T} c_B$, and a point of the dual problem | @sec:lpsx-simplex |
