---
title: Closest pair of points
---

An air traffic controller watches $n$ aircraft on a map and wants the two that are nearest to each other. The test of all $\binom{n}{2}$ pairs takes $\Theta(n^2)$ steps. Divide and conquer finds the pair in $O(n \log n)$ steps. The combine step is the interesting part of the method, and a small geometric argument bounds it.

## The problem

::: definition def:dac-closest-pair (Closest pair problem)
The **closest pair problem** is: given $n \ge 2$ points $p_1, \dots, p_n$ in the plane, find the smallest distance $\delta = \min_{i < j} |p_i - p_j|$ and a pair that attains it.
:::

::: lean def:dac-closest-pair
:::

The points may repeat, and then $\delta = 0$. Each step of the word RAM here handles one real coordinate. The algorithm sorts the points by $x$ once, before the first call. Each call then gets its points sorted by $x$, and returns them sorted by $y$, as merge sort does.

Let the $n$ points of a call be sorted by $x$. Put the first $m = \lfloor n/2 \rfloor$ points into the left half $P_L$ and the others into the right half $P_R$, and let $x_m$ be the $x$ of the first point of $P_R$. Each point of $P_L$ has $x \le x_m$, and each point of $P_R$ has $x \ge x_m$. Two calls give the smallest distances $\delta_L$ in $P_L$ and $\delta_R$ in $P_R$. Let $\delta = \min(\delta_L, \delta_R)$. A pair at a distance less than $\delta$ must have one point in each half. Both of its points then lie in the strip $|x - x_m| < \delta$, since their $x$ differ by less than $\delta$ and lie on both sides of $x_m$. @fig:dac-closest-pair shows the strip.

::: figure fig:dac-closest-pair {fig=d12-dac-closest-pair width=0.85}
The split of 24 points at the dashed line $x = x_m$, with the smallest distances $\delta_L$ and $\delta_R$ inside the halves. The shaded strip of width $2\delta$ holds all pairs that can be closer. Above a point $p$ of the strip, the rectangle of height $\delta$ splits into eight squares of side $\delta/2$, and each square holds at most one point.
:::

In the worst case the strip holds all $n$ points, so a test of all its pairs takes $\Theta(n^2)$ steps again. The next proposition removes most of these tests.

::: proposition prop:dac-strip (Seven points in the strip) {lean="none: the proof packs points into squares of the strip, and it is long"}
Let the points of the strip be sorted by $y$, and let $p$ be one of them. At most seven points that come after $p$ in this order have a $y$ less than $y_p + \delta$.
:::

::: proof
Such a point $q$ lies in the rectangle $[x_m - \delta, x_m + \delta] \times [y_p, y_p + \delta]$. Split the left part $[x_m - \delta, x_m] \times [y_p, y_p + \delta]$ into four closed squares of side $\delta/2$. Two points in one square are at most $\delta/\sqrt2 < \delta$ apart, and two points of $P_L$ are at least $\delta_L \ge \delta$ apart. So each square holds at most one point of $P_L$, and the left part holds at most four points of $P_L$. In the same way the right part holds at most four points of $P_R$. A point of $P_L$ in the rectangle has $x \le x_m$, so it lies in the left part, and a point of $P_R$ lies in the right part. So the rectangle holds at most eight points of the strip, and $p$ is one of them.
:::

::: algorithm alg:dac-closest-pair (Closest pair)
1. given $n \ge 2$ points sorted by $x$; the algorithm returns $\delta$ and leaves the points sorted by $y$
2. if $n \le 3$, test all pairs, sort the points by $y$ and return the smallest distance
3. let $m = \lfloor n/2 \rfloor$ and let $x_m$ be the $x$ of point $m + 1$
4. let $\delta = \min(\delta_L, \delta_R)$, with the calls on points $1, \dots, m$ and $m + 1, \dots, n$
5. merge the two halves by $y$, as in merge sort
6. let $s_1, \dots, s_t$ be the points with $|x - x_m| < \delta$, in the order by $y$
7. for $i = 1$ to $t$
8. | for $j = i + 1, i + 2, \dots$ while $j \le t$ and $y(s_j) - y(s_i) < \delta$
9. | | let $\delta = \min(\delta, |s_i - s_j|)$
10. return $\delta$
:::

The Go function `ClosestPair` of `examples/D12/divide` sorts the points by $x$ and calls `closest`, which follows the algorithm:

```go file=examples/D12/divide/closest.go region=closest-pair
func closest(p []Point) float64 {
    n := len(p)
    if n <= 3 {
        d := BruteClosest(p)
        slices.SortFunc(p, byY)
        return d
    }
    m := n / 2
    xm := p[m].X
    d := min(closest(p[:m]), closest(p[m:]))
    merged := make([]Point, 0, n)
    i, j := 0, m
    for i < m || j < n {
        if j == n || (i < m && p[i].Y <= p[j].Y) {
            merged = append(merged, p[i])
            i++
        } else {
            merged = append(merged, p[j])
            j++
        }
    }
    copy(p, merged)
    strip := merged[:0]
    for _, q := range p {
        if math.Abs(q.X-xm) < d {
            strip = append(strip, q)
        }
    }
    for i := range strip {
        // at most seven later points of the strip are closer than d in y
        for j := i + 1; j < len(strip) && strip[j].Y-strip[i].Y < d; j++ {
            d = min(d, Dist(strip[i], strip[j]))
        }
    }
    return d
}
```

::: theorem thm:dac-closest-pair (Closest pair in $O(n \log n)$) {lean="none: the proof needs the bound on the points in the strip, which this library has not stated yet"}
@alg:dac-closest-pair, after a sort by $x$, returns the smallest distance of $n \ge 2$ points in $O(n \log n)$ steps.
:::

::: proof
Correctness is by strong induction on $n$. For $n \le 3$, line 2 tests all pairs. Otherwise, let $p$ and $q$ be a closest pair, with $q$ after $p$ in the order by $y$. If both lie in one half, the call on that half finds their distance. Otherwise either $|p - q| \ge \delta$, and $\delta$ is already right, or $|p - q| < \delta$, and both points lie in the strip. Then $y(q) - y(p) \le |p - q|$, which stays less than the current $\delta$ until line 9 reaches the pair, since $\delta$ only falls to values at least $|p - q|$. So the loop of line 8 reaches $q$, and line 9 finds $|p - q|$.

For the cost, line 8 tests at most seven points $s_j$ for each $s_i$, by @prop:dac-strip. So lines 5 to 9 take $O(n)$ steps, and $T(n) = T(\lfloor n/2 \rfloor) + T(\lceil n/2 \rceil) + O(n)$. This is the recurrence of merge sort, so $T(n) = O(n \log n)$, and the first sort by $x$ takes $O(n \log n)$ steps too.
:::

The bound seven is loose. A finer count of the rectangle shows that fewer points need a test, but each constant gives $O(n)$ steps for the strip. The test in the Go package compares `ClosestPair` with the test of all pairs on 2,000 random points in each of 20 trials, and in half of them many points share an $x$.

::: check chk:dac-closest-pair
1. Why does the algorithm return the points sorted by $y$, and not sort the strip in each call?
2. The points are $(0, 0)$, $(1, 0)$, $(3, 0)$, $(3, 1)$. What are $x_m$, $\delta_L$, $\delta_R$ and the strip?
3. Can two points of the strip that lie on the same side of $x_m$ be closer than $\delta$?
:::
