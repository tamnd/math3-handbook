---
title: Computing
---

The program symmetrizes a polygon again and again, and then we compute the eigenvalues of @thm:isop-faber-krahn for some polygons.

## Symmetrization of a polygon

::: algorithm alg:isop-steiner (Steiner symmetrization of a polygon)
Input: the corners of a polygon in counterclockwise order. Output: the corners of its symmetrization in the direction of the $y$-axis.

1. Sort the distinct abscissas $x_0 < x_1 < \dots < x_m$ of the corners.
2. For each strip $x_{i-1} < x < x_i$ take the edges that cross it. Let $v(x)$ be the sum of the heights of the upper edges at $x$ minus the sum for the lower edges. Compute the limits of $v$ at the two ends of the strip.
3. For each limit $v$ at an end $x$ store the two points $(x, -\frac v2)$ and $(x, \frac v2)$. Leave out equal neighbors.
4. Return the lower points from left to right, and then the upper points from right to left.
:::

No corner lies inside a strip, so no two edges cross there, and $v$ is the length of the section. It is linear in the strip. So the output is exactly $E^s$, and only the rounding is an error. An upper edge runs from right to left, and this gives the sign in the program. For another direction we turn the polygon first. From $k$ corners we get at most $2k$.

```go file=examples/N20/isoperimetric/isoperimetric.go region=steiner
// Steiner symmetrizes a polygon in the direction of the y-axis. The corners
// are in counterclockwise order.
func Steiner(p []Point) []Point {
    xs := make([]float64, len(p))
    for i, a := range p {
        xs[i] = a.X
    }
    slices.Sort(xs)
    xs = slices.CompactFunc(xs, func(a, b float64) bool { return math.Abs(b-a) < 1e-12 })
    var low, high []Point
    for i := 1; i < len(xs); i++ {
        left, right := 0.0, 0.0 // the lengths at the ends of the strip
        for j, a := range p {
            b, sign := p[(j+1)%len(p)], -0.5
            if a.X > b.X {
                a, b, sign = b, a, 0.5
            }
            if mid := (xs[i-1] + xs[i]) / 2; a.X < mid && mid < b.X {
                m := (b.Y - a.Y) / (b.X - a.X)
                left += sign * (a.Y + m*(xs[i-1]-a.X))
                right += sign * (a.Y + m*(xs[i]-a.X))
            }
        }
        low = append(low, Point{xs[i-1], -left}, Point{xs[i], -right})
        high = append(high, Point{xs[i-1], left}, Point{xs[i], right})
    }
    slices.Reverse(high)
    same := func(a, b Point) bool { return math.Hypot(a.X-b.X, a.Y-b.Y) < 1e-12 }
    q := slices.CompactFunc(append(low, high...), same)
    if same(q[0], q[len(q)-1]) {
        q = q[1:]
    }
    return q
}
```

We take the L-shaped polygon with the corners $(0, 0), (3, 0), (3, 1), (1, 1), (1, 3), (0, 3)$. It has the area $5$ and the perimeter $12$. The random angles are $\pi s_j / m$ with $m = 2^{31} - 1$ and $s_{j+1} = 48271 \, s_j \bmod m$. The seed is $s_0$, and we use $s_2, s_3, \dots$. The perimeters are:

| Rounds | 0 | 1 | 2 | 4 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Seed 1 | 12.000 | 11.184 | 9.584 | 8.569 | 8.091 | 7.989 | 7.949 |
| Seed 3 | 12.000 | 9.675 | 8.717 | 8.006 | 7.947 | 7.930 | 7.928 |

By @thm:isop-inequality no value can be less than $2\sqrt{5\pi} = 7.927$. The table suggests that the perimeters tend to this number, but it is not a proof.

## Eigenvalues of polygons

For a convex polygon we put a grid of width $h$ over the plane and replace $-\Delta u$ at a grid point by differences with the four neighbors. If a neighbor is outside, then we use the boundary point at the distance $d \le h$ on the way to it, where $u = 0$. It adds $\frac{1}{hd}$ to the diagonal of the matrix, and an inner neighbor adds $\frac{1}{h^2}$. The matrix is symmetric, and we find its least eigenvalue by inverse iteration. The third row assumes that the error is a multiple of $h^2$, and so it is $\frac13 (4 \lambda_{1/64} - \lambda_{1/32})$. The regular polygons have the area $1$:

| Sides | 3 | 4 | 5 | 6 | 8 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| $h = \frac{1}{32}$ | 22.76 | 19.72 | 18.90 | 18.57 | 18.32 | 18.20 |
| $h = \frac{1}{64}$ | 22.78 | 19.74 | 18.91 | 18.58 | 18.34 | 18.21 |
| combined | 22.79 | 19.74 | 18.92 | 18.59 | 18.34 | 18.22 |

The exact values are $\frac{4\pi^2}{\sqrt3} = 22.79$ for the triangle and $2\pi^2 = 19.74$ for the square. All values are larger than $18.17$, the value of the disc, as @thm:isop-faber-krahn says. @fig:isop-eigenvalue shows more polygons.

::: figure fig:isop-eigenvalue {fig=n20-isop-eigenvalue width=0.75}
The first eigenvalue of the regular polygons with $k$ sides and area $1$. The dashed line is the value $18.17$ of the disc.
:::

::: check chk:isop-computing
1. What does @alg:isop-steiner return for the parallelogram with the corners $(0, 0), (1, 0), (2, 1), (1, 1)$? Compare the perimeters.
2. In the first table no number is larger than the one before it. Which theorem says this?
3. Use the second table to find the first eigenvalue of a regular hexagon of area $4$.
:::
