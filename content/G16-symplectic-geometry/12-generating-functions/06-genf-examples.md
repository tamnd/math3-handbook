---
title: Three or four
---

On $T^2$ the two theorems give three and four fixed points. This section gives maps with exactly these numbers. Then it looks at fixed points that the theorems do not count, and it finds the fixed points of a large motion with a program.

## Three critical points

A function on $T^2$ with only nondegenerate critical points has at least four of them. The function $\cos 2\pi x + \cos 2\pi y$ has exactly four. For three we need a degenerate critical point. Let
$$ f(x, y) = \sin \pi x \, \sin \pi y \, \sin \pi(x + y) . $$ {#eq:genf-three}
If $x$ or $y$ changes by $1$, then two of the factors change their signs. So $f$ is a function on $T^2$. By the formula for the sine of a sum
$$ \partial_xf = \pi\sin \pi y \, \sin \pi(2x + y) , \qquad \partial_yf = \pi\sin \pi x \, \sin \pi(x + 2y) . $$ {#eq:genf-three-gradient}

::: example ex:genf-three (Three critical points)
*There are exactly three.* Let both derivatives be $0$. If $\sin \pi y = 0$, then $\sin \pi(x + 2y) = \pm\sin \pi x$, so $\sin^2 \pi x = 0$ and the point is $(0, 0)$. The same holds if $\sin \pi x = 0$. In the remaining case $2x + y$ and $x + 2y$ are integers. So $x - y$ and $3x$ are integers, and the points are $(\frac13, \frac13)$ and $(\frac23, \frac23)$. There $f$ has the values $\pm\frac38\sqrt3 = \pm.6495$. These are the maximum and the minimum.

*The point $(0, 0)$.* Near $0$ we have $f \approx \pi^3xy(x + y)$. The three lines $x = 0$, $y = 0$ and $x + y = 0$ cut the neighborhood into six sectors, and $f$ is positive and negative in turn. So $0$ is a saddle with three valleys and three ridges, as in @fig:genf-three. A linear change of the variables takes the three lines to lines with equal angles. There the cubic form is a multiple of the imaginary part of $(x + iy)^3$. Its gradient has the direction $\frac\pi2 - 2\theta$ or the opposite one at the angle $\theta$, so it turns by $-4\pi$ along a circle around $0$. The *field index*, the number of turns, is $-2$. It is $1$ at the maximum and at the minimum. The sum $-2 + 1 + 1 = 0$ is the Euler characteristic of the torus. At an ordinary saddle the field index is $-1$. So this saddle does the work of two.
:::

::: figure fig:genf-three {fig=g16-genf-three width=0.95}
The function @eq:genf-three with three critical points. (a) Its level lines on the square $[-\frac12, \frac12]^2$, solid where $f > 0$ and dashed where $f < 0$. The straight lines $f = 0$ meet at the saddle in the center. The dots mark the maximum and the minimum. (b) The arrows of the field of $f$ near $0$. Along a circle around $0$ the arrow turns twice in the opposite sense.
:::

::: proposition prop:genf-three (Exactly three fixed points) {lean="none: Mathlib has no flows of Hamiltonian fields on the torus"}
Let $0 < \varepsilon \le \frac15$, and let $\varphi$ be the flow of $\varepsilon f$ on $T^2$ at the time $1$, with $f$ from @eq:genf-three. Then $\varphi$ has exactly three fixed points, namely the critical points of $f$. They are contractible, and $(0, 0)$ is degenerate.
:::

::: proof
The critical points are constant orbits. Let $z(t)$ be the lift to $\mathbb{R}^2$ of the orbit of a fixed point. By @eq:genf-three-gradient the length of the field is at most $\sqrt2\,\pi\varepsilon \le .89$. So $z(1) - z(0)$ is an integer vector with a length less than $1$, and it is $0$. The orbit is closed in the plane.

The second derivatives of $f$ are $2\pi^2\sin \pi y\cos \pi(2x + y)$, $2\pi^2\sin \pi x\cos \pi(x + 2y)$ and $\pi^2\sin 2\pi(x + y)$, the last one mixed. So the sum of the absolute values in each row of their matrix is at most $3\pi^2$, and this bounds the norm. The field of $\varepsilon f$ has the Lipschitz constant $L = 3\pi^2\varepsilon \le 5.93 < 2\pi$. By part 1 of @exr:hflw-small-period each closed orbit that is not a point has a period of at least $2\pi/L > 1$. So $z(t)$ is constant.

At $(0, 0)$ all second derivatives of $f$ are $0$. So the linear part of the flow there is the identity.
:::

So the bound $2n + 1$ of @thm:genf-arnold-torus is sharp for $n = 1$. There is no conflict with @thm:genf-nondegenerate-torus, because one of the three points is degenerate. For the flow of $\varepsilon(\cos 2\pi x + \cos 2\pi y)$ with $0 < \varepsilon < 1/\pi^2$, @sec:hflw-opening found exactly four fixed points. So the bound $4^n$ is sharp for $n = 1$ too.

## Fixed points of other classes

::: example ex:genf-other-classes (Orbits around the torus)
Let $H = g(y)$ on $T^2$. The flow at the time $1$ is $(x, y) \mapsto (x + g'(y), y)$. The points with $g'(y) = 0$ are the contractible fixed points. The points where $g'(y)$ is an integer $k \ne 0$ are fixed too, but their orbits go $k$ times around the torus. For $g = \frac3{4\pi}\sin 2\pi y$ we have $g' = \frac32\cos 2\pi y$. There are two circles of contractible fixed points, at $y = \frac14$ and $y = \frac34$. The four circles with $\cos 2\pi y = \pm\frac23$ consist of other fixed points. For a multiple of $g$ with $|g'| < 1$ they do not exist.
:::

So no bound for the other fixed points is possible. The number of the fixed points on the torus is at least the number that our theorems give, but it can be larger.

## A program for large motions

For products of shears each step has an explicit function $V_j$, and so has the discrete action. The package `examples/G16/fixedpoints` computes $\mathcal{A}$ with its gradient @eq:genf-gradient and its Hessian. It starts Newton's method at the paths of the points of a grid.

```go file=examples/G16/fixedpoints/fixedpoints.go region=newton
// Critical starts Newton's method at the paths of the m^2 points
// (i/m, j/m) and returns the critical points of the action that it finds.
func Critical(steps []Step, m int) []Point {
    n := len(steps)
    var found []Point
    for i := 0; i < m*m; i++ {
        x, y := Path(steps, float64(i/m)/float64(m), float64(i%m)/float64(m))
        x, y = x[:n], y[:n]
        for try := 0; try < 80; try++ {
            g, h := Derivatives(steps, x, y)
            d, ok := Solve(h, g)
            if !ok {
                break
            }
            t := math.Min(1, 0.2/(size(d)+1e-300))
            for j := range x {
                x[j] -= t * d[j]
                y[j] -= t * d[n+j]
            }
            if size(d) < 1e-13 {
                break
            }
        }
        if g, _ := Derivatives(steps, x, y); size(g) < 1e-11 {
            found = add(found, describe(steps, x, y))
        }
    }
    return found
}
```

For the motion of @fig:genf-mixing with the amplitude $a$ and the grid of $24^2$ points it finds:

| $a$ | $.1$ | $.2$ | $.3$ | $.4$ |
| --- | --- | --- | --- | --- |
| contractible fixed points found | $4$ | $4$ | $12$ | $14$ |

Here $n = 1$ and $N = 2$, so the bounds for the indices $1$, $2$, $3$ are $1$, $2$, $1$. For $a = .4$ the program finds one point of index $0$, three of index $1$, six of index $2$ and four of index $3$. The alternating sum $1 - 3 + 6 - 4$ is $0$. The values of $\mathcal{A}$ lie between $-.22$ and $.0906$. A finer grid gives the same points. The program proves that these points exist only up to rounding errors, and it does not prove that there are no others. The theorem gives the lower bound for all motions.

::: check chk:genf-examples
1. Show that $f(-x, -y) = -f(x, y)$ for the function @eq:genf-three. What does this say about the two extreme points?
2. For which $c > 0$ has the flow of $\frac{c}{2\pi}\sin 2\pi y$ at the time $1$ fixed points that are not contractible?
3. Which of the four critical points of $\cos 2\pi x + \cos 2\pi y$ become which kind of point of the discrete action in @ex:genf-two-steps?
:::
