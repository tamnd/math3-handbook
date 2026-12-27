---
title: Symmetric SOR and block methods
---

The SOR matrix $G_\omega$ is not symmetric, and for $\omega > \omega_{\mathrm{opt}}$ most of its eigenvalues are complex (@fig:cit-young-map). So Chebyshev acceleration does not apply to SOR. A forward sweep followed by a backward sweep gives a symmetric splitting.

## Symmetric SOR

::: definition def:cit-ssor (SSOR)
One step of **symmetric successive over-relaxation** (SSOR) is one SOR sweep in the order $1, \dots, n$ and then one SOR sweep in the order $n, \dots, 1$, with the same $\omega$.
:::

::: lean def:cit-ssor
:::

::: algorithm alg:cit-ssor (One SSOR step)
1. SOR sweep (@alg:cit-sor) with $\omega$ in the order $1, 2, \dots, n$
2. SOR sweep with $\omega$ in the order $n, n - 1, \dots, 1$
:::

```go file=examples/C3/classical/classical.go region=ssor
n := A.N
fwd, bwd := make([]int, n), make([]int, n)
for i := 0; i < n; i++ {
    fwd[i], bwd[i] = i, n-1-i
}
SOR(A, b, x, omega, fwd)
SOR(A, b, x, omega, bwd)
```

::: proposition prop:cit-ssor-split (The SSOR splitting)
Let $A = D - L - L^{\mathsf T}$ be symmetric positive definite and $0 < \omega < 2$. SSOR is the splitting $A = M - N$ with
$$ M = \frac{1}{\omega(2 - \omega)} (D - \omega L) D^{-1} (D - \omega L^{\mathsf T}) , \qquad N = \frac{1}{\omega(2 - \omega)} \bigl( (1 - \omega) D + \omega L \bigr) D^{-1} \bigl( (1 - \omega) D + \omega L^{\mathsf T} \bigr) . $$
The matrix $M$ is symmetric positive definite, $N$ is symmetric positive semidefinite, and the eigenvalues of $M^{-1} A$ lie in $(0, 1]$.
:::

::: proof
The forward sweep is the splitting $M_1 = \omega^{-1} (D - \omega L)$, and the backward sweep is $M_1^{\mathsf T}$. Two steps $x \mapsto x + M_1^{-1} r$ and then $x \mapsto x + M_1^{-\mathsf T} r$ give one step with $M^{-1} = M_1^{-1} + M_1^{-\mathsf T} - M_1^{-\mathsf T} A M_1^{-1}$, which is $M^{-1} = M_1^{-\mathsf T} (M_1 + M_1^{\mathsf T} - A) M_1^{-1}$. Here $M_1 + M_1^{\mathsf T} - A = \omega^{-1} (2 - \omega) D$, which gives $M$. Multiply out both products to find $\omega(2 - \omega)(M - N) = \omega(2 - \omega)(D - L - L^{\mathsf T})$. Both $M$ and $N$ have the form $X D^{-1} X^{\mathsf T}$ with $D > 0$, and $D - \omega L$ is invertible. Finally, $M^{-1} A$ is similar to $M^{-1/2} A M^{-1/2}$, whose eigenvalues are positive, and $x^{\mathsf T} A x \le x^{\mathsf T} M x$ gives that they are at most 1.
:::

::: lean prop:cit-ssor-split
:::

So the SSOR iteration matrix $I - M^{-1} A$ has its eigenvalues in $[0, 1)$, and Chebyshev acceleration (@alg:cit-chebyshev) applies with $\lambda_{\mathrm{hi}} = 1$ and $\lambda_{\mathrm{lo}} = 1 - \rho$. On the $31 \times 31$ grid with $\omega = 1.84$, SSOR without acceleration has $\rho = 0.878$ and needs 107 steps for six digits, slightly more than SOR. Chebyshev acceleration with the preconditioner $M$ and $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}] = [0.1223, 1]$ needs 21 steps. Each step costs about twice a SOR sweep. Chapter 13 uses the same $M$ as a preconditioner for conjugate gradients.

## Line Jacobi and line Gauss-Seidel

A block method solves for a group of unknowns at once. For the grid, take the groups to be the rows of the grid. Then $M$ is block diagonal with the tridiagonal blocks $T = \operatorname{tridiag}(-1, 4, -1)$, and $N$ holds the couplings between neighbouring rows.

::: algorithm alg:cit-line-jacobi (One step of line Jacobi)
1. for each row $i$ of the grid
2. | $d \leftarrow$ the values of $b$ on row $i$, plus the old values of $x$ on rows $i - 1$ and $i + 1$
3. | solve $T y = d$ by elimination for a tridiagonal matrix
4. | put $y$ on row $i$ of the new $x$
:::

```go file=examples/C3/classical/classical.go region=line-jacobi
for i := 0; i < m; i++ {
    for j := 0; j < m; j++ {
        v := i*m + j
        d[j] = b[v]
        if i > 0 {
            d[j] += old[v-m]
        }
        if i < m-1 {
            d[j] += old[v+m]
        }
    }
    // Thomas algorithm for tridiag(-1, 4, -1) y = d.
    c[0], d[0] = -0.25, d[0]/4
    for j := 1; j < m; j++ {
        p := 4 + c[j-1]
        c[j], d[j] = -1/p, (d[j]+d[j-1])/p
    }
    x[i*m+m-1] = d[m-1]
    for j := m - 2; j >= 0; j-- {
        x[i*m+j] = d[j] - c[j]*x[i*m+j+1]
    }
}
```

The blocks $T$ are M-matrices, so $M^{-1} \ge 0$, and the splitting is regular with $N \le N_J$. By @prop:cit-comparison, line Jacobi is at least as fast as point Jacobi. The eigenvectors $v_{kl}$ of the model problem (@prop:itm-laplacian-eigen) give the exact value. Along a grid row the frequency is $k$, so $T$ multiplies $v_{kl}$ on a row by $4 - 2\cos k\pi h$, and $N$ contributes $2\cos l\pi h$. So
$$ \rho(G_{\mathrm{line}}) = \frac{\cos \pi h}{2 - \cos \pi h} , \qquad 1 - \rho(G_{\mathrm{line}}) \approx \pi^{2} h^{2} . $$
The gap is twice the Jacobi gap $\frac{1}{2} \pi^{2} h^{2}$. For $h = 1/32$, line Jacobi has $\rho = 0.99042$ and point Gauss-Seidel has $0.99039$. The rows of the grid also have property A as blocks, so the block form of @thm:cit-young holds (@exr:cit-block-young). Line Gauss-Seidel has the square of the line Jacobi radius: for $m = 15$ these are 0.96230 and 0.92601. The order $h^{2}$ of the gap does not change.

## The smooth error

The classical methods do not reduce all parts of the error at the same speed. The eigenvalue $\mu_{kl}$ of @eq:cit-jacobi-eig is near 1 when $k$ and $l$ are small, so the smooth eigenvectors decay slowly. Gauss-Seidel damps the oscillating eigenvectors, with large $k$ or $l$, fast. @fig:cit-smoothing shows the effect.

::: figure fig:cit-smoothing {fig=c3-cit-smoothing width=0.85}
The error of Gauss-Seidel for the 5-point matrix of the $31 \times 31$ grid, each picture scaled by its largest value. (a) A rough start. (b) The error after 10 sweeps, a few smooth patches. The first 10 sweeps divide the norm of the error by 10.0, and the next 100 sweeps divide it only by 15.8.
:::

After a few sweeps the error is smooth, and a smooth error can be represented on a coarser grid, where it is less smooth and the sweeps work again. This is the idea of multigrid, which C10 Numerical PDE develops. There a few Gauss-Seidel sweeps are the smoother, and the number of steps does not grow with $1/h$.

::: check chk:cit-ssor
1. For which $\omega$ is SSOR the same as one Gauss-Seidel sweep forward and one backward?
2. Why does the SSOR splitting need $A$ symmetric for $M$ to be symmetric?
3. Which part of the error does Gauss-Seidel leave after many sweeps?
:::
