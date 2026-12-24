---
title: Computing
---

## Newton's method for a minimal graph

We look for a function $u$ on a square with given values on the edge that solves
$$ R(u) = (1 + u_y^2) \, u_{xx} - 2 u_x u_y u_{xy} + (1 + u_x^2) \, u_{yy} = 0 . $$ {#eq:mnsr-residual}
On a grid with the step $h$ we replace the derivatives by central differences. The derivative of $R$ at $u$ in the direction $d$ is
$$ (1 + u_y^2) \, d_{xx} - 2 u_x u_y d_{xy} + (1 + u_x^2) \, d_{yy} + 2 (u_x u_{yy} - u_y u_{xy}) \, d_x + 2 (u_y u_{xx} - u_x u_{xy}) \, d_y . $$ {#eq:mnsr-linearized}

::: algorithm alg:mnsr-newton (Newton's method for the minimal surface equation)
Input: values on the edge of a square grid, and $\tau > 0$. Output: a grid function $u$ with these values and an approximate zero of $R$.

1. Let $u$ be the discrete harmonic function with the given values.
2. Solve the linear system in which @eq:mnsr-linearized is equal to $-R(u)$ at each inner grid point, with $d = 0$ on the edge.
3. Replace $u$ by $u + d$. If $\max |d| < \tau$, stop. Otherwise go to step 2.
:::

```go file=examples/N20/minimizers/minimizers.go region=stencil
// stencil returns the numbers w[a+1][b+1] with which the change of u at
// (i+a, j+b) enters the linear equation at (i, j).
func (f *Film) stencil(i, j int, k Kind) (w [3][3]float64) {
    h := 2 * f.L / float64(f.N)
    p, q, r, s, t := f.Jet(i, j)
    a, b, c, d, e := 1+q*q, -2*p*q, 1+p*p, 0.0, 0.0
    if k == Harmonic {
        a, b, c = 1, 0, 1
    }
    if k == Newton { // the derivatives of the residual in p and in q
        d, e = 2*p*t-2*q*s, 2*q*r-2*p*s
    }
    w[1][1] = -2 * (a + c) / (h * h)
    w[2][1], w[0][1] = a/(h*h)+d/(2*h), a/(h*h)-d/(2*h)
    w[1][2], w[1][0] = c/(h*h)+e/(2*h), c/(h*h)-e/(2*h)
    w[2][2], w[0][0] = b/(4*h*h), b/(4*h*h)
    w[2][0], w[0][2] = -b/(4*h*h), -b/(4*h*h)
    return w
}
```

`Jet` returns the differences for $u_x$, $u_y$, $u_{xx}$, $u_{xy}$ and $u_{yy}$. The kind `Frozen` leaves out the last two terms of @eq:mnsr-linearized. This is an iteration with frozen coefficients, like @alg:eql-frozen. The test is the surface of Scherk on $[-1, 1]^2$, where its gradient is bounded. We stop for $\tau = 10^{-10}$.

| $h$ | largest error | quotient | Newton steps | frozen steps |
| --- | --- | --- | --- | --- |
| $1/4$ | $0.000691$ | | $4$ | $10$ |
| $1/8$ | $0.000182$ | $3.80$ | $4$ | $11$ |
| $1/16$ | $0.000047$ | $3.84$ | $4$ | $12$ |

The error falls by nearly the factor $4$ if we halve $h$, so the order is about $2$. For $h = \frac1{16}$ the changes of the Newton steps are $4 \cdot 10^{-2}$, $9 \cdot 10^{-4}$, $4 \cdot 10^{-7}$ and less than $10^{-12}$. The frozen steps give the same function, and near the end each of them gains only a constant factor.

For data without a formula, as in @fig:mnsr-newton, we have only the program.

::: figure fig:mnsr-newton {fig=n20-mnsr-newton width=0.95}
The solution of the minimal surface equation on $[-1, 1]^2$ with the values $x^2 - y^2$ on the edge, computed with $h = \frac{1}{16}$. (a) The surface. (b) Its level lines. The film is flatter than the saddle: at $(\frac12, 0)$ its height is $0.167$, and the saddle has $0.25$.
:::

## Corners in a minimum cut

A minimum cut (@alg:fper-min-cut) finds a set of least cost in a grid. The cost of an edge per length is about $\varphi_4(\nu)$ or $\varphi_8(\nu)$ from @eq:fper-grid-norms, for four and for eight neighbors. Does the least cost cut the corners of the data? We repeat the comparison of Section 11.1 with these prices. The sides of the corner have the directions $0°$ and $\theta$.

```go file=examples/N20/minimizers/minimizers.go region=saving
// Saving returns what a cut through a corner saves per unit of the distance
// from the vertex. The sides have the directions phi and phi + theta.
func Saving(price Norm, phi, theta float64) float64 {
    a, b := math.Cos(phi), math.Sin(phi)
    c, d := math.Cos(phi+theta), math.Sin(phi+theta)
    return price(a, b) + price(c, d) - price(c-a, d-b)
}
```

| $\theta$ | true length | four neighbors | eight neighbors |
| --- | --- | --- | --- |
| $45°$ | $1.23463$ | $1.41421$ | $1.17157$ |
| $90°$ | $0.58579$ | $0$ | $0.58579$ |
| $135°$ | $0.15224$ | $0$ | $0$ |
| $157.5°$ | $0.03843$ | $0$ | $0$ |

The saving $0$ is exact. On the path along the two sides the direction changes from $180°$ to $\theta$. The price $\varphi_4$ is linear on each quadrant of directions, and $\varphi_8$ is linear on each sector between neighboring multiples of $45°$. If both directions lie in one such sector, then the path along the sides costs as much as the chord, and by the triangle inequality for the price no path costs less. So with four neighbors a right angle with sides along the axes stays, and with eight neighbors an angle of $135°$ stays. With eight neighbors a right angle does not stay. *A minimum cut can have corners that no minimizer has*. A finer grid does not remove them, because the prices do not depend on $h$.

::: check chk:mnsr-computing
1. Which terms of @eq:mnsr-linearized vanish at a point with $\nabla u = 0$?
2. Turn the right angle by $45°$, so that its sides have the directions $45°$ and $135°$. What does a cut save with four neighbors?
3. Why do we test the order on $[-1, 1]^2$ and not on the whole square $Q$ of @ex:mnsr-scherk?
:::
