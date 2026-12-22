---
title: Computing with kernels
---

## Poisson's integral on the sphere

For the ball, the solution is an integral over the sphere, and we can compute it. In $\mathbb{R}^3$ we use the height $t$ and the angle $\phi$ around the axis, as for the means of Chapter 3. The heights are the nodes of a Gauss-Legendre rule, which is exact for polynomials of degree at most $2m - 1$. The angles are equally spaced. For data like those of the opening, which jump at the height $0$, we use one such rule on $[0, 1]$ and one on $[-1, 0]$.

::: algorithm alg:pgn-poisson-sphere (Poisson's integral in the unit ball of $\mathbb{R}^3$)
Input: a function $g$ on the unit sphere, a point $x$ with $|x| < 1$, and a number $m$. Output: an approximate value of the solution at $x$.

1. Find the $m$ nodes $h_i$ and the weights $w_i$ of the Gauss-Legendre rule on $[0, 1]$. The weights have the sum $1$.
2. For each node, for both heights $t = \pm h_i$, and for the angles $\phi_j = \frac{\pi (j + 1/2)}{m}$ with $0 \le j < 2m$, let $y$ be the point $(\sqrt{1 - t^2} \cos\phi_j, \sqrt{1 - t^2} \sin\phi_j, t)$. Add $w_i \, g(y) \, \frac{1 - |x|^2}{|x - y|^3}$ to the sum.
3. Divide the sum by $4m$.
:::

```go file=examples/N9/green/green.go region=poisson

// Poisson returns Poisson's integral of g over the unit sphere at the point
// x with |x| < 1. It uses m heights in each half of the sphere and 2m angles.
func Poisson(g func(Point) float64, x Point, m int) float64 {
    heights, weights := gauss(m)
    top := 1 - dist2(x, Point{})
    sum := 0.0
    for i, h := range heights {
        for _, t := range []float64{h, -h} {
            s := math.Sqrt(1 - t*t)
            for j := range 2 * m {
                a := math.Pi * (float64(j) + 0.5) / float64(m)
                y := Point{s * math.Cos(a), s * math.Sin(a), t}
                d := dist2(x, y)
                sum += weights[i] * g(y) * top / (d * math.Sqrt(d))
            }
        }
    }
    return sum / float64(4*m)
}

```

@eq:pgn-hemisphere is a test. At the height $\frac12$ the exact value is $0.8291796$. At the height $0.95$ it is $0.9891$. The program finds:

| $m$ | Height $0.5$ | Error | Height $0.95$ | Error |
| --- | --- | --- | --- | --- |
| $4$ | $0.8275043$ | $1.7 \cdot 10^{-3}$ | $0.2185$ | $7.7 \cdot 10^{-1}$ |
| $8$ | $0.8291785$ | $1.1 \cdot 10^{-6}$ | $0.4216$ | $5.7 \cdot 10^{-1}$ |
| $16$ | $0.8291796$ | $3.2 \cdot 10^{-13}$ | $0.7194$ | $2.7 \cdot 10^{-1}$ |
| $32$ | $0.8291796$ | $< 10^{-14}$ | $0.9463$ | $4.3 \cdot 10^{-2}$ |

::: pitfall pit:pgn-near-boundary (Close to the sphere)
When $x$ is near the sphere, the kernel is a narrow peak of width about $1 - |x|$. A rule whose points are farther apart than this does not see the peak. At the height $0.95$ the value for $m = 4$ is wrong by $0.77$, although the program gives no warning. A test with $g = 1$ shows the fault, since the result must be $1$. For a point near the sphere, compute $u(x) = g(x_0) + \int K(x, y) (g(y) - g(x_0)) \, dS(y)$ with the nearest point $x_0$ of the sphere. The peak is then multiplied by a small number, as in step 4 of the proof of @thm:pgn-poisson-ball.
:::

## Charges outside the region

For other regions we have no kernel, but we can imitate the method of images. One image charge solved the problem for the ball. For a general region we place many charges outside and choose their sizes so that the potential fits the data on the boundary. This is the method of fundamental solutions [@fairweather1998].

::: algorithm alg:pgn-charges (Charges outside the region)
Input: a bounded region $U \subset \mathbb{R}^3$, a function $g$ on $\partial U$, and numbers $k < p$. Output: a harmonic function on $U$ that is close to $g$ on $\partial U$.

1. Choose $k$ points $s_1, \dots, s_k$ on a surface around $\bar U$, and $p$ points $x_1, \dots, x_p$ on $\partial U$.
2. Find the charges $q_1, \dots, q_k$ for which the sum of the squares of the errors $\sum_{j} q_j \Phi(x_i - s_j) - g(x_i)$ over $i = 1, \dots, p$ is smallest.
3. Return $v(x) = \sum_j q_j \Phi(x - s_j)$. Compute the largest error $|v - g|$ at many other points of $\partial U$.
:::

```go file=examples/N9/green/green.go region=charges

// Fit returns the charges q at the points sources for which the sum of the
// squares of the errors sum_j q[j] Phi(x, sources[j]) - g(x) over the
// points x is smallest.
func Fit(g func(Point) float64, points, sources []Point) []float64 {
    a := make([][]float64, len(points)) // the last column is g
    for i, x := range points {
        a[i] = make([]float64, len(sources)+1)
        for j, y := range sources {
            a[i][j] = Phi(x, y)
        }
        a[i][len(sources)] = g(x)
    }
    return leastSquares(a)
}

// Potential returns the potential at x of the charges q at sources.
func Potential(q []float64, sources []Point, x Point) float64 {
    sum := 0.0
    for j, y := range sources {
        sum += q[j] * Phi(x, y)
    }
    return sum
}

// MaxError returns the largest |u - g| over the points, where u is the
// potential of the charges.
func MaxError(g func(Point) float64, q []float64, sources, points []Point) float64 {
    worst := 0.0
    for _, x := range points {
        worst = math.Max(worst, math.Abs(Potential(q, sources, x)-g(x)))
    }
    return worst
}

```

The function `leastSquares` solves the problem by reflections. The columns of the matrix are nearly dependent, and the normal equations would lose half of the digits.

How good is the result? The function $v$ is exactly harmonic on $U$ and smooth up to the boundary. All the error is on the boundary. If $u$ is the solution, then by @cor:plp-uniqueness
$$ \max_{\bar U} |v - u| = \max_{\partial U} |v - g| . $$ {#eq:pgn-error-bound}
So step 3 bounds the error in the whole region, and we need not know $u$. A method with a grid inside $U$ has no such simple bound. To be exact, the program takes the maximum over a finite set of points, so it finds this bound only approximately.

::: example ex:pgn-ellipsoid-green (The Green's function of an ellipsoid)
Let $U$ be the ellipsoid with the center $0$ and the semi-axes $1$, $0.8$ and $0.6$. By @thm:pgn-regular it has a Green's function, since it is convex. For $a = (0.3, 0, 0)$ we need the function $h_a$ with the values $\Phi(y - a)$ on the boundary. We put $k$ charges on the ellipsoid that is $1.7$ times as large, with $4k$ points on $\partial U$. Then $G(a, b) = \Phi(b - a) - h_a(b)$. We do the same for $b = (-0.2, 0.3, 0.1)$.

| $k$ | $G(a, b)$ | $G(b, a)$ | Error on $\partial U$ for $a$ | for $b$ |
| --- | --- | --- | --- | --- |
| $50$ | $0.03992743$ | $0.03992109$ | $4.5 \cdot 10^{-3}$ | $3.2 \cdot 10^{-3}$ |
| $100$ | $0.03992668$ | $0.03992678$ | $9.7 \cdot 10^{-4}$ | $2.2 \cdot 10^{-3}$ |
| $200$ | $0.03992628$ | $0.03992628$ | $1.4 \cdot 10^{-4}$ | $6.2 \cdot 10^{-4}$ |

The two values come from two different systems of equations. They agree to more and more digits, as the symmetry of @prop:pgn-symmetry predicts. The potential without the boundary is $\Phi(b - a) = 0.1345$. The cold surface takes away $70$ percent of it. Inside, the error is much smaller than on the boundary, because the errors on the boundary have both signs and their means are small.
:::

Where should the charges lie? For the ball and one pole $a$ the answer is the image point, and one charge is enough. If the surface with the charges lies outside that image point, no charges can come close to the data $\Phi(y - a)$ with small numbers $q_j$. The potential of the charges is harmonic up to the surface, and $h_a$ is not. If the data extend to a harmonic function on the whole space, a larger surface is better. @exr:pgn-ellipsoid-square measures this.

::: check chk:pgn-computing
1. The rule with $g = 1$ gives $0.23$ at some point $x$. What do you conclude?
2. In @alg:pgn-charges, why must no charge lie in $\bar U$?
3. The largest error on $\partial U$ is $2 \cdot 10^{-6}$. What do you know about the error at the center?
:::
