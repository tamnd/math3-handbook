---
title: Commuting families
---

Chapter 4 showed that two diagonalizable operators have a common basis of eigenvectors exactly when they commute (@thm:inv-simultaneous-diagonal). For normal operators the common basis can be orthonormal. This gives a way to diagonalize a normal matrix with tools for Hermitian matrices only.

## One orthonormal basis for a family

::: theorem thm:spec-commuting (Commuting normal operators) {lean="none: Mathlib has a common basis of eigenvectors for commuting symmetric operators, but not for commuting normal operators on a complex space"}
Let $\mathcal{F}$ be a set of normal operators on a finite-dimensional complex inner product space $V$, with $ST = TS$ for all $S$ and $T$ in $\mathcal{F}$. Then $V$ has an orthonormal basis of vectors that are eigenvectors of every operator in $\mathcal{F}$. Conversely, operators with a common orthonormal basis of eigenvectors are normal and commute.
:::

::: proof
The converse holds because diagonal matrices commute, and by @thm:spec-complex. For the main statement we use induction on $\dim V$. If each operator of $\mathcal{F}$ is a multiple of $I$, any orthonormal basis will do. Otherwise take $S$ in $\mathcal{F}$ that is not a multiple of $I$. Its eigenspaces $E_1, \dots, E_m$ are orthogonal, they add up to $V$, and each has dimension less than $\dim V$.

Let $T$ be in $\mathcal{F}$. Since $ST = TS$, each $E_k$ is invariant under $T$ (@prop:inv-commuting-eigenspaces). The adjoints satisfy $T^*S^* = S^*T^*$, and by @eq:spec-decomposition the eigenspaces of $S^*$ are the same $E_k$. So each $E_k$ is invariant under $T^*$ as well. Thus the restriction of $T$ to $E_k$ has the adjoint $T^*|_{E_k}$, and it is normal. The restrictions to $E_k$ of the operators of $\mathcal{F}$ commute. By the induction hypothesis, $E_k$ has an orthonormal basis of common eigenvectors. Join these bases for $k = 1, \dots, m$.
:::

@fig:spec-commuting shows the theorem for two symmetric matrices of order 2.

::: figure fig:spec-commuting {fig=a2-spec-commuting width=0.95}
The unit circle (grey) and its images under symmetric matrices. Left: $S = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ (coloured) and $T = \frac14\begin{pmatrix} 5 & -3 \\ -3 & 5 \end{pmatrix}$ commute, and both ellipses have their axes on the two diagonals. Right: $R = \operatorname{diag}(2.5, 0.8)$ does not commute with $S$, and its axes are the coordinate axes.
:::

A sum and a product of two commuting normal operators are normal: in the common basis both are diagonal. This repairs @pit:spec-normal-sum.

## Diagonalizing through the Hermitian parts

Let $T = A + iB$ be the Cartesian decomposition of a normal operator. By @sec:spec-normal, $A$ and $B$ commute. @thm:spec-commuting gives one orthonormal basis $u_1, \dots, u_n$ with $Au_k = a_ku_k$ and $Bu_k = b_ku_k$, and then $Tu_k = (a_k + ib_k)u_k$. So it is enough to diagonalize the two Hermitian matrices $A$ and $B$ together.

There is a short way to do this. Fix a real number $c$ and put $H = A + cB$, a Hermitian matrix. Each $u_k$ is an eigenvector of $H$ for the eigenvalue $a_k + cb_k$. Two different eigenvalues $a_k + ib_k \neq a_l + ib_l$ of $T$ give the same eigenvalue of $H$ only when $c = (a_k - a_l)/(b_l - b_k)$. Choose $c$ away from these values. Then each eigenspace of $H$ is an eigenspace of $T$, and any orthonormal basis of eigenvectors of $H$ diagonalizes $T$.

::: algorithm alg:spec-normal-diag (Unitary diagonalization of a normal matrix)
1. input: a normal $n \times n$ matrix $T$ and a real number $c$
2. $A \leftarrow (T + T^*)/2$ and $B \leftarrow (T - T^*)/(2i)$
3. $H \leftarrow A + cB$
4. find a unitary $U$ with $U^*HU$ diagonal, by the Jacobi method for Hermitian matrices
5. for $k = 1, \dots, n$:
6. | $\lambda_k \leftarrow \langle u_k, Tu_k \rangle$, where $u_k$ is column $k$ of $U$
7. return $U$ and $\lambda_1, \dots, \lambda_n$
:::

Step 4 uses the Jacobi method of A1 (@alg:jacobi-eigen), with one change for complex entries. Before each plane rotation, a factor $e^{-i\varphi}$ on one coordinate makes the entry $h_{pq} = re^{i\varphi}$ real. The Go package `normal` takes the irrational number $c = 0.618\dots$, which avoids the bad values for the matrices of its tests.

```go file=examples/A2/normal/normal.go region=diagonalize
ts := cmat.ConjTranspose(t)
h := cmat.Zero(n, n) // h = A + cB
for j := 0; j < n; j++ {
    for k := 0; k < n; k++ {
        a := (t[j][k] + ts[j][k]) / 2  // the entry of A
        b := (t[j][k] - ts[j][k]) / 2i // the entry of B
        h[j][k] = a + Mix*b
    }
}
_, u, err := EigHermitian(h, tol)
if err != nil {
    return nil, nil, err
}
tu, _ := cmat.Mul(t, u)
lambda := make([]complex128, n)
for k := range lambda {
    col := make([]complex128, n)
    for i := range col {
        col[i] = u[i][k]
    }
    tcol := make([]complex128, n)
    for i := range tcol {
        tcol[i] = tu[i][k]
    }
    lambda[k] = cmat.Inner(col, tcol) // <u_k, T u_k>
}
```

The tests diagonalize @ex:spec-complex-2, random normal matrices with repeated eigenvalues, and the Fourier matrix $U$ of order 8 from @sec:cip-fourier. The last has only the eigenvalues $1$, $-1$, $i$ and $-i$, with the multiplicities 3, 2, 2 and 1.

## Circulant matrices

A [circulant matrix]{.idx} has each row equal to the row above it shifted one place to the right, with wraparound:
$$ C = \begin{pmatrix} c_0 & c_1 & c_2 & c_3 \\ c_3 & c_0 & c_1 & c_2 \\ c_2 & c_3 & c_0 & c_1 \\ c_1 & c_2 & c_3 & c_0 \end{pmatrix} = c_0I + c_1S + c_2S^2 + c_3S^3 , $$
where $S$ is the circulant with $c_1 = 1$ and all other $c_j = 0$. The shift $S$ is unitary, so it is normal, and every circulant is a polynomial in $S$. So all circulants of order $N$ are normal and commute with each other. By @thm:spec-commuting they share one orthonormal basis of eigenvectors. This basis is the Fourier basis of @sec:cip-fourier, as @exr:spec-circulant shows. The discrete Fourier transform diagonalizes every circulant at once, and this is why the fast Fourier transform multiplies polynomials quickly.

::: check chk:spec-commuting
Do $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ and $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ commute? If so, find an orthonormal basis of common eigenvectors.
:::
