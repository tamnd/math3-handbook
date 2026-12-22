---
title: Computing with systems
---

## Checking a solution

An exponent such as $\frac n2 \big( 1 - \frac{1}{\sqrt{(2n-2)^2+1}} \big)$ invites errors of sign. A program can check it without any formula for derivatives.

::: algorithm alg:esy-residual (The residual of a system by differences)
Input: a matrix function $B$ that gives the coefficients $A \xi = \xi + (B : \xi) B$, a field $u$, a point $x \ne 0$ and a step $h$. Output: an approximation of $\operatorname{div}(A \nabla u)(x)$, one number for each equation.
1. Approximate each derivative $\partial_i g(y)$ by $\frac{1}{12h} \big( g(y - 2he_i) - 8 g(y - he_i) + 8 g(y + he_i) - g(y + 2he_i) \big)$. Its error is at most $C h^4$ for smooth $g$.
2. With this rule compute $\nabla u(y)$ and the flux $\nabla u + (B : \nabla u) B$ at the points $y = x \pm he_i$ and $y = x \pm 2he_i$.
3. Use the rule again for the divergence of the flux.
:::

```go file=examples/N11/systems/systems.go region=residual
// stencil is the difference quotient of order 4: points and weights.
var stencil = [4][2]float64{{-2, 1. / 12}, {-1, -8. / 12}, {1, 8. / 12}, {2, -1. / 12}}

func shifted(x []float64, j int, d float64) []float64 {
    y := append([]float64(nil), x...)
    y[j] += d
    return y
}

// Gradient has the entry d_i u^a in the row a and the column i.
func Gradient(u Field, x []float64, h float64) [][]float64 {
    g := zero(len(x))
    for i := range x {
        for _, s := range stencil {
            for a, v := range u(shifted(x, i, s[0]*h)) {
                g[a][i] += s[1] * v / h
            }
        }
    }
    return g
}

// Flux is A grad u = grad u + (B : grad u) B.
func Flux(b Coupling, u Field, x []float64, h float64) [][]float64 {
    g, m := Gradient(u, x, h), b(x)
    c := dot(m, g)
    for a := range g {
        for i := range g[a] {
            g[a][i] += c * m[a][i]
        }
    }
    return g
}

// Residual is the divergence of the flux at x, one number for each equation.
func Residual(b Coupling, u Field, x []float64, h float64) []float64 {
    r := make([]float64, len(x))
    for i := range x {
        for _, s := range stencil {
            for a, row := range Flux(b, u, shifted(x, i, s[0]*h), h) {
                r[a] += s[1] * row[i] / h
            }
        }
    }
    return r
}
```

By @eq:esy-dg-divergence and @eq:esy-dg-polynomial the exact residual of $x \, |x|^{-p}$ in De Giorgi's system is
$$ |\operatorname{div}(A \nabla u)| = |x|^{-p-1} \, \big| (n - 1)^2 (n - 2p)^2 - p (n - p) \big| . $$ {#eq:esy-residual}
So we multiply the computed residual by $|x|^{1+p}$. The result does not depend on $x$.

::: example ex:esy-residual-table (The residual near the exponent)
With $h = 10^{-3} |x|$ and random points in $\frac14 \le |x| \le 1$ the program gives the following values for $p = \gamma + t$.

| $n$ | $t = -0.05$ | $t = -0.02$ | $t = 0$ | $t = 0.02$ | $t = 0.05$ |
| --- | --- | --- | --- | --- | --- |
| $3$ | $0.6610$ | $0.2542$ | below $10^{-6}$ | $0.2406$ | $0.5760$ |
| $4$ | $1.3091$ | $0.5014$ | below $10^{-6}$ | $0.4718$ | $1.1241$ |
| $5$ | $2.1781$ | $0.8322$ | below $10^{-6}$ | $0.7802$ | $1.8531$ |

The residual is $0$ at one exponent only, and it grows linearly on both sides. The same program confirms @prop:esy-giusti-miranda for $n = 3, \dots, 6$, with a residual below $10^{-6}$.
:::

A zero residual at the points $x \ne 0$ is not yet a weak solution. The point $0$ needs the argument with the finite energy, and no program sees it.

## The energy in small balls

The second quantity to compute is $E(x, r)$ in @eq:esy-scaled-energy. For $n = 3$ the program adds $|\nabla u|^2$ over a grid in spherical coordinates around $x$.

::: example ex:esy-energies (Regular and singular points)
For the hedgehog $\frac{x}{|x|}$ at $0$, for the hedgehog at a point $e$ with $|e| = 1$, and for De Giorgi's field at $0$ the exact values are as follows, rounded.

| $r$ | hedgehog, $E(0, r)$ | hedgehog, $E(e, r)$ | De Giorgi, $E(0, r)$ |
| --- | --- | --- | --- |
| $\frac12$ | $25.13$ | $2.212$ | $42.11$ |
| $\frac14$ | $25.13$ | $0.530$ | $50.86$ |
| $\frac18$ | $25.13$ | $0.131$ | $61.43$ |

The computed values agree with the first two columns to three digits. In the second column the energy falls by the factor $4$ if the radius is halved, as $r^2$ does. By @lem:esy-small-energy we could stop at the first radius where the energy is below $\varepsilon$. In the first column no radius helps. In the last column we have $E(0, r) = 4\pi \, \frac{2 + (1 - \gamma)^2}{3 - 2\gamma} \, r^{2 - 2\gamma}$, which goes to infinity.
:::

## An elastic plate

For linear elasticity in the plane we use linear elements, as in Chapter 3 for one equation. The unknowns are the two components of the displacement at each node. The matrix has the form @eq:esy-elastic-weak for the hat functions, and @thm:esy-korn shows that it is positive.

::: algorithm alg:esy-elastic (Plane elasticity with linear elements)
Input: the numbers $\lambda$ and $\mu$, a load $f$, and $N$. The unit square is divided into $N^2$ squares of side $h = \frac1N$, and each square into two triangles. Output: the displacement at the nodes, if the boundary is clamped.
1. For each triangle compute the constant gradient of $u$ from its three nodes, then the strain and the stress $\sigma = \lambda (\operatorname{div} u) I + 2\mu e(u)$.
2. The force at the node $k$ is the sum over the triangles at $k$ of $|T| \, \sigma \nabla \psi_k$, where $\psi_k$ is the hat function. At the boundary set it to $0$.
3. Solve forces $=$ loads $h^2 f$ by conjugate gradients. Each step needs only the forces of step 2, and no matrix is stored.
:::

```go file=examples/N11/systems/systems.go region=elastic
// Forces applies the matrix of plane elasticity: v[k] is the displacement of
// the node k, and the result has the integral of stress : strain for the hat
// functions. No matrix is stored.
func (p Body) Forces(v [][2]float64) [][2]float64 {
    w, m := make([][2]float64, len(v)), p.N+1
    add := func(k [3]int, g [3][2]float64) { // one triangle, g = h grad(hat)
        var d [2][2]float64
        for c := 0; c < 3; c++ {
            for a := 0; a < 2; a++ {
                d[a][0] += v[k[c]][a] * g[c][0]
                d[a][1] += v[k[c]][a] * g[c][1]
            }
        }
        tr, sh := p.Lambda*(d[0][0]+d[1][1]), p.Mu*(d[0][1]+d[1][0])
        s := [2][2]float64{{tr + 2*p.Mu*d[0][0], sh}, {sh, tr + 2*p.Mu*d[1][1]}}
        for c := 0; c < 3; c++ {
            for a := 0; a < 2; a++ { // the area is h^2/2, the factors h cancel
                w[k[c]][a] += (s[a][0]*g[c][0] + s[a][1]*g[c][1]) / 2
            }
        }
    }
    for j := 0; j < p.N; j++ {
        for i := 0; i < p.N; i++ {
            k := j*m + i
            add([3]int{k, k + 1, k + m}, [3][2]float64{{-1, -1}, {1, 0}, {0, 1}})
            add([3]int{k + m + 1, k + m, k + 1}, [3][2]float64{{1, 1}, {-1, 0}, {0, -1}})
        }
    }
    for k := range w {
        if i, j := k%m, k/m; i == 0 || j == 0 || i == p.N || j == p.N {
            w[k] = [2]float64{} // clamped
        }
    }
    return w
}
```

::: example ex:esy-elastic-error (A test with a known solution)
Let $\lambda = 1.5$ and $\mu = 1$. For the displacement $u = (\sin \pi x_1 \sin \pi x_2, 0)$ the load is
$$ f = \pi^2 \big( (\lambda + 3\mu) \sin \pi x_1 \sin \pi x_2 , \ -(\lambda + \mu) \cos \pi x_1 \cos \pi x_2 \big) . $$
A force in the second direction is needed, although nothing moves in this direction. The largest error at the nodes is

| $N$ | $8$ | $16$ | $32$ | $64$ |
| --- | --- | --- | --- | --- |
| error | $0.0250$ | $0.00627$ | $0.00157$ | $0.00039$ |

It falls by the factor $4$ with each step, as for one equation with a smooth solution. A test with random displacements at the inner nodes shows Korn's inequality for the elements: the energy $\int |\nabla v|^2 \, dx$ is never more than $2 \int |e(v)|^2 \, dx$. It cannot be, because these $v$ are functions in $H_0^1$.
:::

::: check chk:esy-computing
1. Why does the step $h$ in @ex:esy-residual-table grow with $|x|$?
2. Derive the slope of the residual at $t = 0$ from @eq:esy-residual for $n = 3$, and compare with the table.
3. Compute $E(0, \frac{1}{16})$ for De Giorgi's field from the value at $\frac18$.
4. What does the matrix of @alg:esy-elastic do to a rigid motion, if the boundary is not clamped?
:::
