---
title: Summary
---

1. A linear system can be read in two ways. In the row picture each equation is a line or a plane, and a solution is a point on all of them. In the column picture a solution is a list of weights that makes a combination of the columns equal to the right side.
2. The system is $A\mathbf{x} = \mathbf{b}$, where $A\mathbf{x}$ is the combination of the columns of $A$ with the entries of $\mathbf{x}$ as weights. The map $\mathbf{x} \mapsto A\mathbf{x}$ respects sums and multiples.
3. The three row operations (swap two rows, multiply a row by a nonzero number, add a multiple of one row to another) can be undone and do not change the solution set. Elimination with them, followed by back substitution, solves the grain problem of the opening: the three crops yield $9\frac{1}{4}$, $4\frac{1}{4}$ and $2\frac{3}{4}$ measures a bundle.
4. The Gauss-Jordan algorithm brings every matrix to reduced echelon form, and that form is unique. Its pivots are the pivots of the matrix, and their number is the rank.
5. The unknowns of the pivot columns are pivot variables; the others are free. Each free variable gives one special solution of $A\mathbf{x} = \mathbf{0}$, and every solution of $A\mathbf{x} = \mathbf{0}$ is a combination of the $n - \operatorname{rank} A$ special solutions in exactly one way.
6. $A\mathbf{x} = \mathbf{b}$ has a solution exactly when $\operatorname{rank}[A \mid \mathbf{b}] = \operatorname{rank} A$; otherwise row reduction produces the equation $0 = 1$.
7. The general solution of a consistent system is one particular solution plus every solution of $A\mathbf{x} = \mathbf{0}$: $\mathbf{x} = \mathbf{x}_p + c_1\mathbf{s}_1 + \dots + c_k\mathbf{s}_k$. So a real system has no solution, one, or infinitely many.
8. A homogeneous system with more unknowns than equations has a solution other than $\mathbf{0}$. A special solution records how a free column is built from the pivot columns.
9. Conservation laws give linear systems: Kirchhoff's laws for currents, flows at junctions, atoms in a reaction. The rank counts the equations that carry information, and the free variables count what the data cannot fix.
10. Elimination on $n$ equations costs about $\frac{2}{3}n^3$ operations. Exact fractions give exact answers; floating point rounds, partial pivoting keeps the rounding under control, and a nearly singular system is sensitive in any arithmetic.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A\mathbf{x}$ | the matrix-vector product, a combination of the columns of $A$ | @sec:two-pictures |
| $a_{ij}$ | the entry of $A$ in row $i$ and column $j$ | @sec:two-pictures |
| $[A \mid \mathbf{b}]$ | the augmented matrix | @sec:elimination |
| $R_i \leftrightarrow R_j$ | swap rows $i$ and $j$ | @sec:elimination |
| $R_i \to cR_i$ | multiply row $i$ by $c \ne 0$ | @sec:elimination |
| $R_i \to R_i + cR_j$ | add $c$ times row $j$ to row $i$ | @sec:elimination |
| $A \sim B$ | $A$ and $B$ are row-equivalent | @sec:elimination |
| $\operatorname{rref}(A)$ | the reduced echelon form of $A$ | @sec:row-reduction |
| $\operatorname{rank} A$ | the rank of $A$, the number of pivots | @sec:row-reduction |
| $\mathbf{s}_f$ | the special solution for the free variable $x_f$ | @sec:row-reduction |
| $\mathbf{x}_p$ | a particular solution | @sec:general-solution |
