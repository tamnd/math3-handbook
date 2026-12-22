---
title: Computing the constants
---

## The quotient of a radial function

For a radial function the two norms in Sobolev's inequality are integrals over $r$. We want to compare many functions, also some that decay slowly. The substitution $r = e^s$ helps in two ways. The integrands decay exponentially on both sides of the line. And scaling, $u(r) \to u(tr)$, becomes a shift of $s$. So a rule with equal steps in $s$ treats all scales in the same way.

::: algorithm alg:esm-radial-quotient (Quotient of a radial function)
Input: a radial function $u(r)$ with its derivative $u'(r)$, the numbers $n$ and $p < n$, a step $\frac1m$ and a bound $s_0$. Output: $\lVert u \rVert_{L^{p^*}} / \lVert \nabla u \rVert_{L^p}$. Add $r^n |u(r)|^{p^*}$ and $r^n |u'(r)|^p$ over the points $r = e^{i/m}$ with $|i| \le m s_0$. Multiply both sums by $\frac1m$ and by the area $n \omega_n$ of the unit sphere, and take the roots.
:::

```go file=examples/N11/embeddings/embeddings.go region=quotient
// RadialQuotient returns the norm of u in L^{p*}(R^n) divided by the norm of
// its gradient in L^p(R^n), for 1 <= p < n. It uses r = e^s and the
// trapezoidal rule in s with the step 1/m on [-span, span].
func RadialQuotient(u Radial, n int, p float64, m int, span float64) float64 {
    d := float64(n)
    q := d * p / (d - p)
    steps := int(span) * m
    var top, bottom float64
    for i := -steps; i <= steps; i++ {
        r := math.Exp(float64(i) / float64(m))
        w := math.Pow(r, d) / float64(m) // r^{n-1} dr = r^n ds
        top += w * math.Pow(math.Abs(u.U(r)), q)
        bottom += w * math.Pow(math.Abs(u.DU(r)), p)
    }
    area := d * BallVolume(n) // the area of the unit sphere
    return math.Pow(area*top, 1/q) / math.Pow(area*bottom, 1/p)
}
```

With $m = 16$ and $s_0 = 40$ the program finds $0.42726$, $0.31219$ and $0.25983$ for the extremal functions with $n = 3, 4, 5$. This agrees with @eq:esm-best-constant to nine digits after the point. In $\mathbb{R}^3$ other functions give less:

| Function | Quotient | Function | Quotient |
| --- | --- | --- | --- |
| $(1 + r^2)^{-1/2}$ | $0.42726$ | $(1 + r^{3/2})^{-1}$ | $0.42103$ |
| $(1 + r^2)^{-0.45}$ | $0.42599$ | $(1 + r^3)^{-1}$ | $0.37361$ |
| $(1 + r^2)^{-1}$ | $0.40619$ | $e^{-r}$ | $0.39421$ |
| $(1 + r^2)^{-3}$ | $0.37242$ | $e^{-r^2}$ | $0.35003$ |

The quotient is not sensitive: four of the seven other functions come within $10$ percent of the maximum. The function and its scaled copies give the same number up to $10^{-9}$.

## The constant of a domain with a corridor

For $p = 2$ the best constant in @thm:esm-poincare-wirtinger is $\lambda^{-1/2}$, where $\lambda$ is the least value of $\int |\nabla u|^2 / \int u^2$ over functions with mean $0$. We replace $U$ by a set of square cells of side $h$, and $u$ by one value for each cell. The energy is the sum of the squares $(u_a - u_b)^2$ over all pairs of cells with a common side. No pair crosses the boundary, so no condition is imposed there.

::: algorithm alg:esm-dumbbell (The constant of a domain made of cells)
Input: the cells, with the list of the neighbors of each cell. Output: the least eigenvalue $\lambda > 0$ of $(Lv)_a = h^{-2} \sum_{b \sim a} (v_a - v_b)$, where $b$ runs through the neighbors of $a$, and an eigenvector. Start with the coordinate $x_1$ of the cells. Repeat: subtract the mean, divide by the norm, and solve $Lw = v$ with the mean of $w$ equal to $0$ by conjugate gradients.
:::

```go file=examples/N11/embeddings/embeddings.go region=neumann
// FirstNeumann returns the least eigenvalue > 0 of minus the discrete
// Laplacian on c, and its eigenvector v, by steps of inverse iteration on the
// vectors of mean 0. Then 1/sqrt(lambda) is the constant of
// Poincaré-Wirtinger for p = 2.
func (c Cells) FirstNeumann(steps int) (lambda float64, v []float64) {
    v = append([]float64(nil), c.X...)
    center(v) // subtract the mean, then divide by the norm
    w := make([]float64, len(v))
    for k := 0; k < steps; k++ {
        v = c.solve(v) // the Neumann problem, by conjugate gradients
        center(v)
        c.apply(v, w)
        lambda = dot(v, w)
    }
    return lambda, v
}
```

For a corridor of width $1$ the domain is a rectangle with the sides $3$ and $1$. The exact value is $\lambda = \frac{\pi^2}{9} = 1.0966$, and with $h = \frac{1}{32}$ the program is off by less than $10^{-3}$. For the width $w = \frac12$ it gives $\lambda = 0.6501$, $0.6515$ and $0.6521$ for $h = \frac{1}{32}$, $\frac{1}{64}$ and $\frac{1}{128}$. So the constant is about $1.24$. The simple function of @ex:esm-dumbbell gives only the bound $\lambda \le \frac{4w}{2 + w/3} = 0.923$. @exr:esm-compute-dumbbell goes on with thinner corridors.

::: check chk:esm-computing
Why does the quotient in @alg:esm-radial-quotient not change when $u(r)$ is replaced by $u(e^{1/m} r)$, up to the ends?
:::
