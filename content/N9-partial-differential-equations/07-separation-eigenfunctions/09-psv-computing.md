---
title: Computing eigenvalues
---

## The five-point matrix

Put a grid with the step $h$ on a plane region $U$, and let $u_{i,j}$ be the values at the grid points inside. As in @sec:plp-discrete we replace $-\Delta u$ by
$$ (A u)_{i,j} = \frac{4 u_{i,j} - u_{i+1,j} - u_{i-1,j} - u_{i,j+1} - u_{i,j-1}}{h^2} , $$ {#eq:psv-five-point}
with the value $0$ at every neighbor outside $U$. The matrix $A$ is symmetric and positive definite. Its smallest eigenvalue $\lambda_1^h$ is our approximation of $\lambda_1$.

For the unit square with $h = \frac1n$ the products of sines are eigenvectors, and
$$ \lambda_1^h = \frac{8}{h^2} \sin^2 \frac{\pi h}{2} = 2\pi^2 - \frac{\pi^4}{6} h^2 + O(h^4) . $$ {#eq:psv-square-discrete}
This is $19.577$ for $h = \frac{1}{10}$ and $19.699$ for $h = \frac{1}{20}$, against $2\pi^2 = 19.739$. When $h$ is halved, the error is divided by $4$.

## Inverse iteration

For the smallest eigenvalue, apply $A^{-1}$ many times. In the coordinates of the eigenvectors each step multiplies the coordinate number $k$ by $\frac{1}{\lambda_k^h}$, so the first coordinate wins, as in the heat equation for large $t$.

::: algorithm alg:psv-inverse-iteration (Inverse iteration for the first eigenvalue)
Input: the grid and the count of steps. Output: approximations of $\lambda_1^h$ and of its eigenvector $u$, with $|u| = 1$.

1. Start with a constant vector $u$ of length $1$.
2. Solve $A v = u$ by the method of conjugate gradients, which needs only products of $A$ with vectors. Replace $u$ by $\frac{v}{|v|}$.
3. After the last step return $\lambda = u \cdot Au$ and $u$.
:::

```go file=examples/N9/eigen/eigen.go region=inverse
// First returns the smallest eigenvalue of the five-point matrix and its
// eigenvector of length 1, by the given number of steps of inverse iteration.
func (g *Grid) First(steps int) (float64, []float64) {
    u := make([]float64, len(g.Near))
    for i := range u {
        u[i] = 1 / math.Sqrt(float64(len(u)))
    }
    lambda := 0.0
    for ; steps > 0; steps-- {
        v := g.Solve(u, 1e-8)
        size := math.Sqrt(dot(v, v))
        for i := range u {
            u[i] = v[i] / size
        }
        lambda = dot(u, g.Apply(u))
    }
    return lambda, u
}
```

If $\lambda_1^h < \lambda_2^h$ and the start is not orthogonal to the first eigenvector, each step reduces the error of the vector by the factor $\frac{\lambda_1^h}{\lambda_2^h}$. The Rayleigh quotient has an error of second order (@ex:psv-trial), so its error falls by the square of this factor. For the square this is $\big( \frac25 \big)^2 = 0.16$ in the limit $h \to 0$.

## Three regions

The package gives the following first eigenvalues. The L-shaped region is the one of @fig:psv-general.

| $h$ | unit disc | L-shaped region |
|---|---|---|
| $\frac{1}{10}$ | $5.5096$ | $9.6883$ |
| $\frac{1}{20}$ | $5.6183$ | $9.6670$ |
| $\frac{1}{40}$ | $5.6902$ | $9.6525$ |
| $\frac{1}{80}$ | $5.7404$ | $9.6453$ |
| exact | $5.7832$ | $9.6397$ |

For the disc the grid replaces the circle by a staircase. The error is about proportional to $h$, and the last value is still $0.7$ percent too small. For the L-shaped region the sides fit the grid. There the trouble is the corner that points inward, where the gradient of $\varphi_1$ is not bounded. Here the values are too large, by $0.0486$, $0.0272$, $0.0128$ and $0.0056$. These errors fall more slowly than for the square, as @fig:psv-lshape shows.

::: figure fig:psv-lshape {fig=n9-psv-lshape width=0.8}
The error $|\lambda_1^h - \lambda_1|$ against the step $h$ on logarithmic scales, for three regions. At $h = \frac{1}{10}$ they are, from top to bottom, the unit disc, the unit square and the L-shaped region. The dashed lines have, in this order, the slopes $1$, $2$ and $\frac43$.
:::

Fox, Henrici and Moler computed the first eigenvalues of the L-shaped region to many digits [@foxhenricimoler1967]. Their idea is close to this chapter. They took combinations of products of Bessel functions and sines around the corner. Each of these solves $-\Delta u = \lambda u$ exactly, so only the boundary values remain to be fitted. We have not proved that $\lambda_1^h \to \lambda_1$ for a general region. The bounds of this chapter still give a check: by @cor:psv-monotone the L-shaped region has $4.93 \le \lambda_1 \le 12.34$.

::: check chk:psv-computing
1. How many steps of inverse iteration reduce the error of the Rayleigh quotient for the square by the factor $10^{-6}$?
2. Extrapolate: use @eq:psv-square-discrete for $h = \frac{1}{10}$ and $h = \frac{1}{20}$ to improve the value for the square.
:::
