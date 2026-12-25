---
title: Computing transport
---

A program for transport needs two parts: the Christoffel symbols of a metric that is given by a formula, and a method for the linear equation @eq:lcc-parallel-equation. The package is `examples/G8/connection`.

## Christoffel symbols

The symbols need the first derivatives of $g_{ij}$. A dual number $a + \sum_i a_i \varepsilon_i$ with $\varepsilon_i \varepsilon_j = 0$ carries a value and all its partial derivatives. Multiplication of dual numbers is the product rule, and a function $h$ acts by $h(a) + h'(a) \sum_i a_i \varepsilon_i$. If you evaluate the formula of $g_{ij}$ at $x^i + \varepsilon_i$, the result holds $g_{ij}(x)$ and all $\partial_l g_{ij}(x)$, with no error except rounding.

::: algorithm alg:lcc-christoffel (Christoffel symbols of a metric)
Input: a metric $g$ on dual numbers and a point $x$.

1. Evaluate $h = g(x^1 + \varepsilon_1, \dots, x^n + \varepsilon_n)$.
2. Compute the inverse $(g^{kl})$ of the matrix of values of $h$.
3. Return the sums in @eq:lcc-christoffel, with $\partial_l g_{ij}$ read from $h$.
:::

```go file=examples/G8/connection/connection.go region=christoffel
// Christoffel returns the symbols G[k][i][j] of the Levi-Civita connection of the metric g at the point x.
func Christoffel(g Metric, x []float64) [][][]float64 {
    n := len(x)
    at := make([]Dual, n)
    for i, v := range x {
        at[i] = Var(v, i)
    }
    h := g(at) // h[i][j].D[l] is the derivative of g_ij in the direction l
    inv := inverse(h)
    G := make([][][]float64, n)
    for k := range G {
        G[k] = make([][]float64, n)
        for i := range G[k] {
            G[k][i] = make([]float64, n)
            for j := range G[k][i] {
                for l := range n {
                    G[k][i][j] += inv[k][l] * (h[j][l].D[i] + h[i][l].D[j] - h[i][j].D[l]) / 2
                }
            }
        }
    }
    return G
}
```

## Runge-Kutta steps

::: algorithm alg:lcc-transport (Transport along a curve)
Input: a metric $g$, a curve $c$, a vector $v$ at $c(a)$, and a number $n$ of steps.

1. Let $F(t, v)^k = -\Gamma^k_{ij}(c(t)) \, \dot{c}^i(t) \, v^j$, as in @eq:lcc-along-chart.
2. In each step of length $h = (b - a)/n$, evaluate $F$ four times by the rule of Runge and Kutta, and add the weighted mean times $h$ to $v$.
3. Return $v$ after $n$ steps.
:::

The function `Transport` of the package does this. The error after the whole curve is about a constant times $h^4$. The circle at $60^\circ$ is a test, because the exact result is $-v$. @fig:lcc-error shows the error for $4$ to $256$ steps. When the step is halved, the error falls by the factor $16.0$.

::: figure fig:lcc-error {fig=g8-lcc-error width=0.8}
The error of the program for one round of the circle at $60^\circ$ on the sphere, against the number $n$ of steps, on two logarithmic scales. The error is $9.9 \cdot 10^{-3}$ for $n = 4$ and $5.9 \cdot 10^{-10}$ for $n = 256$. The line has the slope $-4$.
:::

## Two tests

On an oriented surface, transport around the positively oriented boundary of a simple region turns each vector by $\int K \, dA$, up to multiples of $2\pi$ (@thm:lgb-holonomy). On the sphere this is @eq:lcc-latitude-angle. On the ellipsoid of @fig:lcc-transport take the curves $(\varphi, \theta) = (1.2 + r \cos t, \, 0.5 + r \sin t)$. The program computes the angle by transport with $300$ steps, and the integral of $K$ over the disc by a separate sum.

| $r$ | Angle by transport | Integral of $K$ |
| --- | --- | --- |
| 0.1 | 0.040584 | 0.040584 |
| 0.4 | 0.656210 | 0.656210 |
| 0.5 | 1.016184 | 1.016184 |

The components of a parallel vector change even when the vector keeps its length. So test the length by $g_{ij} v^i v^j$, and not by $\sum_i (v^i)^2$.

::: check chk:lcc-computing
1. Compute $\sin(x + \varepsilon)$ and $1/(x + \varepsilon)$ with $\varepsilon^2 = 0$.
2. The error is $3.9 \cdot 10^{-5}$ with $16$ steps. About how large is it with $160$ steps?
:::
