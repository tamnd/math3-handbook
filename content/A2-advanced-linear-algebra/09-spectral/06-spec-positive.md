---
title: Positive operators and square roots
---

A complex number $z$ is real and at least 0 exactly when $z = \overline{w}w$ for some $w$, and then it has exactly one square root that is at least 0. Operators of the form $R^*R$ play the part of these numbers. A1 met them as [[positive-semidefinite|positive semidefinite]] matrices.

## Positive operators

::: definition def:spec-positive-operator (Positive operator)
An operator $T$ on a finite-dimensional inner product space is **positive** when $T$ is self-adjoint and $\langle v, Tv \rangle \ge 0$ for every vector $v$. It is [positive definite]{.idx} when also $\langle v, Tv \rangle > 0$ for every $v \neq 0$.
:::

::: lean def:spec-positive-operator
:::

On a complex space the condition $T = T^*$ is automatic: if every $\langle v, Tv \rangle$ is real, then $T$ is self-adjoint by @thm:cip-self-adjoint-real. On a real space it is needed, since the quarter turn has $\langle v, Rv \rangle = 0$ for every $v$. A positive operator is what A1 calls positive semidefinite. Many books say "positive semidefinite" here too, and they keep "positive" for positive definite.

::: definition def:spec-square-root (Square root)
A **square root** of an operator $T$ is an operator $R$ with $R^2 = T$.
:::

::: lean def:spec-square-root
:::

::: theorem thm:spec-square-root (Positive operators and square roots) {lean="none: this library has only three of the steps, not the existence and uniqueness of the positive square root"}
Let $T$ be a self-adjoint operator on a finite-dimensional inner product space $V$. The following are equivalent:

1. $T$ is positive;
2. every eigenvalue of $T$ is at least 0;
3. $T$ has a positive square root;
4. $T = R^*R$ for some operator $R$ on $V$.

A positive operator has exactly one positive square root, written $\sqrt{T}$.
:::

::: proof
(1) gives (2): if $Tv = \lambda v$ with $v \neq 0$, then $\lambda\lVert v \rVert^2 = \langle v, Tv \rangle \ge 0$. (2) gives (3): write $T = \sum_k \lambda_kP_k$ as in @eq:spec-decomposition and put $R = \sum_k \sqrt{\lambda_k}\,P_k$. Then $R$ is self-adjoint, $R^2 = \sum_k \lambda_kP_k = T$, and $\langle v, Rv \rangle = \sum_k \sqrt{\lambda_k}\,\lVert P_kv \rVert^2 \ge 0$. (3) gives (4): a positive $R$ with $R^2 = T$ has $R^* = R$, so $T = R^*R$. (4) gives (1): $(R^*R)^* = R^*R$ and $\langle v, R^*Rv \rangle = \lVert Rv \rVert^2 \ge 0$.

For the uniqueness, let $R$ be any positive square root of $T$, with the spectral decomposition $R = \sum_j \mu_jQ_j$, where the $\mu_j \ge 0$ are distinct. Then $T = R^2 = \sum_j \mu_j^2Q_j$. The numbers $\mu_j^2$ are distinct too, so this is the spectral decomposition of $T$. Thus the $Q_j$ are the projections $P_k$ onto the eigenspaces of $T$, and $\mu_j$ is the square root of the matching eigenvalue. So $R = \sum_k \sqrt{\lambda_k}\,P_k$, the operator of the first part.
:::

The proof gives the method: find the spectral decomposition and take square roots of the eigenvalues. A positive operator $R^*R$ is positive definite exactly when $R$ is injective, because $\langle v, R^*Rv \rangle = \lVert Rv \rVert^2$.

::: example ex:spec-square-root (The square roots of a matrix of order 2)
Let $P = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$. Its eigenvalues are 9 on $(1, 1)$ and 1 on $(1, -1)$, so $P = 9P_1 + P_2$ with $P_1 = \frac12\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ and $P_2 = \frac12\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$. Thus
$$ \sqrt{P} = 3P_1 + P_2 = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} . $$
Other square roots exist. The choices $\pm3P_1 \pm P_2$ give four self-adjoint square roots, among them $3P_1 - P_2 = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$, with the eigenvalue $-1$. Only one of the four is positive.
:::

@fig:spec-square-root draws the action of $P$ and $\sqrt{P}$ on the unit circle.

::: figure fig:spec-square-root {fig=a2-spec-square-root width=0.6}
The unit circle (grey), its image under $R = \sqrt{P} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ (coloured) and its image under $P = R^2 = \begin{pmatrix} 5 & 4 \\ 4 & 5 \end{pmatrix}$ (black). Along the eigenline of $(1, 1)$ the three curves reach the distances 1, 3 and 9. Along the other eigenline all three reach 1.
:::

The matrix $I$ of order 2 shows that a square root that is not positive can be far from unique. Every reflection $R$ in a line through 0 has $R^2 = I$, so $I$ has infinitely many self-adjoint square roots. Its only positive one is $I$.

## Computing the square root

The Go function `Sqrt` of the package `normal` follows the proof. It finds the eigenvalues and an orthonormal basis of eigenvectors by the Jacobi method, and then adds the terms $\sqrt{\lambda_k}\,u_ku_k^*$.

```go file=examples/A2/normal/normal.go region=sqrt
r := cmat.Zero(n, n) // r = V diag(sqrt(lambda_k)) V^*
for k, x := range vals {
    if x < -tol*scale {
        return nil, ErrNotPositive
    }
    s := complex(math.Sqrt(math.Max(x, 0)), 0)
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            r[i][j] += s * v[i][k] * cmplx.Conj(v[j][k])
        }
    }
}
```

A Hermitian matrix with a negative eigenvalue gets an error. The tests check @ex:spec-square-root and a random positive matrix that is not invertible.

In probability, the covariance matrix $\Sigma$ of a random vector is positive (P1, Chapter 7). If $Z$ has independent standard normal entries, then $X = \sqrt{\Sigma}\,Z$ has the covariance matrix $\sqrt{\Sigma}\,I\,\sqrt{\Sigma} = \Sigma$. Each factor $\Sigma = LL^*$ works in the same way with $X = LZ$, and the Cholesky factor of A1 is the cheapest to compute.

::: check chk:spec-positive
Which of these matrices are positive? $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$, $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, $\begin{pmatrix} 1 & i \\ -i & 1 \end{pmatrix}$, $\begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$.
:::
