---
title: Computing
---

How large is the cap $\langle \xi, u \rangle \ge \frac3{10}$ of the sphere in $\mathbb{R}^{1000}$? One could compute the zone $\lvert \xi_1 \rvert \le \frac3{10}$ and take half of the rest. But the zone has the measure $1$ up to an error of $10^{-21}$, and a float has only $16$ digits. The difference gives $1.7 \cdot 10^{-16}$, a rounding error. The next method never subtracts.

::: algorithm alg:cms-cap (The measure of a zone and of a cap)
Input: a dimension $n \ge 2$ and a number $0 < \varepsilon \le 1$.

1. If $n$ is even, put $b = \frac2\pi \arcsin\varepsilon$, $d = \frac1\pi \varepsilon \sqrt{1 - \varepsilon^2}$ and $m = 4$. If $n$ is odd, put $b = \varepsilon$, $d = \frac14 \varepsilon (1 - \varepsilon^2)$ and $m = 5$.
2. While $m \le n$, add $2d$ to $b$, multiply $d$ by $(1 - \varepsilon^2) \frac{m-2}{m-1}$, and add $2$ to $m$.
3. For the zone, return $b$.
4. For the cap, put $s = 0$. While $d > 10^{-17} \varepsilon^2 s$, add $d$ to $s$, multiply $d$ by $(1 - \varepsilon^2) \frac{m-2}{m-1}$, and add $2$ to $m$. Return $s$.
:::

```go file=examples/P8/concentration/concentration.go region=cap
// Band returns the measure of the part |x_1| <= eps of the unit sphere of
// R^n, for n >= 2 and 0 <= eps <= 1.
func Band(n int, eps float64) float64 {
    b, d := start(n, eps)
    for m := n%2 + 4; m <= n; m += 2 {
        b += 2 * d
        d *= (1 - eps*eps) * float64(m-2) / float64(m-1)
    }
    return b
}

// Cap returns the measure of the cap x_1 >= eps of the unit sphere of R^n, for
// n >= 2 and 0 < eps <= 1. It returns 0 if the first term is below 1e-300.
func Cap(n int, eps float64) float64 {
    _, d := start(n, eps)
    m := n%2 + 4
    for ; m <= n; m += 2 {
        d *= (1 - eps*eps) * float64(m-2) / float64(m-1)
    }
    s := 0.0
    for d > 1e-300 && d > 1e-17*eps*eps*s { // the rest is at most d/eps^2
        s += d
        d *= (1 - eps*eps) * float64(m-2) / float64(m-1)
        m += 2
    }
    return s
}

// start returns the measure of the band in dimension 2 or 3, with the parity
// of n, and the difference d_4 or d_5.
func start(n int, eps float64) (band, d float64) {
    if n%2 == 0 {
        return 2 / math.Pi * math.Asin(eps), eps * math.Sqrt(1-eps*eps) / math.Pi
    }
    return eps, eps * (1 - eps*eps) / 4
}
```

*Why it works.* Let $s_n$ be the measure of the cap in $\mathbb{R}^n$, and let $J_k(\varphi) = \int_0^\varphi \sin^k t \, dt$. By @eq:rvd-one-coordinate the density of $\theta_1$ is a multiple of $(1 - x^2)^{(n-3)/2}$. The substitution $x = \cos t$ gives $s_n = J_{n-2}(\varphi)/J_{n-2}(\pi)$ with $\varphi = \arccos\varepsilon$. Integration by parts gives
$$ J_k(\varphi) = \frac{k-1}k J_{k-2}(\varphi) - \frac1k \cos\varphi \, \sin^{k-1}\varphi , \qquad J_k(\pi) = \frac{k-1}k J_{k-2}(\pi) \qquad (k \ge 2) . $$
Divide the first formula by the second one and put $k = m - 2$:
$$ s_{m-2} - s_m = d_m , \qquad d_m = \frac{\varepsilon (1 - \varepsilon^2)^{(m-3)/2}}{(m-2) \, J_{m-2}(\pi)} \qquad (m \ge 4) . $$ {#eq:cms-cap-step}
The quotient $d_{m+2}/d_m$ is $(1 - \varepsilon^2) \frac{m-2}{m-1}$, and $J_2(\pi) = \frac\pi2$ and $J_3(\pi) = \frac43$ give the first values $d_4$ and $d_5$. The zone has the measure $1 - 2s_n$, so it grows by $2d_m$ in each step. For the cap we use $s_m \to 0$ (@prop:cms-cap) and add up @eq:cms-cap-step:
$$ s_n = d_{n+2} + d_{n+4} + d_{n+6} + \cdots . $$ {#eq:cms-cap-series}
All terms are positive, so no digits are lost. The quotients are below $1 - \varepsilon^2$, so the terms from $d$ on have at most the sum $d/\varepsilon^2$. This explains the rule for the end of the loop.

For $n = 1{,}000$ and $\varepsilon = \frac3{10}$ the series needs $412$ terms and gives $1.45 \cdot 10^{-22}$. The bound $e^{-n\varepsilon^2/2}$ is $2.9 \cdot 10^{-20}$. It has the right order in the exponent and loses a factor of about $200$. The tests compare the results with a numerical integral for all $n \le 50$, and with the bound on a grid.

## Four functions of one random vector

No program can test all Lipschitz functions. But we can take functions with different formulas and compare their fluctuations. The function `Spread` draws standard Gaussian vectors in $\mathbb{R}^n$ and computes four functions of each: the length $\lvert x \rvert$, the largest coordinate, the scaled sum $\lVert x \rVert_1/\sqrt n$, and the distance to the cube $[-1, 1]^n$. All four are $1$-Lipschitz. The table has the mean and the standard deviation for $2{,}000$ vectors in each dimension. A sampling error of about $0.01$ in the standard deviations is normal.

| $n$ | $\lvert g \rvert$ | $\max_i g_i$ | $\lVert g \rVert_1/\sqrt n$ | distance to $[-1, 1]^n$ |
| --- | --- | --- | --- | --- |
| $10$ | $3.09$, $0.708$ | $1.54$, $0.599$ | $2.52$, $0.611$ | $1.07$, $0.618$ |
| $100$ | $9.97$, $0.713$ | $2.52$, $0.441$ | $7.97$, $0.612$ | $3.83$, $0.642$ |
| $1{,}000$ | $31.61$, $0.707$ | $3.23$, $0.353$ | $25.23$, $0.613$ | $12.26$, $0.632$ |
| $10{,}000$ | $100.01$, $0.717$ | $3.86$, $0.300$ | $79.80$, $0.605$ | $38.82$, $0.655$ |

Three of the means grow like $\sqrt n$, and no standard deviation grows. By @exr:cms-second-moment each $1$-Lipschitz function has the variance at most $\frac{\pi^2}8$, so the standard deviation is below $1.12$. @fig:cms-lipschitz shows the values for $n = 1{,}000$.

::: figure fig:cms-lipschitz {fig=p8-cms-lipschitz width=0.95}
The values of four $1$-Lipschitz functions of one sample of $20{,}000$ standard Gaussian vectors in $\mathbb{R}^{1000}$. From left to right: $\max_i x_i$, the distance to the cube $[-1, 1]^n$, $\lVert x \rVert_1/\sqrt n$ and $\lvert x \rvert$. The length of a typical vector is $31.6$, and each function stays in a short interval.
:::

::: check chk:cms-computing
1. Run @alg:cms-cap by hand for the zone with $n = 5$. Which polynomial in $\varepsilon$ do you get?
2. Why does the loop for the cap need many steps when $\varepsilon$ is small, and what would you do for $\varepsilon = 10^{-3}$ and $n = 10$?
3. Why is the distance to the cube $[-1, 1]^n$ a $1$-Lipschitz function?
:::
