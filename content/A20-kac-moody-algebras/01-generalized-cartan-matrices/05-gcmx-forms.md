---
title: The form and the subdiagrams
---

Two tools make the type computable. The first compares a matrix with its submatrices and with matrices that have smaller entries. The second is the symmetric matrix $B$ of @sec:gcmx-symmetrizable, read as a [[quadratic-form|quadratic form]].

## Smaller entries, fewer vertices

::: lemma lem:gcmx-monotone (Monotone Perron root) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $M \ge 0$ be an irreducible matrix of size $n \ge 2$.

1. If $0 \le M' \le M$, then $\rho(M') \le \rho(M)$, with equality only if $M' = M$.
2. If $J$ is a nonempty proper subset of the indices, then $\rho(M_J) < \rho(M)$ for the principal submatrix $M_J$.
:::

::: proof
For part 1, let $\lambda$ be an eigenvalue of $M'$ with $|\lambda| = \rho(M')$ and let $M' w = \lambda w$ with $w \ne 0$. Write $|w|$ for the vector of the numbers $|w_i|$. The triangle inequality and $0 \le M' \le M$ give

$$ |\lambda| \, |w| = |M' w| \le M' |w| \le M |w| . $$ {#eq:gcmx-monotone}

Let $u > 0$ be a left Perron vector of $M$, so $u^T M = \rho(M) u^T$ (@thm:man-perron-frobenius for $M^T$). Multiply @eq:gcmx-monotone by $u^T$ from the left: $|\lambda| \, u^T |w| \le \rho(M) \, u^T |w|$. Since $u^T |w| > 0$, we get $\rho(M') \le \rho(M)$.

Suppose $\rho(M') = \rho(M)$. Then $u^T (M|w| - \rho(M)|w|) = 0$, and the vector in the brackets is $\ge 0$ by @eq:gcmx-monotone. So $M|w| = \rho(M)|w|$. By part 3 of @thm:man-perron-frobenius, $|w|$ is a multiple of the Perron vector, so $|w| > 0$. Now @eq:gcmx-monotone also gives $u^T (M - M')|w| = 0$, so $(M - M')|w| = 0$. With $|w| > 0$ and $M - M' \ge 0$ this forces $M' = M$.

For part 2, let $M'$ be $M$ with each entry $m_{ij}$ with $i \notin J$ or $j \notin J$ replaced by $0$. Its eigenvalues are those of $M_J$ and the number $0$, so $\rho(M') = \rho(M_J)$. Since $M$ is irreducible, some entry $m_{ij}$ with $i \notin J$ is positive, so $M' \ne M$. Part 1 gives $\rho(M_J) < \rho(M)$.
:::

The submatrix $M_J$ need not be irreducible, and part 2 does not need this. We apply the lemma to $N = 2I - A$. Smaller entries of $N$ are entries of $A$ nearer to $0$. So we say that an indecomposable matrix $A$ *contains* an indecomposable matrix $B'$ of size $m$ if some principal submatrix $A_J$ with $m$ indices, after a relabelling, has $|a_{ij}| \ge |b'_{ij}|$ for all $i \ne j$. In the diagram, $B'$ sits on some of the vertices of $A$, with the same or fewer lines.

::: corollary cor:gcmx-contains (Containing an affine matrix) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be indecomposable.

1. If $A$ contains a matrix of affine type, then $A$ is of affine or indefinite type. It is of affine type only when it equals the contained matrix after a relabelling.
2. If $A$ contains a matrix of indefinite type, then $A$ is of indefinite type.
3. If $A$ is of finite type, then each indecomposable principal submatrix of $A$ is of finite type.
:::

::: proof
Let $A$ contain $B'$ on the set $J$, with $m \ge 2$ indices. The diagram of $A_J$ contains the connected diagram of $B'$ on the same vertices, so $2I - A_J$ is irreducible. By part 1 of @lem:gcmx-monotone, $\rho(2I - B') \le \rho(2I - A_J)$, with equality only if $A_J$ equals $B'$ after the relabelling. By part 2, $\rho(2I - A_J) \le \rho(N)$, with equality only if $J$ has all $n$ indices. Now @thm:gcmx-trichotomy gives parts 1 and 2. For part 3, an indecomposable proper $A_J$ with at least two indices has $\rho(2I - A_J) < \rho(N) < 2$, and a matrix of size $1$ is of finite type.
:::

::: proposition prop:gcmx-affine-submatrix (Submatrices of an affine matrix) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be of affine type. Then each indecomposable proper principal submatrix of $A$ is of finite type.
:::

::: proof
Let $A_J$ be indecomposable with $J$ a proper subset. If $J$ has one index, $A_J = (2)$ is of finite type. Otherwise part 2 of @lem:gcmx-monotone gives $\rho(2I - A_J) < \rho(N) = 2$, and @thm:gcmx-trichotomy says that $A_J$ is of finite type.
:::

## The form

::: theorem thm:gcmx-form (Type and form) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Let $A$ be an indecomposable generalized Cartan matrix.

1. If $A$ is of finite or affine type, then $A$ is symmetrizable.
2. Let $A$ be symmetrizable, $A = DB$ with $D$ diagonal with positive entries and $B$ symmetric. Then $A$ is of finite type exactly when $B$ is positive definite. It is of affine type exactly when $B$ is [[positive-semidefinite|positive semidefinite]] and singular. It is of indefinite type exactly when $B$ is not positive semidefinite.
3. If $A$ is of affine type, then $B$ has rank $n - 1$, and its kernel is the line of $\delta$.
:::

::: proof
Plan: a cycle in the diagram contains an affine cycle, and a matrix without cycles is symmetrizable. Then $D^{-1/2} A D^{1/2}$ is symmetric, with the eigenvalues $2 - \lambda$ for the eigenvalues $\lambda$ of $N$.

For $n = 1$, $A = (2) = (d)(2/d)$ with $d > 0$, so $B = (2/d)$ is positive definite and $A$ is of finite type. Let $n \ge 2$.

*Step 1: cycles.* Let $C_k$ be the matrix of size $k \ge 3$ whose diagram is a cycle of $k$ vertices with single lines. Each row of $C_k$ has $2$ and two entries $-1$, so $C_k (1, \dots, 1) = 0$, and $C_k$ is of affine type by @cor:gcmx-vector-test. Suppose the diagram of $A$ has a cycle with $k$ vertices. On these vertices $A$ contains $C_k$. By @cor:gcmx-contains, $A$ is of indefinite type, or of affine type and equal to $C_k$ after a relabelling. The matrix $C_k$ is symmetric. So if $A$ is of finite or affine type, then $A$ is symmetric or its diagram has no cycle.

*Step 2.* A diagram without cycles passes the test of @prop:gcmx-cycles. With Step 1, this proves part 1.

*Step 3: a symmetric matrix with the spectrum of $A$.* Let $A = DB$ as in part 2. Put $S = D^{-1/2} A D^{1/2}$, where $D^{\pm 1/2}$ has the entries $d_i^{\pm 1/2}$. Then $S = D^{1/2} B D^{1/2}$ is symmetric. The matrix $2I - S = D^{-1/2} N D^{1/2}$ is similar to $N$, so it has the same eigenvalues with the same multiplicities. They are real by @thm:spectral-real. The Perron root $r$ is an eigenvalue, and each eigenvalue $\lambda$ has $\lambda \le |\lambda| \le r$, so $r$ is the largest one. So the eigenvalues of $S$ are the numbers $2 - \lambda$, and the smallest one is $2 - r$, with multiplicity $1$.

*Step 4: signs.* If $r < 2$, all eigenvalues of $S$ are positive, so $S$ is positive definite. If $r = 2$, they are $\ge 0$ and $0$ occurs once, so $S$ is positive semidefinite of rank $n - 1$. If $r > 2$, then $2 - r < 0$ is an eigenvalue, so $S$ is not positive semidefinite.

*Step 5: back to $B$.* We have $B = D^{-1/2} S D^{-1/2}$, and $D^{-1/2}$ is symmetric and invertible. So $B$ and $S$ have the same signature by @thm:form-sylvester. With Step 4 and @thm:gcmx-trichotomy this proves part 2. Finally $Bv = 0$ exactly when $Av = DBv = 0$, so the kernel of $B$ is the kernel of $A$, which is the line of $\delta$ in affine type.
:::

Part 2 needs the three hypotheses: $A$ symmetrizable, indecomposable, and $D$ positive. Without the sign condition it fails already for $A = (2) = (-1)(-2)$, where $B = (-2)$ is negative definite. For a decomposable matrix, apply part 2 to each block, with the matrix $D$ of that block.

For a root system, $B$ is the matrix of the inner products of the simple roots, so it is positive definite, and the matrix is of finite type. @thm:gcmx-form gives a converse: each matrix of finite type has a positive definite $B$, so the simple roots are a basis of a Euclidean space with $a_{ij} = 2(\alpha_i, \alpha_j)/(\alpha_i, \alpha_i)$. For $P_3$ of @eq:gcmx-four, @eq:gcmx-sym gives $d = (1, \frac{1}{4})$ and

$$ B = \begin{pmatrix} 2 & -4 \\ -4 & 8 \end{pmatrix} , $$

with determinant $0$, diagonal entries $2$ and $8$, and the kernel spanned by $\delta = (2, 1)$. So $B$ is positive semidefinite and singular, as part 2 predicts.

::: check chk:gcmx-forms

1. Find $D$ and $B$ for $P_4$ of @eq:gcmx-four, and a vector $v$ with $v^T B v < 0$.
2. Let $A$ be indecomposable, and replace an entry $a_{ij} \ne 0$ with $i \ne j$ by a negative integer of larger absolute value. Show that the Perron root of $N$ grows. Starting from $P_1$, give a change after which the type is still finite, and one after which it is affine.
3. Use @prop:gcmx-affine-submatrix to show that the triangle with single lines contains no matrix of affine type on two of its vertices.
:::
