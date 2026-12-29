---
title: Four matrices of size two
---

Here are four matrices of size two. Each has $2$ on the diagonal and negative integers off it.

$$ P_1 = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}, \quad P_2 = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}, \quad P_3 = \begin{pmatrix} 2 & -4 \\ -1 & 2 \end{pmatrix}, \quad P_4 = \begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix} . $$ {#eq:gcmx-four}

The first one is the Cartan matrix of type $A_2$ from A9, the matrix of the Lie algebra $\mathfrak{sl}_3$. The determinants are $3$, $0$, $0$ and $-5$. So the matrices look alike, but they are not alike.

To see the difference, look at the vectors $v = (x, y)$ with $Pv \ge 0$, that is, with both entries of $Pv$ at least $0$. Each inequality gives a half-plane through the origin, so these vectors form a cone. @fig:gcmx-opening draws the four cones.

For $P_1$, the conditions are $2x - y \ge 0$ and $-x + 2y \ge 0$, that is $x/2 \le y \le 2x$. So the cone is a wedge in the positive quadrant, and each vector $v \ne 0$ in it has $x > 0$ and $y > 0$. The vector $v = (1, 1)$ gives $P_1 v = (1, 1)$, with both entries positive.

For $P_2$, the conditions $2x - 2y \ge 0$ and $-2x + 2y \ge 0$ force $y = x$, and then $P_2 v = 0$. The cone is the line of the vector $\delta = (1, 1)$. So each $v$ with $P_2 v \ge 0$ has $P_2 v = 0$.

For $P_3$, the conditions $2x - 4y \ge 0$ and $-x + 2y \ge 0$ force $x = 2y$. The cone is the line of $\delta = (2, 1)$, and again $P_3 v \ge 0$ forces $P_3 v = 0$. Note that $\delta$ is not $(1, 1)$, although the determinant is $0$ again.

For $P_4$, the conditions are $2x \ge 3y$ and $2y \ge 3x$. Suppose that $x \ge 0$. Then $2y \ge 3x \ge 0$, so $y \ge 0$, and $2x \ge 3y \ge \frac{9}{2} x$ gives $x \le 0$. So $x = 0$, and then $y = 0$. In the same way $y \ge 0$ forces $v = 0$. So each vector $v \ne 0$ of the cone has $x < 0$ and $y < 0$. The vector $v = (1, 1)$ gives $P_4 v = (-1, -1)$, with both entries negative.

So we have three different pictures. In the first, the cone lies in the positive quadrant. In the second and third, the cone is the line of a positive vector in the kernel. In the fourth, the cone misses the positive quadrant. @thm:gcmx-trichotomy proves that every matrix of this kind gives exactly one of these three pictures, in any size. We call them the *finite*, the *affine* and the *indefinite* type.

Why do we care? Chapter 2 builds a Lie algebra $\mathfrak{g}(P)$ from each such matrix, with generators $e_i$, $f_i$ and a space $\mathfrak{h}$, and with relations that only use the entries of the matrix. For $P_1$ it gives $\mathfrak{sl}_3$, of dimension $8$. For $P_2$ and $P_3$ the algebra has infinite dimension. The later chapter on loop algebras realizes it with loops in $\mathfrak{sl}_2$ for $P_2$, and with twisted loops in $\mathfrak{sl}_3$ for $P_3$. For $P_4$ the algebra also has infinite dimension, and it is of a new kind. This is the question of the volume: what Lie algebra belongs to each matrix, and what are its representations?

This chapter treats the matrices themselves. @sec:gcmx-matrices gives the definition and the diagrams. @sec:gcmx-symmetrizable asks when the matrix comes from a symmetric matrix. @sec:gcmx-trichotomy proves the three types, and @sec:gcmx-forms connects them with a quadratic form. @sec:gcmx-classification lists all matrices of finite and affine type, and @sec:gcmx-marks computes their marks. @sec:gcmx-hyperbolic studies the indefinite matrices that are nearest to affine ones.

::: check chk:gcmx-opening

1. Compute $P_3 v$ for $v = (2, 1)$ and for $v = (1, 1)$.
2. Compute $P_4 v$ for $v = (-1, -1)$. Is $v$ in the cone of $P_4$?
3. Find the cone of the matrix $\begin{pmatrix} 2 & -1 \\ -2 & 2 \end{pmatrix}$. Does it lie in the positive quadrant?
:::
