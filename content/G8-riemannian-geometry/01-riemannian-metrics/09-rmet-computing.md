---
title: Computing distances
---

For the model spaces the distance has a formula. For a general metric on an open set of the plane we must compute the distance. A program gets the metric as a function that returns $g_{11}$, $g_{12}$, $g_{22}$ at a point.

The length of a segment from $p$ to $q$ is $\int_0^1 |q - p|_{p + t(q - p)} \, dt$, where $|v|_x$ is the length of $v$ in the metric at $x$. The midpoint rule computes it, and a polygon is a sum of segments. In the half-plane the segment from $(-1, 1)$ to $(1, 1)$ has the length $2$, and the polygon through $(0, \sqrt2)$ has the length $1.8113$. The distance is $1.76275$ (@ex:rmet-half-plane-distance).

## Shortest paths in a grid

We choose finitely many points and join some pairs by edges, and the weight of an edge is the length of its segment. Dijkstra's algorithm finds a path of least weight between two points, among all paths in the graph.

::: algorithm alg:rmet-length-grid (Distance by a grid graph)
1. input: a metric $g$ on a rectangle, a grid of mesh width $h$ on it, a number $m$, two grid points $p, q$
2. join two grid points if their difference is $h(a, b)$ with coprime integers $|a|, |b| \le m$
3. give each edge the length of its segment, by the midpoint rule
4. set $D(p) = 0$ and $D(x) = \infty$ for the other grid points
5. take the point $x$ with the least $D(x)$ that has not been taken before
6. if $x = q$, return $D(q)$
7. for each neighbour $y$ of $x$, replace $D(y)$ by the smaller of $D(y)$ and $D(x) + \text{weight}(x, y)$, and go to step 5
:::

A step with a common factor, such as $(2, 4)$, is not needed, since it consists of two steps $(1, 2)$. For $m = 5$ there are $80$ steps. The method `Distance` in `examples/G8/metrics` keeps the points in a queue, sorted by $D$.

@fig:rmet-grid compares $m = 1$ and $m = 5$ on a coarse grid. On the square $[-1.25, 1.25] \times [0.5, 3]$ with $N$ steps on a side we get:

| $N$ | output for $m = 5$ | excess | excess in percent |
| --- | --- | --- | --- |
| $50$ | $1.763802$ | $0.001055$ | $0.060$ |
| $100$ | $1.763767$ | $0.001019$ | $0.058$ |
| $200$ | $1.763746$ | $0.000999$ | $0.057$ |

The midpoint weights are a little too small here. The excess does not go to $0$. For $N = 200$ and $m = 1, 2, 3, 5$ it is $2.61$, $0.69$, $0.23$ and $0.06$ percent. So the number of directions decides, not the mesh width.

::: figure fig:rmet-grid {fig=g8-rmet-grid width=1.0}
Shortest grid paths from $(-1, 1)$ to $(1, 1)$ in the half-plane, for the mesh width $\frac18$, with the arc of the geodesic. (a) With the $8$ steps of $m = 1$ the length is $1.8090$. (b) With the $80$ steps of $m = 5$ it is $1.7672$. The distance is $1.7627$.
:::

::: pitfall
A finer grid does not give the distance in the limit. In the flat plane with $m = 5$ the best path from $(0, 0)$ to $(10, 1)$ has the length $5 + \sqrt{26} = 10.0990$ on each grid, while the distance is $\sqrt{101} = 10.0499$. To converge, let $m \to \infty$ and $h \to 0$ with $mh \to 0$.
:::

Let two neighbouring steps make the angle $\alpha$. A vector between them is a sum of nonnegative multiples of both, together at most $\frac{1}{\cos(\alpha/2)}$ times as long. The largest gap is $45$ degrees for $m = 1$ and $11.31$ degrees for $m = 5$, with the factors $1.0824$ and $1.0049$. Up to an error that tends to $0$ with $mh$, this bound holds for each metric that is conformal to the flat one.

::: check chk:rmet-computing
1. How many steps $(a, b)$ are there for $m = 2$?
2. Why is the output of @alg:rmet-length-grid for exact weights never smaller than the distance?
:::
