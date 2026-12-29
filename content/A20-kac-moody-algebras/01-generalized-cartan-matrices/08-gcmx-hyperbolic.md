---
title: Hyperbolic matrices
---

Most matrices are of indefinite type, and no list holds them all. The first class beyond the affine one is the class of matrices that are indefinite, while all their proper parts are finite or affine.

::: definition def:gcmx-hyperbolic (Hyperbolic matrix) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
An indecomposable generalized Cartan matrix $A$ is a **hyperbolic matrix** if it is of indefinite type and each indecomposable proper principal submatrix of $A$ is of finite or affine type. It is *compact hyperbolic* if each of these submatrices is of finite type.
:::

In the diagram: the diagram is connected and indefinite, and each connected proper subdiagram is finite or affine. Each connected proper subdiagram lies in one component of the diagram with one vertex removed. By part 3 of @cor:gcmx-contains and @prop:gcmx-affine-submatrix, it is enough to look at these components, one vertex at a time. The function `Hyperbolic` of our programs does exactly this.

## Size two

A matrix $\begin{pmatrix} 2 & -a \\ -b & 2 \end{pmatrix}$ with $a, b \ge 1$ is indefinite exactly when $ab \ge 5$ (@sec:gcmx-trichotomy). Its proper submatrices are $(2)$, of finite type. So every such matrix is compact hyperbolic, and there are infinitely many of them. For example, $P_4$ of @eq:gcmx-four is hyperbolic.

## The diagram $E_{10}$

For $n \ge 4$, let $E_n$ be the tree with the path $1, 3, 4, \dots, n$ and the vertex $2$ joined to $4$, all edges single, as in @fig:gcmx-e10. For $n = 6, 7, 8$ this is the diagram of the finite list, and $E_9 = T_{2,3,6}$ is $E_8^{(1)}$.

::: figure fig:gcmx-e10 {fig=a20-gcmx-e10 width=0.9}
The diagrams $E_8$, $E_9$ and $E_{10}$ with their determinants. Each step adds one vertex at the end of the long arm.
:::

::: proposition prop:gcmx-e10 ($E_{10}$ is hyperbolic) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
1. For $n \ge 6$, $\det E_n = 9 - n$.
2. $E_{10}$ is hyperbolic, and it is not compact hyperbolic.
3. For $n \ge 11$, $E_n$ is of indefinite type and not hyperbolic.
:::

::: proof
For part 1, expand $\det E_n$ along the row of the end vertex $n$, for $n \ge 6$. This row has $2$ at $n$ and $-1$ at $n - 1$. The first term is $2 \det E_{n-1}$. In the second term, the column of $n$ in the minor has only one entry $\ne 0$, the entry $-1$ in row $n - 1$, so the term is $-\det E_{n-2}$. So

$$ \det E_n = 2 \det E_{n-1} - \det E_{n-2} , \qquad \text{that is,} \qquad \det E_n - \det E_{n-1} = \det E_{n-1} - \det E_{n-2} . $$

The differences are constant. By @prop:dynk-det, $\det E_7 = 2$ and $\det E_8 = 1$, so the difference is $-1$, and $\det E_n = 9 - n$ for all $n \ge 6$.

For part 2, $\det E_{10} = -1$. A matrix of finite type has $\det > 0$ (@thm:gcmx-trichotomy), and a matrix of affine type has $\det = 0$. So $E_{10}$ is of indefinite type. Remove one vertex $i$. The components that are left are:

| $i$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| left | $D_9$ | $A_9$ | $A_1, A_8$ | $A_2, A_1, A_6$ | $A_4, A_5$ | $D_5, A_4$ | $E_6, A_3$ | $E_7, A_2$ | $E_8, A_1$ | $E_8^{(1)}$ |

For example, without vertex $1$ the vertex $4$ has the arms $4, 3$ and $4, 2$ of two vertices and the arm $4, 5, \dots, 10$; this is $T_{2,2,7} = D_9$. Each component is of finite or affine type, so $E_{10}$ is hyperbolic. It is not compact, since $E_8^{(1)}$ is left when vertex $10$ goes.

For part 3, $E_n$ with $n \ge 11$ contains $E_{10}$ on the vertices $1, \dots, 10$. So $E_n$ is of indefinite type by part 2 of @cor:gcmx-contains, and its proper submatrix $E_{10}$ is not of finite or affine type.
:::

The matrix $E_{10}$ is symmetric, so $B = E_{10}$ in @thm:gcmx-form. It has one negative eigenvalue and nine positive ones, and @exr:gcmx-signature proves this pattern for every symmetrizable hyperbolic matrix. In @exr:gcmx-e10-lattice you show that the integer vectors with the form $v^T E_{10} v$ make an even lattice of determinant $-1$.

## How many there are

Above size $2$, the hyperbolic diagrams are few. Carbone and her coauthors list all of them [@carbone2010]. There are $238$ hyperbolic diagrams of ranks $3$ to $10$, up to a renumbering of the vertices, and $142$ of them are symmetrizable. No hyperbolic diagram has a rank greater than $10$, and the compact ones have rank at most $5$. In rank $3$ their list has $123$ diagrams, and $31$ of them are compact. Our test `TestHyperbolicThree` finds the same two numbers, and @exr:gcmx-count-three asks you to repeat the count.

::: check chk:gcmx-hyperbolic

1. Is $\begin{pmatrix} 2 & -1 \\ -6 & 2 \end{pmatrix}$ hyperbolic? Is it compact hyperbolic?
2. Compute $\det E_4$ and $\det E_5$ by an expansion along the row of the vertex $5$ or by the diagrams, and compare with $9 - n$, with $A_4$ and with $D_5$.
3. The triangle with single edges and one double edge has the proper connected subdiagrams $A_2$ and $B_2$. Find its type with $v = (1, 1, 1)$ or another positive vector, and decide whether it is hyperbolic.
:::
