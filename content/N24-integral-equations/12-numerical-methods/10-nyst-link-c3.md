---
title: "Link: linear algebra and floating point"
---

This section connects the chapter with numerical linear algebra, in the volumes C1 and C3. Nothing later depends on it.

An integral equation ends in a linear system. C1 and C3 treat such systems without a question about their origin. Here we know the origin, and it answers three questions that are hard for a general matrix. How many digits does the rounding destroy? How many steps does an iteration need? What does a dense matrix cost?

## The condition number is a property of the equation {#sec:nyst-link-condition link=C3}

The computer stores each number with a relative error of at most $1.1 \cdot 10^{-16}$. If the entries of a system have relative errors $\varepsilon$, then the solution has a relative error of at most $\frac{2 \varepsilon \kappa}{1 - \varepsilon \kappa}$ with the [[condition-number|condition number]] $\kappa$ of the matrix (@thm:cond-perturbation). So a system with $\kappa = 10^k$ can lose about $k$ digits of sixteen.

For a matrix from an integral equation the size of $\kappa$ depends on the kind of the equation, and we have seen three cases. The table has the condition numbers in the maximum norm.

| equation | matrix | $\kappa$ | for |
| --- | --- | --- | --- |
| second kind | $I - A$ of @sec:nyst-opening, rules of Gauss | 5.05, 6.28, 6.47 | $n = 4$, 8, 10 |
| first kind, logarithm | @alg:nyst-symm on the ellipse | 18.2, 50.4, 1001 | $N = 16$, 48, 1000 |
| first kind, smooth kernel | $A$ of @sec:nyst-opening without $I$ | $2.6 \cdot 10^4$, $1.4 \cdot 10^{12}$, $2.7 \cdot 10^{16}$ | $n = 4$, 8, 10 |

In the first row the numbers are bounded for all $n$, by @prop:nyst-system and @thm:nyst-anselone. In the second row they grow like $N$, because the inverse of the operator takes one derivative. In the third row ten nodes are enough to lose all digits. The kernel is analytic there, so its singular values fall faster than each geometric sequence (@sec:hske-analytic), and the inverse has to divide by them. More nodes do not help. The equation needs a regularization (@sec:hske-tikhonov).

## Which matrices are good for GMRES {#sec:nyst-link-gmres link=C3}

The method [[gmres-method|GMRES]] (@alg:gmr-gmres) finds a polynomial that is small at the matrix. For a matrix with a well-conditioned basis of eigenvectors it is enough that the polynomial is small at all eigenvalues (@thm:gmr-diagonalizable). But the eigenvalues do not say everything. By a theorem of Greenbaum, Pták and Strakoš each decreasing sequence of residuals occurs for each choice of nonzero eigenvalues (@thm:gmr-any-curve). For the cyclic shift nothing happens until the last step (@prop:gmr-stagnation).

The matrices $I - A$ of Nyström's method are not of this bad kind. By @thm:nyst-krylov one polynomial is small at all of them, and no eigenvectors are necessary for the proof. In the language of C3, such a matrix is close to $I$ plus a matrix of low rank. The aim of a [[preconditioner|preconditioner]] in C3 is to bring a system into this form. For partial differential equations this is work. An integral equation of the second kind has the form from the beginning, and this is a reason for the reduction of a differential equation to its boundary.

## The price of a dense matrix {#sec:nyst-link-dense link=C1}

Elimination takes $\frac23 N^3$ operations up to smaller terms (@prop:dls-flops). For $N = 10^5$ this is $6.7 \cdot 10^{14}$. A processor with $10^{10}$ operations per second needs 18 hours, and the matrix fills 80 gigabytes. A differential equation in the same region has many more unknowns, but its matrix has only a few entries in each row.

The matrix of an integral equation has another kind of simplicity: its blocks for far places have a low [[numerical-rank|numerical rank]]. Take 1000 random points $z_i$ in the unit square and 1000 random points $\zeta_j$ in a unit square whose center has the distance 2 from the first center. The matrix with the entries $\log |z_i - \zeta_j|$ has a million entries. But only 4 of its singular values are larger than $10^{-3}$ times the largest one. For $10^{-6}$ the number is 9, and for $10^{-10}$ it is 16. With 250 points in each square the numbers are almost the same. By @thm:eckart-young these numbers are the ranks that the best approximations need. The expansions of @sec:nyst-multipole give matrices of rank $p + 1$ in complex numbers, with explicit formulas.

There are methods that use the low rank without any formula for the kernel. They find a [[low-rank-approximation|low-rank approximation]] of each far block from some of its rows and columns, and they can compute an approximate inverse too. The planned volume *Randomized Numerical Linear Algebra* (C26) treats them.
