---
title: Computing
---

The programs of this chapter are in `examples/N20/simonscone`. They find curves of least cost in the quarter plane and the first eigenvalue of the second variation on a ring.

## Shortest curves

By @prop:scon-weight a curve from $(1, 1)$ to an axis has the cost $\int_\gamma (uv)^k \, ds$. We compute the least cost in two ways. The first is a shortest path in a network, and the second follows the equation of the curve.

::: algorithm alg:scon-geodesic (Least cost from a point to the axes)
Input: a whole number $k \ge 1$, a grid size $N$ and a reach $q$.

1. The nodes are the points $(\frac{i}{N}, \frac{j}{N})$ with $0 \le i, j \le N$. Join two nodes if their difference is $\frac1N (a, b)$ with $\lvert a \rvert, \lvert b \rvert \le q$ and $a$, $b$ without a common factor. The price of a pair is the integral of $(uv)^k$ along the segment.
2. Start at $(1, 1)$ with the cost $0$. Always take the node with the least cost that is not finished, and update its neighbors (the algorithm of Dijkstra).
3. Stop at the first node on an axis. Its cost is an upper bound for the least cost.
4. To improve the result, solve $u' = \cos\theta$, $v' = \sin\theta$ and @eq:scon-profile from the point $(1, 0)$ with $\theta = \frac{\pi}{2}$ up to the first point $(b, b)$ on the diagonal. Divide the cost of this curve by $b^{2k+1}$. If the curve does not meet the diagonal, this step gives no candidate.
:::

For $k \le 3$ the price of a segment is computed exactly, up to rounding: $(uv)^k$ is a polynomial of degree $2k \le 6$ along the segment, and four Gauss points integrate degree $7$ without error.

```go file=examples/N20/simonscone/simonscone.go region=segment
// Point is a point (u, v) of the closed quarter plane.
type Point struct{ U, V float64 }

// Segment returns the integral of (uv)^k along the segment from p to q.
// It is exact up to rounding for k <= 3.
func Segment(p, q Point, k int) float64 {
    sum := 0.0
    for _, g := range gauss {
        u := p.U + g[0]*(q.U-p.U)
        v := p.V + g[0]*(q.V-p.V)
        sum += g[1] * math.Pow(u*v, float64(k))
    }
    return sum * math.Hypot(q.U-p.U, q.V-p.V)
}
```

```go file=examples/N20/simonscone/simonscone.go region=grid
// GridLeast returns the least cost of a path from (1, 1) to an axis on the
// grid with step 1/n in the unit square. A step of a path moves by at most
// reach cells in each direction. The second value is the end point.
func GridLeast(k, n, reach int) (float64, Point) {
    at := func(i, j int) Point {
        return Point{float64(i) / float64(n), float64(j) / float64(n)}
    }
    best := make([]float64, (n+1)*(n+1))
    for i := range best {
        best[i] = math.Inf(1)
    }
    q := &queue{{n, n, 0}}
    for q.Len() > 0 {
        x := heap.Pop(q).(item)
        if x.i == 0 || x.j == 0 {
            return x.cost, at(x.i, x.j)
        }
        if x.cost > best[x.i*(n+1)+x.j] {
            continue
        }
        for di := -reach; di <= reach; di++ {
            for dj := -reach; dj <= reach; dj++ {
                i, j := x.i+di, x.j+dj
                if gcd(di, dj) != 1 || i < 0 || j < 0 || i > n || j > n {
                    continue
                }
                c := x.cost + Segment(at(x.i, x.j), at(i, j), k)
                if c < best[i*(n+1)+j] {
                    best[i*(n+1)+j] = c
                    heap.Push(q, item{i, j, c})
                }
            }
        }
    }
    return math.Inf(1), Point{}
}
```

Every path on the grid is a true curve. So the result is a cost that some curve has, and it cannot be less than the infimum. The diagonal is a path on every grid. So the result is never larger than $\frac{\sqrt2}{2k+1}$, apart from rounding. For $N = 40$ and $q = 6$ the program gives $0.4628$ for $k = 1$, and $0.2828$ and $0.2020$ for $k = 2$ and $k = 3$. In the last two cases the path is the diagonal. For $k = 3$ this is the exact answer by @prop:scon-curves.

For $k = 2$ the grid is too coarse to see that another curve is cheaper. Step 4 sees it.

```go file=examples/N20/simonscone/simonscone.go region=shoot
// Shoot follows the curve of a minimal hypersurface from (1, 0) up to its
// first point on the diagonal, or up to the arc length limit. It scales the
// curve so that this point is (1, 1), and returns the cost and the end (a, 0).
func Shoot(k int, h, limit float64) (cost, a float64, ok bool) {
    kf := float64(k)
    f := func(y [4]float64) [4]float64 {
        sin, cos := math.Sincos(y[2])
        return [4]float64{cos, sin, kf * (cos/y[1] - sin/y[0]),
            math.Pow(y[0]*y[1], kf)}
    }
    // The first terms of the power series at the axis.
    e := h / 10
    y := [4]float64{1 + kf*e*e/(2*(kf+1)), e, math.Pi/2 - kf*e/(kf+1),
        math.Pow(e, kf+1) / (kf + 1)}
    for s := e; s < limit; {
        step := h * math.Max(math.Min(1, 20*y[1]), s)
        z := rk4(f, y, step)
        if z[0] <= z[1] {
            t := (y[0] - y[1]) / ((y[0] - y[1]) - (z[0] - z[1]))
            u := y[0] + t*(z[0]-y[0])
            c := y[3] + t*(z[3]-y[3])
            return c / math.Pow(u, 2*kf+1), 1 / u, true
        }
        y, s = z, s+step
    }
    return 0, 0, false
}
```

At the axis the equation has the form $\frac{0}{0}$. If $\theta = \frac\pi2 - \beta v + \dots$ near $v = 0$, then @eq:scon-profile gives $-\beta = k(\beta - 1)$, so $\beta = \frac{k}{k+1}$. The program starts with these terms at a small distance from the axis. Scaling by $\lambda$ multiplies the cost by $\lambda^{2k+1}$, so the last line moves the point on the diagonal to $(1,1)$.

::: example ex:scon-geodesic-one (The curve of least cost for $k = 1$)
The curve from $(1, 0)$ meets the diagonal at $(b, b)$ with $b = 1.572$. After the division by $b$ it runs from $(0.636, 0)$ to $(1, 1)$, and its cost is $0.46268$. The diagonal costs $0.47140$ and the segment to $(\frac12, 0)$ costs $0.46585$. For $k = 2$ the curve ends at $(0.314, 0)$ and costs $0.28281$, against $0.28284$ for the diagonal. For $k = 3$ the program finds no crossing up to the arc length $1000$.
:::

The curve that solves the equation is a candidate and not a proof: a curve at rest need not be the cheapest. For $k = 1$ the value agrees with the grid up to $0.0002$, and the grid value is an upper bound.

## The first eigenvalue

The cone over $S^k \times S^k$ is not stable for $k \le 2$. How large must a piece of the cone be to show it? Let $1 < R$, and let $M_R$ be the ring $\{ 1 < \lvert z \rvert < R \}$ of a cone with $\lvert A \rvert^2 = \frac{c}{r^2}$. We take the least value of

$$ \frac{Q(\varphi)}{\int_{M_R} \varphi^2 / r^2} $$

over all functions $\varphi \ne 0$ that are $0$ for $r = 1$ and $r = R$. We call it $\lambda_1(R)$. The weight $r^{-2}$ makes it invariant under scaling. By @eq:scon-radial we need the least quotient of $\int \psi'^2$ and $\int \psi^2$ on an interval of length $\log R$ with the value $0$ at both ends. It is $\bigl( \frac{\pi}{\log R} \bigr)^2$, with $\psi$ a sine. For functions that also depend on $\sigma$ the quotient is not smaller, by the inequality on each ray. So

$$ \lambda_1(R) = \frac{(n-3)^2}{4} - c + \Bigl( \frac{\pi}{\log R} \Bigr)^2 . $$ {#eq:scon-eigenvalue}

The program does not use this formula. It replaces $r$ by $s = \log r$, divides the interval into equal cells and counts the negative pivots of the tridiagonal matrix. For $4000$ cells the results differ from @eq:scon-eigenvalue by less than $10^{-4}$. For $c = n - 2$ they are:

| $n$ | $R = 10$ | $R = 100$ | $R = 1000$ | limit for $R \to \infty$ |
|---|---|---|---|---|
| $4$ | $0.1115$ | $-1.2846$ | $-1.5432$ | $-1.75$ |
| $6$ | $0.1115$ | $-1.2846$ | $-1.5432$ | $-1.75$ |
| $7$ | $0.8615$ | $-0.5346$ | $-0.7932$ | $-1$ |
| $8$ | $2.1115$ | $0.7154$ | $0.4568$ | $0.25$ |

```go file=examples/N20/simonscone/simonscone.go region=eigenvalue
// RingEigenvalue returns the least quotient of the second variation and the
// integral of phi^2/r^2 over functions on the ring 1 < r < R of a cone in R^n
// with |A|^2 = c/r^2 that are 0 for r = 1 and r = R. It uses cells equal
// steps in log r.
func RingEigenvalue(n int, c, R float64, cells int) float64 {
    h := math.Log(R) / float64(cells)
    weight := func(s float64) float64 { return math.Exp(float64(n-3) * s) }
    // below reports whether some eigenvalue is less than x: then a pivot of
    // the elimination for the tridiagonal matrix is negative.
    below := func(x float64) bool {
        pivot, left := math.Inf(1), 0.0
        for i := 1; i < cells; i++ {
            s := float64(i) * h
            right := weight(s+h/2) / h
            if i == 1 {
                left = weight(s-h/2) / h
            }
            pivot = left + right - (c+x)*h*weight(s) - left*left/pivot
            if pivot < 0 {
                return true
            }
            left = right
        }
        return false
    }
    lo, hi := -c-1, 1e6
    for range 100 {
        if mid := (lo + hi) / 2; below(mid) {
            hi = mid
        } else {
            lo = mid
        }
    }
    return (lo + hi) / 2
}
```

For $n = 4$ and $n = 6$ the eigenvalue becomes negative at $R = e^{\pi / \sqrt{1.75}} = 10.75$. A smaller ring of the cone is stable, although the whole cone is not. So a computation on a grid that covers only the ratio $10$ between the largest and the smallest radius cannot find the instability by a small change. For $n = 8$ the eigenvalue is positive for every $R$.

::: check chk:scon-computing
1. Why is the result of the grid never less than the true infimum?
2. The program gives $0.2828$ for $k = 2$ on the grid. Does this show that the diagonal is the cheapest curve?
3. For which $R$ is the ring of the cone for $n = 7$, $c = 5$ unstable?
:::
