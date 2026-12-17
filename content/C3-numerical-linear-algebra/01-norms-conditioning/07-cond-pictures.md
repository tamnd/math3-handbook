---
title: Ill-conditioned matrices in pictures
---

Two families of matrices appear again and again as examples of bad conditioning: the Hilbert matrices and the Vandermonde matrices. Both come from the monomials $1, x, x^2, \dots$, which look more and more alike on an interval as the degree grows. This section computes their condition numbers and shows how fast they grow.

## The Hilbert matrix

The [[hilbert-matrix|Hilbert matrix]] $H_n$ has the entries $1/(i + j + 1)$ for $i, j = 0, \dots, n - 1$ (@def:bap-hilbert). It is the Gram matrix of the monomials on $[0, 1]$, and C1 met it in the normal equations of polynomial least squares. Its inverse has integer entries. For example
$$ H_2 = \begin{bmatrix} 1 & \frac12 \\ \frac12 & \frac13 \end{bmatrix} , \qquad H_2^{-1} = \begin{bmatrix} 4 & -6 \\ -6 & 12 \end{bmatrix} , $$ {#eq:cond-hilbert-two}
so $\lVert H_2 \rVert_\infty = \frac32$, $\lVert H_2^{-1} \rVert_\infty = 18$ and $\kappa_\infty(H_2) = 27$. @exr:cond-lean-hilbert checks these facts in Lean.

To see the growth for larger $n$ without rounding errors, we invert $H_n$ in rational arithmetic. Gauss-Jordan elimination on $[H_n \mid I]$ needs no pivoting for accuracy, since the arithmetic is exact, and any nonzero pivot will do.

::: algorithm alg:cond-hilbert-exact (The exact inverse by Gauss-Jordan elimination)
1. form the $n \times 2n$ matrix $[A \mid I]$ with rational entries
2. for $k = 1, \dots, n$
3. | find a row $p \ge k$ with a nonzero entry in column $k$, and exchange rows $p$ and $k$
4. | divide row $k$ by its entry in column $k$
5. | for each row $i \ne k$, subtract $a_{ik}$ times row $k$ from row $i$
6. return the right half, which is $A^{-1}$
:::

The function `InverseRat` of the package `norms` does this with the type `big.Rat` of the Go standard library, and `HilbertKappaInf` returns the exact $\kappa_\infty(H_n)$.

```go file=examples/C3/norms/norms.go region=hilbert-exact
n := len(A)
a := make([][]*big.Rat, n) // the rows of [A | I]
for i := range a {
    a[i] = make([]*big.Rat, 2*n)
    for j := 0; j < n; j++ {
        a[i][j] = new(big.Rat).Set(A[i][j])
        a[i][n+j] = new(big.Rat)
    }
    a[i][n+i].SetInt64(1)
}
t := new(big.Rat)
for k := 0; k < n; k++ {
    p := k
    for p < n && a[p][k].Sign() == 0 { // any nonzero pivot will do: the arithmetic is exact
        p++
    }
    if p == n {
        return nil
    }
    a[k], a[p] = a[p], a[k]
    inv := new(big.Rat).Inv(a[k][k])
    for j := k; j < 2*n; j++ {
        a[k][j].Mul(a[k][j], inv)
    }
    for i := 0; i < n; i++ {
        if i == k || a[i][k].Sign() == 0 {
            continue
        }
        f := new(big.Rat).Set(a[i][k])
        for j := k; j < 2*n; j++ {
            a[i][j].Sub(a[i][j], t.Mul(f, a[k][j]))
        }
    }
}
X := make([][]*big.Rat, n)
for i := range X {
    X[i] = a[i][n:]
}
```

The test `TestHilbertExact` checks that $H_n X = I$ exactly and that $X$ has integer entries for $n \le 12$. It also checks the exact values
$$ \kappa_\infty(H_n) = 27,\ 748,\ 28375,\ 943656,\ 29070279 \quad (n = 2, \dots, 6) , $$
and $\kappa_\infty(H_{12}) = 288081178160274733/7 \approx 4.12 \cdot 10^{16}$. @fig:cond-hilbert plots the exact values and the values computed in double precision from an inverse by LU with partial pivoting. The two agree to about $16 - \log_{10} \kappa$ digits, as the rule @eq:cond-rule-of-thumb predicts: the relative error of the computed value is $9.2 \cdot 10^{-14}$ for $n = 4$, $1.0 \cdot 10^{-4}$ for $n = 10$ and $6.9 \cdot 10^{-2}$ for $n = 12$.

::: figure fig:cond-hilbert {fig=c3-cond-hilbert width=0.8}
The condition number $\kappa_\infty(H_n)$ of the Hilbert matrix for $n = 1, \dots, 13$, on a scale of powers of ten. The exact values (dots) are computed in rational arithmetic by @alg:cond-hilbert-exact. The values computed in double precision (circles) agree with them while $\kappa_\infty(H_n) u$ is small, and fall below them from $n = 12$, where $\kappa_\infty(H_n)$ passes $1/u$ (dashed line).
:::

The points lie close to a straight line, so the growth is exponential. From $n = 6$ on, the ratio $\kappa_\infty(H_n) / \kappa_\infty(H_{n-1})$ stays between 30 and 35, close to $(1 + \sqrt2)^4 \approx 33.97$; for $n = 12$ it is $33.4$. The same rate holds for $\kappa_2$: the condition number $\kappa_2(H_n)$ grows like $(1 + \sqrt2)^{4n}$, up to a factor that changes slowly with $n$ [@higham2002, Section 28.1]. So each step in $n$ costs about one and a half decimal digits. At $n = 12$ the bound $\kappa_\infty(H_n) u$ is larger than 1, and a solution of $H_{12} x = b$ in double precision may have no correct digit.

## Vandermonde matrices

The [[vandermonde-matrix|Vandermonde matrix]] of the nodes $x_0, \dots, x_{n-1}$ has the entries $x_i^j$ (@def:itp-vandermonde). Solving a system with it gives the coefficients of the interpolating polynomial in the monomial basis. Its condition depends on the nodes. @fig:cond-vandermonde compares three choices of $n$ nodes: equally spaced points in $[0, 1]$, equally spaced points in $[-1, 1]$, and the zeros $\cos((2i + 1)\pi/(2n))$ of the Chebyshev polynomial $T_n$. These zeros are close relatives of the [[chebyshev-points|Chebyshev points]] of C1 (@def:itp-chebyshev-points).

::: figure fig:cond-vandermonde {fig=c3-cond-vandermonde width=0.8}
The condition number $\kappa_\infty(V)$ of the Vandermonde matrix of $n$ nodes for $n = 2, \dots, 20$, on a scale of powers of ten: nodes in $[0, 1]$ (top), nodes in $[-1, 1]$ (middle) and Chebyshev zeros (bottom). The equally spaced nodes are done in rational arithmetic. The values for $[0, 1]$ pass $1/u$ (dashed line) at $n = 20$.
:::

All three curves grow exponentially. Between $n = 10$ and $n = 20$ they grow by the factors $8.0$, $3.1$ and $2.5$ for each step on average. At $n = 10$ the values are $4.8 \cdot 10^7$, $2.1 \cdot 10^4$ and $6.7 \cdot 10^3$. Nodes in $[-1, 1]$ are better than nodes in $[0, 1]$, because the monomials are less alike on a symmetric interval. Chebyshev nodes are the best of the three, but even for them the growth is exponential. Gautschi bounded the norm of $V^{-1}$ in terms of the nodes [@gautschi1974], and Beckermann proved that the growth is at least exponential in $n$ for every choice of real nodes [@beckermann2000].

So the trouble is in the monomial basis, not in the nodes. The interpolating polynomial itself is well conditioned at Chebyshev points, as C1 showed with the Lebesgue constant. It is only its coefficients in the basis $1, x, x^2, \dots$ that are hard to compute. The remedy is a better basis: Lagrange's form with the barycentric formula, or the Chebyshev polynomials. In both, the matrix that one would have to invert is well conditioned or not needed at all.

## Hölder's inequality for integrals {#sec:cond-link-n6 link=N6}

This section links the chapter to the integrals of N6. The proof of @thm:cond-holder used only Young's inequality @eq:cond-young and a sum. Replace the sum by an integral and the same proof gives Hölder's inequality for functions: for measurable functions $f$ and $g$ on a measure space and conjugate exponents $1 < p, q < \infty$,
$$ \int |f g| \le \Big( \int |f|^p \Big)^{1/p} \Big( \int |g|^q \Big)^{1/q} . $$ {#eq:cond-holder-integral}
When the two integrals on the right are finite and positive, normalize $f$ and $g$ so that they are 1, apply @eq:cond-young at each point to $a = |f|$ and $b = |g|$, and integrate. As for vectors, the inequality gives Minkowski's inequality, and so the norms $\lVert f \rVert_p = (\int |f|^p)^{1/p}$ of the spaces $L^p$. The dual norm of @def:cond-dual-norm also carries over: for $1 < p < \infty$ every continuous linear functional on $L^p$ is $f \mapsto \int f g$ for a function $g$ in $L^q$, and its norm is $\lVert g \rVert_q$. Our vectors are the case of a measure space with $n$ points, each of mass 1. In this way the $p$-norms of this chapter are a finite model of the function spaces that N6 builds.

::: check chk:cond-pictures
1. Use @eq:cond-hilbert-two to solve $H_2 x = (1, 0)$ and $H_2 x = (1, 1)$.
2. About how many correct digits can one expect when solving $H_8 x = b$ in double precision, if $\kappa_\infty(H_8) \approx 3.4 \cdot 10^{10}$?
3. Find the Vandermonde matrix of the nodes $0$ and $1$, and its $\kappa_\infty$.
:::
