---
title: Roots of equations
---

## A root near a known point

Where are the solutions of $x \tan x = 1$? We write the equation as $\tan x = \frac1x$. @fig:asxp-tangent shows the two graphs. For each integer $k \ge 0$ there is one solution $x_k$ in $(k\pi, k\pi + \frac\pi2)$, because $x \tan x$ increases there from 0 to infinity. For large $k$ the graph of $\frac1x$ is close to 0, so $x_k$ is close to $k\pi$. How close?

::: figure fig:asxp-tangent {fig=n23-asxp-tangent width=0.85}
The graphs of $\tan x$ and $\frac1x$ for $0 < x < 11$. The points are the solutions $x_0, x_1, x_2, x_3$ of $x \tan x = 1$. They come closer to the zeros $\pi, 2\pi, 3\pi$ of the tangent (small ticks).
:::

The method is iteration. We put the equation in the form $y = g(y)$ with a function $g$ that changes only a little when $y$ changes. Then we start with a rough value of $y$ and put it into $g$. Each step makes the error smaller by a factor of the size of $|g'|$. In an asymptotic problem this factor tends to 0, so each step also gives a new term of the expansion.

::: proposition prop:asxp-tangent-roots (The roots of x tan x = 1) {lean="none: Mathlib has no expansions of roots"}
For $k \ge 1$ let $x_k$ be the solution of $x \tan x = 1$ in $(k\pi, k\pi + \frac\pi2)$. Then
$$ x_k = k\pi + \frac{1}{k\pi} - \frac{4}{3 (k\pi)^3} + O(k^{-5}) \qquad (k \to \infty) . $$ {#eq:asxp-tangent-roots}
:::

::: proof
Let $p = k\pi$ and $x_k = p + y$ with $0 < y < \frac\pi2$. Since $\tan(p + y) = \tan y$, the equation says
$$ y = g(y) , \qquad g(y) = \arctan \frac{1}{p + y} . $$ {#eq:asxp-tangent-iteration}
All $O$ below are for $p \to \infty$. Since $\arctan u < u$ for $u > 0$, we have $0 < y < \frac1p$. So $u = \frac{1}{p + y}$ satisfies $u = \frac1p + O(p^{-3})$, and with $\arctan u = u + O(u^3)$ we get $y = \frac1p + O(p^{-3})$.

We put this into the right side again. Now
$$ u = \frac1p \cdot \frac{1}{1 + y/p} = \frac1p - \frac{y}{p^2} + O(p^{-5}) = \frac1p - \frac{1}{p^3} + O(p^{-5}) , $$
and $\arctan u = u - \frac{u^3}{3} + O(u^5)$ gives $y = \frac1p - \frac{1}{p^3} - \frac{1}{3p^3} + O(p^{-5})$.
:::

| $k$ | $k\pi + \frac{1}{k\pi}$ | With three terms | $x_k$ |
| --- | --- | --- | --- |
| $1$ | $3.4599025$ | $3.4169005$ | $3.4256185$ |
| $2$ | $6.4423403$ | $6.4369650$ | $6.4372982$ |
| $5$ | $15.7716252$ | $15.7712812$ | $15.7712849$ |

A further step gives the next term $\frac{53}{15 (k\pi)^5}$. For a number we do not need the expansion at all. We can iterate @eq:asxp-tangent-iteration itself. Here $|g'(y)| = \frac{1}{1 + (p + y)^2} < \frac{1}{10}$, so each step gives more than one new decimal, even for $k = 1$. The Go package `examples/N23/asymptotics` has this loop.

```go file=examples/N23/asymptotics/asymptotics.go region=fixed
func Fixed(g func(float64) float64, y, tol float64, max int) (float64, int) {
    for n := 1; n <= max; n++ {
        next := g(y)
        if math.Abs(next-y) <= tol {
            return next, n
        }
        y = next
    }
    return y, max
}

// TangentRoot returns the root of x tan x = 1 between kπ and kπ + π/2.
func TangentRoot(k int) (x float64, steps int) {
    p := float64(k) * math.Pi
    y, steps := Fixed(func(y float64) float64 { return math.Atan(1 / (p + y)) }, 0, 1e-14, 60)
    return p + y, steps
}

// Lambert returns the solution W of W e^W = y for y > e.
func Lambert(y float64) (w float64, steps int) {
    l := math.Log(y)
    return Fixed(func(w float64) float64 { return l - math.Log(w) }, l, 1e-14*l, 1000)
}
```

## Lambert's equation

For $y > 0$ let $W(y) > 0$ be the solution of $W e^W = y$. The left side increases from 0 to infinity, so there is exactly one. The function $W$ is called Lambert's $W$ function [@corless1996]. It appears whenever an unknown stands both in an exponent and outside of it. How large is $W(y)$ for large $y$? The logarithm of the equation is $W + \ln W = \ln y$. The number $\ln W$ is much smaller than $W$. So we iterate $W = \ln y - \ln W$.

::: proposition prop:asxp-lambert (Lambert's function for large arguments) {lean="none: Mathlib has no expansion of this function"}
Let $W(y)$ be the solution of $W e^W = y$ for $y > e$. As $y \to \infty$
$$ W(y) = \ln y - \ln \ln y + \frac{\ln \ln y}{\ln y} + O \Big( \Big( \frac{\ln \ln y}{\ln y} \Big)^2 \Big) . $$ {#eq:asxp-lambert}
:::

::: proof
Let $L = \ln y > 1$ and $\ell = \ln L$. Since $1 \cdot e^1 < y$, we have $W > 1$. So $\ln W > 0$ and $W = L - \ln W < L$. Hence $0 < \ln W < \ell$. This is the start of the iteration.

*First step.* We have $\ln W = \ln (L - \ln W) = \ell + \ln \big( 1 - \frac{\ln W}{L} \big)$. Here $0 < \frac{\ln W}{L} < \frac\ell L \to 0$, so $\ln W = \ell + O(\frac\ell L)$.

*Second step.* We put this into the right side:
$$ \ln W = \ell + \ln \Big( 1 - \frac{\ell}{L} + O \Big( \frac{\ell}{L^2} \Big) \Big) = \ell - \frac\ell L + O \Big( \frac{\ell}{L^2} \Big) + O \Big( \frac{\ell^2}{L^2} \Big) . $$
For $y \ge e^e$ we have $\ell \ge 1$, so both errors are $O(\ell^2 / L^2)$. Now $W = L - \ln W$ is @eq:asxp-lambert.
:::

::: example ex:asxp-lambert (Three values of W)
| $y$ | $\ln y - \ln \ln y$ | With three terms | $W(y)$ | $\frac{\ln \ln y}{\ln y}$ |
| --- | --- | --- | --- | --- |
| $10^3$ | $4.9751$ | $5.2549$ | $5.2496$ | $0.28$ |
| $10^6$ | $11.1897$ | $11.3798$ | $11.3834$ | $0.19$ |
| $10^{100}$ | $224.8194$ | $224.8430$ | $224.8431$ | $0.024$ |

Iteration of $W \mapsto \ln y - \ln W$ from $\ln y$ gives for $y = 1000$ the values $6.9078$, $4.9751$, $5.3033$, $5.2394$, $5.2515$, $5.2492$, and the limit $5.2496$. The values lie on the two sides of the limit in turn, because the derivative $-\frac1W$ is negative. The error decreases by the factor $\frac1W \approx 0.19$ in each step.
:::

The terms in @eq:asxp-lambert have the scale $L, \ell, \frac\ell L, \frac{\ell^2}{L^2}, \dots$ with $L = \ln y$ and $\ell = \ln \ln y$. This is not a scale of powers, and no rescaling can make it one. More steps give further terms, such as $\frac{\ell^2 - 2\ell}{2L^2}$.

::: pitfall pit:asxp-loglog (Iterated logarithms are slow)
The quotient $\frac{\ln \ln y}{\ln y}$ tends to 0, but do not wait for it. At $y = 10^6$ it is still $0.19$, and at $y = 10^{100}$ it is $0.024$. If an error term contains $\ln \ln y$, a test with a computer can support a false conjecture. For numbers use the iteration, and use the expansion only to see the shape.
:::

::: check chk:asxp-roots
1. Use @eq:asxp-tangent-roots with two terms to find $x_{10}$. How large is the third term?
2. The iteration $x \mapsto \frac{1}{\tan x}$ also has the solutions $x_k$ as fixed points. Why does it not work for large $k$?
3. Show that $W(y) = \ln \frac{y}{W(y)}$, and find $W(e)$ and $W(2 e^2)$.
:::
