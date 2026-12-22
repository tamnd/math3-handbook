---
title: Computing distances
---

## The minimum on a grid

Let $n = 1$ and $H(p) = \frac12 p^2$, and let $g$ be known at the grid points $x_j = jh$, $0 \le j < N$. We replace the minimum over $y$ by a minimum over the grid:
$$ U_i = \min_{0 \le j < N} \Big\{ \frac{(x_i - x_j)^2}{2t} + g(x_j) \Big\} . $$ {#eq:phj-grid-min}
How large is the error? Let $y$ be a minimum point for $u(x_i, t)$, and let $x_j$ be a grid point with $|x_j - y| \le \frac h2$. Since $u(x_i, t) \le U_i$ and $|x_i - y| \le Kt$ (@exr:phj-lipschitz-slope), we get
$$ 0 \le U_i - u(x_i, t) \le \frac{|x_i - y|}{t} \cdot \frac h2 + \frac{h^2}{8t} + \frac{Kh}{2} \le Kh + \frac{h^2}{8t} , $$ {#eq:phj-grid-error}
provided that $[x_i - Kt, x_i + Kt]$ lies in the interval of the grid.

The direct computation needs $N^2$ steps. The next method needs a number of steps proportional to $N$. Each $j$ gives a parabola $\frac{(x - x_j)^2}{2t} + g(x_j)$, and $u$ is the lower envelope of the parabolas. All of them have the same leading coefficient, so two of them meet exactly once. With $x = \xi h$ and $a = \frac{h^2}{2t}$ the parabolas $i < j$ meet at
$$ \xi = \frac{i + j}{2} + \frac{g(x_j) - g(x_i)}{2a(j - i)} , $$ {#eq:phj-crossing}
and to the right of this point the parabola $j$ is lower. So we keep a list of the parabolas on the envelope, with the places where they begin.

::: algorithm alg:phj-hopf-lax (Hopf-Lax formula on a grid)
1. input: the values $g_0, \dots, g_{N-1}$, the step $h$ and the time $t$
2. for $j = 0, 1, \dots, N - 1$: compute the crossing @eq:phj-crossing of the parabola $j$ with the last parabola $i$ of the list; while it is not to the right of the place where $i$ begins, delete $i$ and try the parabola before it; then add $j$ to the list with this crossing as the place where it begins
3. go through the grid points from left to right, together with the list, and evaluate at each point the parabola that is lowest there
4. return the values $U_0, \dots, U_{N-1}$
:::

```go file=examples/N9/hopflax/hopflax.go region=envelope
a := h * h / (2 * t)
var hull []int     // the parabolas on the envelope, from left to right
var from []float64 // parabola hull[k] is the lowest one from from[k] on
for j := range g {
    s := math.Inf(-1)
    for len(hull) > 0 {
        i := hull[len(hull)-1]
        s = float64(i+j)/2 + (g[j]-g[i])/(2*a*float64(j-i))
        if s > from[len(from)-1] {
            break
        }
        hull, from = hull[:len(hull)-1], from[:len(from)-1]
    }
    hull, from = append(hull, j), append(from, s)
}
u, k := make([]float64, len(g)), 0
for i := range u {
    for k+1 < len(hull) && from[k+1] <= float64(i) {
        k++
    }
    d := float64(i - hull[k])
    u[i] = a*d*d + g[hull[k]]
}
return u
```

A deleted parabola $i$ is nowhere needed: before its beginning an older parabola is lower, and after it the parabola $j$. Each parabola is added once and deleted at most once, so the number of steps is proportional to $N$. The method is due to Felzenszwalb and Huttenlocher [@felzenszwalbhuttenlocher2012]. For the solutions of @ex:phj-corners with $h = \frac{1}{100}$ and $t = \frac12, 1, \frac32$ the program is exact up to rounding, because the minimum points are grid points.

## Fast sweeping

For $|\nabla u| = 1$ on a square grid with the step $h$ we replace the derivatives by differences that look to the side from which the front comes. Let $a$ be the smaller value of the two horizontal neighbors of a grid point, $b$ the smaller one of the two vertical neighbors. The value $U$ at the point is defined by
$$ \max(U - a, 0)^2 + \max(U - b, 0)^2 = h^2 . $$ {#eq:phj-upwind}
The left side grows with $U$ for $U > \min(a, b)$, so there is exactly one solution:
$$ U = \begin{cases} \min(a, b) + h , & |a - b| \ge h , \\ \frac12 \big( a + b + \sqrt{2h^2 - (a - b)^2} \big) , & |a - b| < h . \end{cases} $$ {#eq:phj-update}

::: algorithm alg:phj-sweeping (Fast sweeping for the distance)
1. input: a square grid with the step $h$, with the value $0$ at the sources and $\infty$ at all other points
2. go through all points of the grid and replace each value by the number @eq:phj-update if this is smaller
3. repeat step 2 with the other three orders of the points: each of the two indices runs up or down
4. repeat steps 2 and 3 until no value changes, and return the values
:::

```go file=examples/N9/hopflax/hopflax.go region=update
func update(a, b, h float64) float64 {
    if a > b {
        a, b = b, a
    }
    if !(b-a < h) { // also true if a and b are infinite
        return a + h
    }
    return (a + b + math.Sqrt(2*h*h-(b-a)*(b-a))) / 2
}
```

Each value depends only on neighbors with smaller values, so the information runs along the characteristics. A sweep with rising indices carries it along all characteristics that go up and to the right, in one pass. Four orders serve the four quadrants of directions. Zhao proved the convergence and error bounds [@zhao2005].

For one source at the center of the unit square, one round of four sweeps gives the final values. The largest errors for $h = \frac{1}{40}, \frac{1}{80}, \frac{1}{160}, \frac{1}{320}$ are $0.0256$, $0.0155$, $0.0092$ and $0.0053$. The ratio of the error to $h|\log h|$ is between $0.27$ and $0.30$. The logarithm comes from the source, where the second derivatives of the distance are of order $\frac1r$.

::: check chk:phj-computing
1. Find $U$ from @eq:phj-update for $h = 1$ and $a = b = 0$. What is the distance to the corner of a quarter plane, and which problem does this value approximate?
2. Why is the parabola with $j = 0$ never deleted in @alg:phj-hopf-lax?
:::
