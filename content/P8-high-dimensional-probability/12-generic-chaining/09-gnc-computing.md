---
title: Computing
---

The exact value of $\gamma_2$ needs a search over all admissible sequences. An upper bound needs only one good sequence. The following method is greedy, like @alg:chn-dudley, but it does not ask for the point that is farthest away. It asks for the point whose sum is largest so far.

::: algorithm alg:gnc-partition (Greedy sequence of partitions)
1. given points $t_1, \ldots, t_V$ with a distance $d$
2. let $c_1$ be a point with the least largest distance from the others, and $T_0 = \{c_1\}$
3. set $c(t) = c_1$ and $s(t) = d(t, c_1)$ for each point $t$
4. for $m = 1, 2, \ldots$ while some $d(t, c(t)) > 0$ do
5. | set $T_m = T_{m-1}$
6. | while $\lvert T_m \rvert < 2^{2^m}$ and some $d(t, c(t)) > 0$ do
7. | | let $q$ be a point with $d(q, c(q)) > 0$ and with the largest value of $s(q) + 2^{m/2} d(q, c(q))$
8. | | for each $t$ with $c(t) = c(q)$ and $d(t, q) < d(t, c(t))$, set $c(t) = q$
9. | | add $q$ to $T_m$
10. | add $2^{m/2} d(t, c(t))$ to $s(t)$ for each $t$
11. return $Q = \max_t s(t)$
:::

The points with the same centre $c(t)$ form a part, and step 8 cuts one part into two. So the parts of each level are cut by the next level. The sets $T_m$ are an admissible sequence and $d(t, T_m) \le d(t, c(t))$. Hence
$$ \gamma_2(T, d) \le Q , \qquad w(T) \le 5 \, Q $$ {#eq:gnc-computing}
for $T \subset \mathbb{R}^n$ with $V$ points. We claim no lower bound: nothing in the method guarantees that $Q$ is at most a constant times $\gamma_2(T, d)$. The method of Section 12.4 has this guarantee, but it needs the values $F(H)$ for many subsets $H$. Each new centre costs $V$ distances, so the cost is about $V^2$. The program has steps 6 to 10 in one function.

```go file=examples/P8/generic/generic.go region=level

// Level cuts parts until the partition has size parts or all distances from
// the centres are 0. Then it adds weight times the distance to each sum.
func (p *Cut) Level(size int, weight float64) {
    for len(p.centres) < size {
        c, most := -1, 0.0
        for t, d := range p.away {
            if v := p.sum[t] + weight*d; d > 0 && v > most {
                c, most = t, v
            }
        }
        if c < 0 {
            break
        }
        old := p.part[c]
        for t := range p.part {
            if d := p.dist(t, c); p.part[t] == old && d < p.away[t] {
                p.part[t], p.away[t] = c, d
            }
        }
        p.centres = append(p.centres, c)
    }
    for t, d := range p.away {
        p.sum[t] += weight * d
    }
}
```

For the points of Section 12.1 the method finds exactly the sets $T_m$ of @ex:gnc-first-points. The first table has the two sums of that section for these sets.

| $n$ | $\sup_t \sum_m 2^{m/2} d(t, T_m)$ | $\sum_m \sup_t 2^{m/2} d(t, T_m)$ |
|---|---|---|
| $10$ | $2.05$ | $2.34$ |
| $1{,}000$ | $3.83$ | $4.85$ |
| $100{,}000$ | $4.53$ | $6.19$ |

The first column stays below $5.8$ for all $n$. The second column has no bound, but it grows only like $\log \log n$. A computer does not see this divergence.

The second table has the $200$ Gaussian points in $\mathbb{R}^n$ of Section 10.9 and the first $200$ points of Section 12.1. The means are from $10{,}000$ samples, and for the last row from an integral.

| Set | Entropy sum of @alg:chn-dudley | $Q$ of @alg:gnc-partition | $w(T)$ |
|---|---|---|---|
| Gaussian points, $n = 2$ | $5.58$ | $6.91$ | $3.38$ |
| Gaussian points, $n = 5$ | $8.53$ | $13.21$ | $5.64$ |
| Gaussian points, $n = 20$ | $18.15$ | $28.37$ | $12.46$ |
| Section 12.1, $200$ points | $2.20$ | $2.87$ | $1.32$ |

For these small sets the entropy sum with its constant $4 \sqrt2$ gives bounds that are as good as $5Q$ or better. The value of $\gamma_2$ is in the theory: it has the right order for every set. For the $50$ random sets of @exr:gnc-computing the ratio $Q/w(T)$ is between $1.2$ and $2.3$.

::: check chk:gnc-computing
1. Run @alg:gnc-partition by hand for the points $0, 1, 3$ on the line.
2. Two of the points can have the distance $0$. Why does the method stop in this case too?
3. Why is $Q \ge \frac12 \Delta(T)$?
:::
