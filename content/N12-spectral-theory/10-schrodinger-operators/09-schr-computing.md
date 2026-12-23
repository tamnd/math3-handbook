---
title: Computing eigenvalues of radial operators
---

By @thm:schr-hydrogen the eigenvalues of $\tau_\ell$ with $v(r) = -1/r$ are $-1/(4n^2)$ for $n \ge \ell + 1$. A computation checks this. Cut $(0, \infty)$ to $(0, R)$, put $u(0) = u(R) = 0$, and replace $-u''$ at $r_j = jh$ by the difference quotient $(2u_j - u_{j-1} - u_{j+1})/h^2$. This gives a symmetric tridiagonal matrix, whose eigenvalues the Sturm count of @sec:essp-computing finds.

::: algorithm alg:schr-radial-eigen (Radial eigenvalues of hydrogen)
1. input: $\ell \ge 0$, the step $h$, the length $R$ and the index $k \ge 0$
2. let $N = R/h - 1$, $r_j = jh$, $a_j = 2/h^2 + \ell(\ell + 1)/r_j^2 - 1/r_j$ for $j = 1, \ldots, N$, and $b = -1/h^2$
3. find the eigenvalue number $k$ of the tridiagonal matrix with the diagonal $a_j$ and the entries $b$ by @alg:essp-box-eigenvalues
4. return it as an approximation to $-1/(4(k + \ell + 1)^2)$
:::

```go file=examples/N12/schrodinger/schrodinger.go region=radial
for j := range d {
    r := float64(j+1) * h
    d[j] = 2/(h*h) + c/(r*r) - 1/r
}
```

With $h = 0.01$ and $R = 200$:

| $n$ | $-1/(4n^2)$ | $\ell = 0$ | $\ell = 1$ | $\ell = 2$ |
| --- | --- | --- | --- | --- |
| $1$ | $-0.2500000000$ | $-0.2499984375$ | | |
| $2$ | $-0.0625000000$ | $-0.0624999023$ | $-0.0625000326$ | |
| $3$ | $-0.0277777778$ | $-0.0277777585$ | $-0.0277777928$ | $-0.0277777791$ |
| $4$ | $-0.0156250000$ | $-0.0156249939$ | $-0.0156250077$ | $-0.0156250012$ |

The level $n$ appears in the column $\ell$ for every $\ell < n$, as the theorem says, and the values in one row agree with each other to $2 \cdot 10^{-7}$ and with $-1/(4n^2)$ to $2 \cdot 10^{-6}$. For $\ell = 0$ the error falls like $h^2$, and it fits $h^2/(64 n^4)$ to three digits (@fig:schr-computing). For larger $n$ the eigenfunction, of size $r^n e^{-r/(2n)}$, is not small at $r = 200$, and the wall at $R$ raises the eigenvalue (@exr:schr-compute-radial).

::: figure fig:schr-computing {fig=n12-schr-computing width=0.95}
The error of the finite difference eigenvalue against the step $h$, for $\ell = 0$, $R = 200$ and $n = 1, 2, 3$, on log scales, for $h = 0.2, 0.1, 0.05, 0.025, 0.0125$. The dotted lines are $h^2/(64 n^4)$.
:::

The Hermite functions of @eq:schr-hermite involve $2^n n!$ and polynomials with large coefficients. A recurrence avoids both. Since $x = (a + a^*)/\sqrt 2$ on $\mathcal{S}(\mathbb{R})$, @prop:schr-ladder gives $x \varphi_k = (\sqrt{k} \, \varphi_{k-1} + \sqrt{k + 1} \, \varphi_{k+1})/\sqrt 2$.

::: algorithm alg:schr-hermite (Hermite functions by recurrence)
1. input: $n \ge 0$ and a point $x$
2. let $\varphi_0 = \pi^{-1/4} e^{-x^2/2}$
3. for $k = 0, \ldots, n - 1$, let $\varphi_{k+1} = (\sqrt 2 \, x \varphi_k - \sqrt k \, \varphi_{k-1}) / \sqrt{k + 1}$, with $\varphi_{-1} = 0$
4. return $\varphi_0(x), \ldots, \varphi_n(x)$
:::

```go file=examples/N12/schrodinger/schrodinger.go region=hermite
for k := 0; k < n; k++ {
    next := math.Sqrt2 * x * p[k]
    if k > 0 {
        next -= math.Sqrt(float64(k)) * p[k-1]
    }
    p[k+1] = next / math.Sqrt(float64(k+1))
}
```

The test of the package sums $\varphi_m \varphi_n$ by a Riemann sum with step $0.01$ on $[-14, 14]$, and finds the identity matrix for $m, n \le 30$ to $10^{-12}$. The sum is this accurate because the integrands are smooth and tiny at the ends.

::: check chk:schr-computing
1. Why must $R$ grow like $n^2$ to compute the level $n$ with a fixed accuracy?
2. Compute $\varphi_1(1)$ and $\varphi_2(1)$ with @alg:schr-hermite, and compare with @ex:schr-first-hermite.
:::
