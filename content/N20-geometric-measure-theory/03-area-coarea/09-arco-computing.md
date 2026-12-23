---
title: Computing
---

The area formula turns the area of a parametrized surface into an integral over a flat domain. The coarea formula gives the area of a level set without any parametrization.

## Areas from a parametrization

The program below adds $\sqrt{|a|^2 |b|^2 - (a \cdot b)^2}$ over the cells of a grid. The vectors $a$ and $b$ are differences of $f$ between the midpoints of opposite sides of the cell. So each term is the area of a parallelogram that is nearly tangent to the surface.

```go file=examples/N20/areaformula/areaformula.go region=area
// Area integrates the Jacobian of f over the rectangle [a, b] x [c, d] by the
// midpoint rule with n x n cells. Difference quotients replace the derivative.
func Area(f func(s, t float64) [3]float64, a, b, c, d float64, n int) float64 {
    h, k := (b-a)/float64(n), (d-c)/float64(n)
    sum := 0.0
    for i := range n {
        for j := range n {
            s, t := a+(float64(i)+0.5)*h, c+(float64(j)+0.5)*k
            u := sub(f(s+h/2, t), f(s-h/2, t))
            v := sub(f(s, t+k/2), f(s, t-k/2))
            sum += Jacobian2(u, v)
        }
    }
    return sum
}
```

For the torus of @ex:arco-torus with $R = 2$ and $a = 1$ and $100 \times 100$ cells it returns $78.93$, against $8 \pi^2 = 78.96$. The result is the area *with multiplicity*. If the parameters run over the rectangle $[0, 4\pi] \times [0, 2\pi]$, the program returns about twice the area.

## Areas of level sets

Let $u \colon \mathbb{R}^n \to \mathbb{R}$ be Lipschitz, and let $\varphi_\delta(\tau) = \frac1\delta \max \big( 0, 1 - \frac{|\tau|}{\delta} \big)$, a hat function with the integral $1$. The formula @eq:arco-coarea-change with $g(x) = \varphi_\delta(u(x) - t)$ is
$$ \int_{\mathbb{R}^n} \varphi_\delta(u(x) - t) \, |Du(x)| \, dx = \int_{-\infty}^\infty \varphi_\delta(\tau - t) \, \mathcal{H}^{n-1}(\{u = \tau\}) \, d\tau . $$ {#eq:arco-strip}
The right side is a mean of the areas of the level sets between $t - \delta$ and $t + \delta$. The left side is an integral over space, and a sum over a grid approximates it.

::: algorithm alg:arco-level-area (The area of a level set from a grid)
Input: the values of $u$ at the corners of the cubes of a grid with the edge $h$, a level $t$ and a number $\delta > 0$. Output: an estimate of $\mathcal{H}^{n-1}(\{u = t\})$ in the region of the grid.

1. For each cube let $\bar u$ be the mean of the $2^n$ values at its corners.
2. If $|\bar u - t| < \delta$, let $D_i$ be the mean of the differences of $u$ along the $2^{n-1}$ edges in the direction $i$, divided by $h$.
3. Return the sum of $\varphi_\delta(\bar u - t) \, \big( D_1^2 + \dots + D_n^2 \big)^{1/2} \, h^n$ over these cubes.
:::

```go file=examples/N20/areaformula/areaformula.go region=level
// LevelArea estimates the area of the level set {u = t} in the cube [-r, r]^n
// from the values of u on a grid with N cells on each edge. The weight of a
// cell is a hat function of the width delta.
func LevelArea(u func(x []float64) float64, n int, r, t, delta float64, N int) float64 {
    h := 2 * r / float64(N)
    x, cell := make([]float64, n), make([]int, n)
    val := make([]float64, 1<<n)
    sum := 0.0
    for {
        mean := 0.0
        for c := range val {
            for i := range x {
                x[i] = -r + h*float64(cell[i]+c>>i&1)
            }
            val[c] = u(x)
            mean += val[c] / float64(len(val))
        }
        if w := 1 - math.Abs(mean-t)/delta; w > 0 {
            grad := 0.0
            for i := range n {
                g := 0.0
                for c := range val {
                    g += val[c] * float64(2*(c>>i&1)-1)
                }
                grad += g * g
            }
            sum += w * math.Sqrt(grad) / (h * float64(len(val)/2))
        }
        i := 0
        for ; i < n; i++ {
            if cell[i]++; cell[i] < N {
                break
            }
            cell[i] = 0
        }
        if i == n {
            return sum * math.Pow(h, float64(n)) / delta
        }
    }
}
```

For $u(x) = |x|$, $t = 1$ and $\delta = 2h$ the exact values are $2\pi = 6.283$ in the plane and $4\pi = 12.566$ in space. On the cube $[-\frac32, \frac32]^n$ the program gives (rounded)

| $h$ | $n = 2$ | $n = 3$ |
| --- | --- | --- |
| $\frac1{10}$ | 6.277 | 12.593 |
| $\frac1{20}$ | 6.295 | 12.581 |
| $\frac1{40}$ | 6.281 | 12.563 |

::: pitfall pit:arco-thin-strip (A strip that is too thin)
The strip $|u - t| < \delta$ has a width of about $\frac{2\delta}{|Du|}$. If this is less than $h$, some parts of the strip contain no center of a cube, and the sum is irregular. For $u = (x^2 - 1)^2 + y^2$ on $[-4, 4]^2$ and $t = 9$ the level line has the length $17.67$. With $h = \frac1{25}$ and $\delta = \frac1{20}$ the program returns $11.48$. On the line $|Du|$ goes up to $24$. Take $\delta$ at least $2h \max |Du|$ near the level set, and make $h$ smaller if this $\delta$ is too large.
:::

The method needs no list of the pieces of the level set. It works at a level where the pieces join, but then the error is larger. For almost every $t$ the right side of @eq:arco-strip tends to $\mathcal{H}^{n-1}(\{u = t\})$ for $\delta \to 0$, if $|Du|$ is integrable. This is Lebesgue's differentiation theorem (@thm:ldiff-lebesgue-differentiation).

## Mean shadows

The shadow of a convex polyhedron is the convex hull of the projections of its corners. By @ex:arco-archimedes a uniform grid in the height $z$ and the angle $\theta$ gives directions that are spread evenly over the sphere. With $50$ heights and $100$ angles the program of this chapter returns $1.501$ for the mean shadow of the unit cube. By @ex:arco-cube the exact value is $\frac32$.

::: check chk:arco-computing
1. Why does the first program not need the exact derivative of $f$?
2. For $u(x) = |x|$ in the plane and $\delta < t$, what is the exact value of the right side of @eq:arco-strip?
3. What does @alg:arco-level-area return if no value $\bar u$ is within $\delta$ of $t$?
:::
