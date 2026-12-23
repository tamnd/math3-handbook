---
title: Computing the entropy sum
---

For a finite set of $V$ points the exact covering numbers are hard to find, because there are many possible sets of centres. A greedy choice gives good nets for all radii in one run: always add the point that is farthest from the points before it.

::: algorithm alg:chn-dudley (Entropy sum by greedy nets)
1. given points $t_1, \ldots, t_V$ with a distance $d$
2. set $j = 1$, $c_1 = t_1$, $Q = 0$ and $\rho_1 = \max_i d(t_i, c_1)$
3. while $\rho_j > 0$ do
4. | let $c_{j+1}$ be a point $t_i$ with the largest distance from the set $\{c_1, \ldots, c_j\}$
5. | set $\rho_{j+1} = \max_i \min_{l \le j+1} d(t_i, c_l)$
6. | add $(\rho_j - \rho_{j+1}) \sqrt{\log(j+1)}$ to $Q$, and add $1$ to $j$
7. return $Q$
:::

::: proposition prop:chn-greedy (Greedy nets are good at each radius) {lean="none: Mathlib has no greedy nets"}
Let $T = \{t_1, \ldots, t_V\}$. Let $G(\varepsilon)$ be the least $j$ with $\rho_j < \varepsilon$. Then $N(T, d, \varepsilon) \le G(\varepsilon) \le N(T, d, \varepsilon/2)$. So $Q = \int_0^\infty \sqrt{\log G(\varepsilon)} \, d\varepsilon$ satisfies $I \le Q \le 2I$ with the entropy integral $I$ of $T$.
:::

::: proof
The first $j = G(\varepsilon)$ centres form a net of radius $\varepsilon$, because $\rho_j < \varepsilon$. For $j \ge 2$ each centre $c_i$ with $i \le j$ had a distance of $\rho_{i-1} \ge \rho_{j-1} \ge \varepsilon$ from the centres before it. So $G(\varepsilon) \le P(T, d, \varepsilon) \le N(T, d, \varepsilon/2)$ by @prop:rmn-packing. The integral of $\sqrt{\log N(T, d, \varepsilon/2)}$ is $2I$. For $\rho_{j+1} < \varepsilon \le \rho_j$ we have $G(\varepsilon) = j + 1$, and this gives the formula for $Q$.
:::

For $X_t = \langle g, t \rangle$ it follows that $w(T) \le 4 \sqrt2 \, I \le 4 \sqrt 2 \, Q$. The distances from the set of centres are kept in a list, so the cost is at most about $V^2$ distances.

```go file=examples/P8/chaining/chaining.go region=nets

// Nets lists the points in the greedy order, which starts at points[0] and
// then always takes a point with the largest distance from the points before
// it. The number radii[j] is the largest distance of a point from the first
// j+1 points of the order, and the last radius is 0.
func Nets(points [][]float64) (order []int, radii []float64) {
    near := make([]float64, len(points))
    for i := range near {
        near[i] = math.Inf(1)
    }
    next := 0
    for {
        order = append(order, next)
        near[next] = 0
        c := points[next]
        for i, p := range points {
            near[i] = min(near[i], Dist(p, c))
            if near[i] > near[next] {
                next = i
            }
        }
        radii = append(radii, near[next])
        if near[next] == 0 {
            return order, radii
        }
    }
}

// EntropySum returns the integral of sqrt(log G(e)) over e > 0, where G(e) is
// the least number of points in the greedy order that form an e-net.
func EntropySum(radii []float64) float64 {
    s := 0.0
    for j := 1; j < len(radii); j++ {
        s += (radii[j-1] - radii[j]) * math.Sqrt(math.Log(float64(j+1)))
    }
    return s
}

```

@alg:gcp-width estimates the width of the same set from samples. The table has one run with $200$ standard Gaussian points in $\mathbb{R}^n$ and $10{,}000$ samples of $g$ for each $n$.

| $n$ | Entropy sum $Q$ | Bound $4 \sqrt 2 \, Q$ | Estimate of $w(T)$ |
|---|---|---|---|
| $2$ | $5.58$ | $31.6$ | $3.38$ |
| $5$ | $8.53$ | $48.2$ | $5.64$ |
| $20$ | $18.15$ | $102.7$ | $12.46$ |

In all three cases $w(T)$ is between $Q/2$ and $Q$, although the theorem allows a factor of $5.7$. For such sets the sum without its constant is a good first estimate.

::: check chk:chn-computing
1. Run @alg:chn-dudley by hand for the points $0, 1, 3$ on the line, with $c_1 = 0$.
2. How does $Q$ change if all points are multiplied by $2$? And how does $w(T)$ change?
:::
