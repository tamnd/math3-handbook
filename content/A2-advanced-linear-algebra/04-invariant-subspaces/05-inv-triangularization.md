---
title: Triangularization
---

Not every operator has a basis of eigenvectors. But over the complex numbers, every operator has an upper triangular matrix, and the eigenvalues appear on its diagonal. An upper triangular matrix comes from a chain of invariant subspaces, one of each dimension.

::: definition def:inv-flag (Flag) {lean="none: Mathlib has flags only as maximal chains of an order, without the condition that V_j has dimension j"}
Let $\dim V = n$. A **flag** in $V$ is a chain of subspaces $\{0\} = V_0 \subset V_1 \subset \dots \subset V_n = V$ with $\dim V_j = j$ for each $j$.
:::

A basis $v_1, \dots, v_n$ gives the flag $V_j = \operatorname{span}(v_1, \dots, v_j)$. Each flag comes from a basis in this way: take $v_j$ in $V_j$ but not in $V_{j-1}$. Then $v_1, \dots, v_j$ are independent by A1, @prop:add-vector, so they are a basis of $V_j$. @fig:inv-flag shows a flag in $\mathbb{R}^3$.

::: figure fig:inv-flag {fig=a2-inv-flag width=0.6}
A flag in $\mathbb{R}^3$: the point $0$, the line $V_1$ through $v_1$, the plane $V_2$ through $v_1$ and $v_2$, and the space $V_3 = \mathbb{R}^3$. When each $V_j$ is invariant under $T$, the matrix of $T$ in the basis $v_1, v_2, v_3$ is upper triangular.
:::

::: proposition prop:inv-triangular-flag (Triangular matrices and flags) {lean="none: the statement uses flags with the condition that V_j has dimension j, which Mathlib does not have"}
Let $\mathcal{B} = (v_1, \dots, v_n)$ be a basis of $V$. The matrix $[T]_{\mathcal{B}}$ is upper triangular exactly when each subspace $V_j = \operatorname{span}(v_1, \dots, v_j)$ is invariant under $T$.
:::

::: proof
Column $j$ of $[T]_{\mathcal{B}}$ has zeros below the diagonal exactly when $Tv_j$ is in $V_j$. If each $V_j$ is invariant, then $Tv_j$ is in $V_j$. If each $Tv_i$ is in $V_i$, then for $i \leq j$ it is in $V_i \subseteq V_j$, so $V_j$ is invariant.
:::

::: definition def:inv-triangularizable (Triangularizable) {lean="none: Mathlib has no triangularizable operators in the sense of a basis with an upper triangular matrix"}
An operator $T$ on a finite-dimensional space is **triangularizable** when some basis gives it an upper triangular matrix. A square matrix is triangularizable when it is similar to an upper triangular matrix.
:::

A polynomial splits over $F$ when it is a product of factors $x - \lambda$ with all $\lambda$ in $F$. A field is algebraically closed when each polynomial of degree at least $1$ over it has a root in it. Over such a field each polynomial splits: take off one factor $x - \lambda$ for a root $\lambda$, and repeat. The field $\mathbb{C}$ is algebraically closed by the fundamental theorem of algebra. The field $\mathbb{R}$ is not, because $x^2 + 1$ has no real root.

::: theorem thm:inv-triangularization (Triangularization) {lean="none: Mathlib has the generalized eigenspaces that span V when the characteristic polynomial splits, but not a basis with an upper triangular matrix"}
Let $T$ be an operator on a vector space $V$ over $F$ with $1 \leq \dim V < \infty$. Then $T$ is triangularizable exactly when its characteristic polynomial splits over $F$. The diagonal of a triangular matrix of $T$ holds the eigenvalues of $T$, each one as often as its algebraic multiplicity. Over $\mathbb{C}$, or any algebraically closed field, every operator is triangularizable.
:::

::: proof
Let $\chi_T$ be the characteristic polynomial. Suppose $[T]_{\mathcal{B}}$ is upper triangular with diagonal $t_{11}, \dots, t_{nn}$. Then $xI - [T]_{\mathcal{B}}$ is upper triangular, and its determinant is the product of its diagonal (A1, @prop:triangular-det). So $\chi_T = (x - t_{11}) \cdots (x - t_{nn})$, which splits, and the $t_{jj}$ are the roots of $\chi_T$ with their multiplicities.

For the converse we use induction on $n = \dim V$. For $n = 1$ each matrix is triangular. Let $n > 1$ and $\chi_T = (x - \lambda_1) \cdots (x - \lambda_n)$. The root $\lambda_1$ is an eigenvalue, so $T$ has an eigenvector $v_1$, and $U = \operatorname{span}(v_1)$ is invariant. By @cor:inv-charpoly-factors, $\chi_T = (x - \lambda_1) \chi_{T/U}$. We cancel the factor $x - \lambda_1$ on both sides, and get $\chi_{T/U} = (x - \lambda_2) \cdots (x - \lambda_n)$, which splits. The space $V/U$ has dimension $n - 1$. By induction it has a basis $c_2, \dots, c_n$ in which the matrix of $T/U$ is upper triangular. Choose $v_j$ in $V$ with $v_j + U = c_j$.

The vectors $v_1, \dots, v_n$ are a basis of $V$. If $a_1 v_1 + \dots + a_n v_n = 0$, then $a_2 c_2 + \dots + a_n c_n = 0 + U$, so $a_2 = \dots = a_n = 0$, and then $a_1 = 0$. They are $n$ independent vectors in a space of dimension $n$. For $j \geq 2$, $Tv_j + U = (T/U)(c_j)$ is a combination of $c_2, \dots, c_j$, so $Tv_j$ is a combination of $v_2, \dots, v_j$ plus a vector of $U$. So $Tv_j$ is in $\operatorname{span}(v_1, \dots, v_j)$, and the matrix is upper triangular.
:::

In matrix form: for each complex $n \times n$ matrix $A$ there is an invertible $Q$ with $A = QTQ^{-1}$ and $T$ upper triangular. Chapter 9 shows that $Q$ can be chosen unitary. That is Schur's form, the standard output of eigenvalue programs.

::: example ex:inv-triangularize-2 (A two by two matrix)
Let $A = \begin{bmatrix} 3 & 1 \\ -1 & 1 \end{bmatrix}$. Then $\chi_A = x^2 - 4x + 4 = (x - 2)^2$, and $A - 2I = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ has rank $1$. So the only eigenvectors are the multiples of $v_1 = (1, -1)$, and $A$ is not diagonalizable. Take $v_2 = (1, 0)$. Then $Av_2 = (3, -1) = v_1 + 2v_2$, and
$$ Q = \begin{bmatrix} 1 & 1 \\ -1 & 0 \end{bmatrix}, \qquad Q^{-1} A Q = \begin{bmatrix} 2 & 1 \\ 0 & 2 \end{bmatrix} . $$
:::

The proof is an algorithm, called deflation: find one eigenvector, put it first in the basis, and go on with the lower right block. In floating point, the eigenvector of each step comes from an iteration. Our code uses the Rayleigh quotient iteration from random starts, and Chapter 14 returns to such methods. The algorithm puts the eigenvector $v$ first, and fills the rest of the basis with the standard vectors $e_i$ for $i \neq j$, where $v_j$ is the largest entry of $v$. So the new basis matrix $P$ has determinant $\pm v_j \neq 0$.

::: algorithm alg:inv-triangularize (Triangularization by deflation)
1. set $T = A$ and $Q = I$
2. for $k = 1, \dots, n - 1$
3. | let $C$ be the lower right block of $T$, of size $n - k + 1$
4. | find an eigenvalue $\lambda$ and an eigenvector $v$ of $C$
5. | let $j$ be the index of the largest entry of $v$ in absolute value
6. | let $P$ have the columns $v$ and $e_i$ for $i \neq j$, and $\hat{P} = \operatorname{diag}(I_{k-1}, P)$
7. | replace $T$ by $\hat{P}^{-1} T \hat{P}$ and $Q$ by $Q\hat{P}$
8. | set the entries of column $k$ below the diagonal to $0$
9. return $T$ and $Q$, with $AQ = QT$
:::

The step of the listing changes the rows and the columns $k, \dots, n$ of $T$. The product $\hat{P}^{-1} T \hat{P}$ needs no inverse, because $P$ differs from $I$ in one column. Each step keeps $Q^{-1} A Q = T$, and the new column $k$ is $\lambda e_k$ up to round-off, because $P^{-1} C P e_1 = P^{-1} C v = \lambda e_1$.

```go file=examples/A2/proj/triangular.go region=deflate
// b is the lower right block of t, and b v = lambda v.
_, v, err := Eigenpair(block(t, k))
if err != nil {
    return nil, nil, err
}
j := largest(v) // v_j is not zero, so P is invertible
// left multiplication by P^-1 changes the rows k to n-1
for c := 0; c < n; c++ {
    col := make([]complex128, n-k)
    for i := range col {
        col[i] = t[k+i][c]
    }
    col = solveExchange(v, j, col)
    for i := range col {
        t[k+i][c] = col[i]
    }
}
for _, m := range []CMatrix{t, q} { // right multiplication by P
    for r := range m {
        m[r] = mulExchange(m[r], k, v, j)
    }
}
for i := k + 1; i < n; i++ { // P^-1 b P has the first column lambda e_1
    t[i][k] = 0
}
```

The tests run the algorithm on random real and complex matrices of sizes $2$ to $6$, on a rotation, and on a matrix with one eigenvalue and too few eigenvectors. They check that $T$ is upper triangular, that $AQ = QT$, and that the trace and the determinant of $A$ are the sum and the product of the diagonal of $T$ (A1, @thm:trace-det-eigenvalues).

Over $\mathbb{R}$, the theorem says that a real matrix is triangularizable over $\mathbb{R}$ exactly when all its eigenvalues are real. A rotation of the plane is not. But each real operator still has a small invariant subspace.

::: proposition prop:inv-real-invariant (Real operators) {lean="none: the proof needs a complex eigenvalue of the complexification of T and its real and imaginary parts, and it is long"}
Each operator $T$ on a real vector space $V$ with $1 \leq \dim V < \infty$ has an invariant subspace of dimension $1$ or $2$.
:::

::: proof
Let $A$ be the matrix of $T$ in a basis. Its characteristic polynomial has a complex root $\lambda = a + bi$, by the fundamental theorem of algebra. If $b = 0$, then $\lambda$ is a real eigenvalue, and an eigenvector spans an invariant line. If $b \neq 0$, take a complex eigenvector $z = x + iy$ with $x, y$ in $\mathbb{R}^n$. The real and imaginary parts of $Az = (a + bi)(x + iy)$ give
$$ Ax = ax - by, \qquad Ay = bx + ay . $$
So $\operatorname{span}(x, y)$ is invariant under $A$. It is not $\{0\}$, because $z \neq 0$, and it has dimension $1$ or $2$. The vectors of $V$ with coordinates in $\operatorname{span}(x, y)$ form the invariant subspace of $T$.
:::

For the opening matrix, $\lambda = 1 + i$ has the eigenvector $(1, -i, 0)$, so $x = (1, 0, 0)$ and $y = (0, -1, 0)$. They span the invariant plane $z = 0$. Repeat the proof of @thm:inv-triangularization with this proposition in place of an eigenvector. The result is a basis in which the matrix of $T$ is block upper triangular, with diagonal blocks of size $1$ or $2$.

::: check chk:inv-triangularization
Is the rotation matrix $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ triangularizable over $\mathbb{R}$? Over $\mathbb{C}$? If it is, which numbers are on the diagonal?
:::
