---
title: Numbers become vectors
---

## Tables of inner products

Three unit vectors have the inner products $v_1 \cdot v_2 = v_1 \cdot v_3 = v_2 \cdot v_3 = -\frac12$. Do such vectors exist? Yes, in the plane, with angles of 120 degrees. And with $-\frac35$ in the place of $-\frac12$? Suppose that they exist. The sum $s = v_1 + v_2 + v_3$ has the squared length $s \cdot s = 3 - 6 \cdot \frac35 < 0$, which is impossible. So a table of numbers must pass a test before it is a table of inner products. The test is that no such "squared length" is negative.

::: proposition prop:sdpr-gram (Tables of inner products) {lean="none: Mathlib has Matrix.posSemidef_gram for part 1 in one direction; @exr:sdpr-lean-gram states it"}
Let $X$ be a real symmetric $n \times n$ matrix.

1. $X$ is positive semidefinite if and only if there are a number $d$ and vectors $v_1, \dots, v_n \in \mathbb{R}^d$ with $x_{ij} = v_i \cdot v_j$ for all $i, j$.
2. If $X$ is positive semidefinite, the smallest possible $d$ is the rank of $X$.
:::

::: proof
Let $x_{ij} = v_i \cdot v_j$, and let $V$ be the $d \times n$ matrix with the columns $v_1, \dots, v_n$. Then $X = V^{\mathsf T} V$. For each $z \in \mathbb{R}^n$ we get $z^{\mathsf T} X z = \lVert V z \rVert^2 \ge 0$, so $X$ is positive semidefinite. Its rank is at most the rank of $V$, and this is at most $d$.

Conversely, let $X$ be positive semidefinite with the rank $r$. By the spectral theorem (@thm:spectral-real) there are orthonormal eigenvectors $q_1, \dots, q_n$ with $X = \sum_k \lambda_k q_k q_k^{\mathsf T}$. The eigenvalues are at least 0, and exactly $r$ of them are positive, say the first $r$. Let $v_i \in \mathbb{R}^r$ have the entries $\sqrt{\lambda_k} \, q_k(i)$ for $k = 1, \dots, r$. Then $v_i \cdot v_j = \sum_{k \le r} \lambda_k q_k(i) q_k(j) = x_{ij}$. So $r$ dimensions are enough, and by the first part fewer are not.
:::

For a positive definite matrix there is a faster way than eigenvectors: the columns of the factor $R$ in the [[cholesky-factorization]] $X = R^{\mathsf T} R$ are such vectors (@thm:cholesky). The vectors are not unique. If we turn all of them together, no inner product changes, so the picture has no direction of its own. Section 11.3 uses this.

::: definition def:sdpr-vector-program (Vector program) {lean="none: Mathlib has no optimization problems over tuples of vectors"}
A **vector program** asks for vectors $v_1, \dots, v_n \in \mathbb{R}^n$ that make a linear function of their inner products largest or smallest, subject to linear equations and inequalities between their inner products:
$$ \max \sum_{i,j} c_{ij} \, v_i \cdot v_j \quad \text{subject to} \quad \sum_{i,j} a^{(k)}_{ij} \, v_i \cdot v_j \le b_k \quad \text{for } k = 1, \dots, m , $$ {#eq:sdpr-vector-program}
where some of the signs $\le$ can be $=$.
:::

By @prop:sdpr-gram the inner products $x_{ij} = v_i \cdot v_j$ run through all positive semidefinite matrices. The dimension $n$ is enough, because the rank of $X$ is at most $n$. So a vector program is a semidefinite program for the matrix $X$. An inequality needs one more number $s_k \ge 0$ that fills the gap to $b_k$, and we put these numbers on the diagonal of a larger matrix. The vectors are the picture, and the matrix is what a solver computes. A program with products of three vectors, or with the length $\lVert v_i \rVert$ without the square, is not a vector program.

## The program for the largest cut

For a graph with the vertices $1, \dots, n$ and weights $w_{ij}$ on its edges, the program is
$$ \operatorname{sdp}(G, w) = \max \sum_{ij} w_{ij} \frac{1 - v_i \cdot v_j}{2} \quad \text{subject to} \quad v_i \cdot v_i = 1 \quad \text{for } i = 1, \dots, n . $$ {#eq:sdpr-cut-program}
The sum runs over the edges, once for each edge. The largest value is reached. In terms of $X$ the feasible set is a set of matrices with $x_{ii} = 1$ and all $\lvert x_{ij} \rvert \le 1$. It is bounded, and it is closed because the conditions $z^{\mathsf T} X z \ge 0$ are closed. So the continuous objective has a largest value (@thm:extreme-value-rn).

The weighted Laplacian $L$ makes the program shorter. It has the *weighted degree* $d_i = \sum_j w_{ij}$ on the diagonal and $-w_{ij}$ outside, where $w_{ij} = 0$ if $ij$ is no edge. If we expand the squares, we see
$$ \sum_{ij} w_{ij} \frac{1 - v_i \cdot v_j}{2} = \frac14 \sum_{ij} w_{ij} \lVert v_i - v_j \rVert^2 = \frac14 \sum_{i,j = 1}^{n} l_{ij} \, v_i \cdot v_j = \frac14 \langle L, X \rangle . $$ {#eq:sdpr-laplacian}
The first two sums run over the edges and the third one over all pairs of indices.

For $n = 3$ the matrix $X$ has only three free numbers, $x_{12}$, $x_{13}$ and $x_{23}$. So we can draw all feasible matrices as a body in space, see @fig:sdpr-elliptope.

::: figure fig:sdpr-elliptope {fig=c7-sdpr-elliptope width=0.72}
The body of the positive semidefinite $3 \times 3$ matrices with ones on the diagonal, in the coordinates $x_{12}$, $x_{13}$, $x_{23}$. The four marked points are the matrices of the splits of three vertices, for example $(1, 1, 1)$ if all three are together. They are corners of the body, and the six segments between them lie on its surface. The curved part of the surface has infinitely many further corners.
:::

A linear function on this body has its largest value on the surface. If we are lucky, a cut has the largest value. If not, it is only reached at a point on the curved part, and the bound is larger than each cut.

::: example ex:sdpr-triangle (The triangle)
Three vertices, all weights 1. For all unit vectors, $0 \le \lVert v_1 + v_2 + v_3 \rVert^2 = 3 + 2 (v_1 \cdot v_2 + v_1 \cdot v_3 + v_2 \cdot v_3)$. So the sum of the three inner products is at least $-\frac32$, and the value of the program is at most $\frac12 (3 + \frac32) = \frac94$. Vectors with angles of 120 degrees reach it. The largest cut has 2 edges, so the quotient is $\frac89$.
:::

## The dual program

The proof for the triangle was a sum of squares. The dual program looks for the best proof of this kind. For numbers $y_1, \dots, y_n$ let $\operatorname{Diag}(y)$ be the matrix with these numbers on the diagonal and zeros outside. The dual of @eq:sdpr-cut-program is
$$ \min \sum_{i=1}^{n} y_i \quad \text{subject to} \quad \operatorname{Diag}(y) - \tfrac14 L \succeq 0 . $$ {#eq:sdpr-cut-dual}

::: proposition prop:sdpr-cut-duality (The two programs for the largest cut) {lean="none: Mathlib has no duality for semidefinite programs"}
Let $w$ be real weights on the edges of a graph.

1. If $y$ is feasible for @eq:sdpr-cut-dual, then $\operatorname{opt} \le \operatorname{sdp}(G, w) \le \sum_i y_i$.
2. Both programs have strictly feasible points. Both have optimal solutions, and their values are equal.
3. If $v_1, \dots, v_n$ and $y$ are optimal, then $y_i = \frac14 \bigl( d_i + \lVert s_i \rVert \bigr)$, where $s_i = \sum_j w_{ij} v_j$ is the weighted sum of the vectors of the neighbors.
:::

::: proof
*Part 1.* The signs $x_i = \pm 1$ of a cut are unit vectors in one dimension, so $\operatorname{opt} \le \operatorname{sdp}(G, w)$. Let $M = \operatorname{Diag}(y) - \frac14 L$, and let $v_1, \dots, v_n$ be unit vectors with the entries $v_i(k)$. Then
$$ \sum_i y_i - \frac14 \sum_{i,j} l_{ij} \, v_i \cdot v_j = \sum_{i,j} m_{ij} \, v_i \cdot v_j = \sum_{k} \sum_{i,j} m_{ij} \, v_i(k) v_j(k) \ge 0 , $$ {#eq:sdpr-weak}
because each inner sum is the quadratic form of $M$ at one vector.

*Part 2.* The matrix $X = I$ is positive definite and has ones on the diagonal: all vectors are orthogonal. In the dual, let all $y_i$ be larger than $\frac14 \lambda_{\max}(L)$. Then the eigenvalues of $M$ are positive. The rest is @thm:ipm-sdp-duality, where our maximum is the minimum with the matrix $-\frac14 L$.

*Part 3.* The left side of @eq:sdpr-weak is 0 now. So for each $k$ the vector $(v_1(k), \dots, v_n(k))$ has the value 0 in the quadratic form of $M \succeq 0$, and hence $M$ sends it to 0. The row $i$ of these equations says $(y_i - \frac14 d_i) v_i + \frac14 s_i = 0$. The number $y_i - \frac14 d_i$ is a diagonal entry of $M$, so it is at least 0. Taking lengths gives $y_i - \frac14 d_i = \frac14 \lVert s_i \rVert$.
:::

Part 3 has a picture. In an optimal solution each vector points exactly against the sum of its neighbors, and $y_i$ measures how hard the neighbors push. Section 11.9 builds a solver and a certificate from this.

For the triangle, $d_i = 2$, and $s_i = v_j + v_k = -v_i$ has the length 1. So $y_i = \frac34$ for all three vertices, with the sum $\frac94$.

::: check chk:sdpr-vectors
1. Write the numbers 1, 1, 1 on the diagonal and $x_{12} = 1$, $x_{13} = 0$. Which numbers $x_{23}$ give a table of inner products?
2. A graph has a single edge with the weight 5. Give an optimal solution of the program and one of its dual.
3. Is "maximize the smallest of the numbers $\lVert v_i - v_j \rVert^2$ for $i \neq j$, for unit vectors" a vector program? If you need a new unknown number, say how you write it.
4. Add the condition $v_1 \cdot v_2 = 1$ to @eq:sdpr-cut-program. What does it mean for the cut?
:::
