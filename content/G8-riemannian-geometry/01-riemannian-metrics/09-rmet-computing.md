---
title: Computing distances
---

For the model spaces the distance has a formula. For a general metric on an open set of the plane we must compute. In this section the metric is given as a function: for a point it returns the three numbers $g_{11}$, $g_{12}$, $g_{22}$. The geodesic equation of Chapter 2 finds curves of shortest length from a differential equation. Here we use a direct method, which gives an upper bound for the distance.

The length of a segment from $p$ to $q$ is $\int_0^1 |q - p|_{p + t(q - p)} \, dt$, where $|v|_x$ is the length of $v$ in the metric at $x$. The midpoint rule with $n$ parts computes it, and a polygon is a sum of segments:

```go file=examples/G8/metrics/metrics.go region=length
for i := 1; i < len(corners); i++ {
    p, q := corners[i-1], corners[i]
    v := Point{(q[0] - p[0]) / float64(n), (q[1] - p[1]) / float64(n)}
    for k := 0; k < n; k++ {
        s := float64(k) + 0.5
        sum += g.Norm(Point{p[0] + s*v[0], p[1] + s*v[1]}, v)
    }
}
```

In the half-plane the segment from $(-1, 1)$ to $(1, 1)$ has the length $2$, and the polygon through $(0, \sqrt2)$ has the length $1.8113$. The distance is $1.76275$ (@ex:rmet-half-plane-distance). So one corner removes most of the excess. With more corners we could move them until the length does not decrease any more. This finds a shortest curve near the first polygon, but perhaps not a shortest curve among all.

## Shortest paths in a grid

A graph has no such problem. We choose finitely many points and join some pairs by edges. The weight of an edge is the length of its segment. Dijkstra's algorithm then finds a path of least weight between two points, among all paths in the graph.

::: algorithm alg:rmet-length-grid (Distance by a grid graph)
1. input: a metric $g$ on a rectangle, a grid of mesh width $h$ on it, a number $m$, two grid points $p, q$
2. join two grid points if their difference is $h(a, b)$ with coprime integers $|a|, |b| \le m$
3. give each edge the length of its segment, by the midpoint rule
4. set $D(p) = 0$ and $D(x) = \infty$ for the other grid points
5. take the point $x$ with the least $D(x)$ that has not been taken before
6. if $x = q$, return $D(q)$
7. for each neighbour $y$ of $x$, replace $D(y)$ by the smaller of $D(y)$ and $D(x) + \text{weight}(x, y)$, and go to step 5
:::

A step with a common factor, such as $(2, 4)$, is not needed, since it consists of two steps $(1, 2)$. For $m = 5$ there are $80$ steps. The program keeps the points in a queue, sorted by $D$.

```go file=examples/G8/metrics/metrics.go region=grid
for pq.Len() > 0 {
    top := heap.Pop(pq).(item)
    if top.k == goal {
        break
    }
    if top.d > dist[top.k] {
        continue
    }
    i, j := top.k%w, top.k/w
    for _, s := range steps {
        a, b := i+s[0], j+s[1]
        if a < 0 || a > gr.NX || b < 0 || b > gr.NY {
            continue
        }
        x, y := gr.At(i, j), gr.At(a, b)
        mid := Point{(x[0] + y[0]) / 2, (x[1] + y[1]) / 2}
        d := top.d + g.Norm(mid, Point{y[0] - x[0], y[1] - x[1]})
        if k := b*w + a; d < dist[k] {
            dist[k], from[k] = d, top.k
            heap.Push(pq, item{d, k})
        }
    }
}
```

@fig:rmet-grid compares $m = 1$ and $m = 5$ on a coarse grid. We now take the square $[-1.25, 1.25] \times [0.5, 3]$ with $N$ steps on a side.

| $N$ | output for $m = 5$ | excess | excess in percent |
| --- | --- | --- | --- |
| $50$ | $1.763802$ | $0.001055$ | $0.060$ |
| $100$ | $1.763767$ | $0.001019$ | $0.058$ |
| $200$ | $1.763746$ | $0.000999$ | $0.057$ |

The excess does not go to $0$. For $N = 200$ and $m = 1, 2, 3, 5$ it is $2.61$, $0.69$, $0.23$ and $0.06$ percent. So the number of directions decides, not the mesh width.

::: figure fig:rmet-grid {fig=g8-rmet-grid width=1.0}
Shortest grid paths from $(-1, 1)$ to $(1, 1)$ in the half-plane, for the mesh width $\frac18$, with the arc of the geodesic. Left: with the $8$ steps of $m = 1$ the length is $1.8090$. Right: with the $80$ steps of $m = 5$ it is $1.7672$. The distance is $1.7627$.
:::

::: pitfall
A finer grid does not give the distance in the limit. In the flat plane go from $(0, 0)$ to $(10, 1)$ with $m = 5$. The best path uses the steps $(1, 0)$ and $(5, 1)$ and has the length $5 + \sqrt{26} = 10.0990$ on each grid that contains both points, while the distance is $\sqrt{101} = 10.0499$. To converge, let $m \to \infty$ and $h \to 0$ with $mh \to 0$.
:::

We can bound this error. Let two neighbouring steps make the Euclidean angle $\alpha$. A vector between them is a combination of the two with nonnegative coefficients. For unit steps the sum of the two parts is at most $\frac{1}{\cos(\alpha/2)}$ times the length of the vector, with equality for the direction in the middle. For $m = 5$ the largest gap is the angle between $(1, 0)$ and $(5, 1)$, $11.31$ degrees, and the factor is $1.0049$. For $m = 1$ the gap is $45$ degrees and the factor is $1.0824$. These bounds hold for each metric that is a multiple of the flat one, up to an error that tends to $0$ with $mh$. For other metrics the angles must be measured with $g$.

::: check chk:rmet-computing
1. How many steps $(a, b)$ are there for $m = 2$?
2. Why is the output of @alg:rmet-length-grid for exact weights never smaller than the distance?
:::
