---
title: Computing
---

On a grid of squares the flat norm of a curve is a finite problem. Let $h = \frac1N$ be the side of the squares. A chain $T$ gives a whole number $T_e$ to each edge $e$, and a chain $B$ gives a number $B_s$ to each square $s$. The price of $B$ is
$$ h \sum_e |T_e - (\partial B)_e| + h^2 \sum_s |B_s| , \qquad (\partial B)_e = B_{\text{left of } e} - B_{\text{right of } e} . $$ {#eq:curr-grid-price}
Outside the grid $B = 0$. The minimum over all $B$ is an upper bound for the flat norm of $T$. It can be larger than $\mathbf{F}(T)$, because curves on the grid cannot turn at other angles.

Whole numbers $B_s$ are enough. Let $B$ be real and $t \in [0, 1)$, and let $B^t_s$ be the largest whole number that is at most $B_s + t$. The mean of $B^t_s$ over $t$ is $B_s$. The two values of $B^t_s - B^t_{s'}$ lie on one side of each whole number, or on it. So the mean over $t$ of $|T_e - (\partial B^t)_e|$ is $|T_e - (\partial B)_e|$, and the same is true for $|B^t_s|$. So some $B^t$ has a price that is not larger than that of $B$.

A lower bound comes from a grid form. Let $w_e$ be numbers with $|w_e| \le N$ whose sum around each square, with signs, is at most $1$ in absolute value. Then $\sum_e T_e w_e$ is at most $N^2$ times the price of each $B$. This is @eq:curr-flat-bound on the grid. We read $w_e$ as a flow across $e$ from the left square to the right one.

::: algorithm alg:curr-flat-norm (Flat norm on a grid)
Input: whole numbers $T_e$ on the edges of a grid with squares of side $\frac1N$. Output: a chain $B$ of the smallest price, and a form $w$ that proves it.

1. Build a network. The nodes are the squares and one node for the outside. Each edge $e$ is an arc from its left to its right square, with flow between $-N$ and $N$ and the gain $T_e$ per unit. An arc from the outside to each square has flow between $-1$ and $1$ and the gain $0$. Start with the flow $0$.
2. Look for a cycle of arcs with room for more flow and with a positive total gain. If there is one, send as much flow around it as fits, and repeat this step.
3. If there is none, there are numbers $p$ at the nodes with $p(v) \ge p(u) + \text{gain}$ for each arc from $u$ to $v$ with room. Return $B_s = p(\text{outside}) - p(s)$ and the flow $w$.
:::

The gain grows by at least $1$ in each round and is bounded, so the algorithm stops. At the end let $c = T_e - (\partial B)_e = T_e + p(\text{left}) - p(\text{right})$. If $c > 0$, then the arc has no room, so $w_e = N$. If $c < 0$, then $w_e = -N$. In the same way the flow into $s$ is the sign of $B_s$ if $B_s \ne 0$. So the gain of $w$ is $N^2$ times the price of $B$. By the lower bound, both are optimal. Step 2 uses the method of Bellman and Ford:

```go file=examples/N20/currents/currents.go region=flat
// Improve looks for a cycle of arcs with room and with positive gain, and
// sends as much flow around it as fits. If there is no such cycle, it returns
// false and potentials p with p[v] >= p[u] + gain for each arc with room.
func Improve(a []Arc, nodes int) (p []int, found bool) {
    p = make([]int, nodes)
    last := make([]int, nodes) // the arc into the node, or its reverse
    for round := 0; ; round++ {
        changed := -1
        for k := range a {
            for _, d := range []int{1, -1} {
                u, v := a[k].From, a[k].To
                if d < 0 {
                    u, v = v, u
                }
                if d*a[k].Flow < a[k].Cap && p[u]+d*a[k].Gain > p[v] {
                    p[v], last[v], changed = p[u]+d*a[k].Gain, d*(k+1), v
                }
            }
        }
        if changed < 0 {
            return p, false
        }
        if round == nodes {
            push(a, last, changed)
            return nil, true
        }
    }
}
```

For $N = 8$ and two unit segments of @ex:curr-parallel at the distance $h$ the program finds these values.

| $h$ | $\frac18$ | $\frac14$ | $\frac38$ | $\frac12$ | $\frac58$ | $\frac34$ | $\frac78$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| minimum on the grid | $\frac38$ | $\frac34$ | $\frac98$ | $\frac32$ | $\frac{15}8$ | $2$ | $2$ |

These are the numbers $\min(3h, 2)$. The grid does not find the arcs. In @exr:curr-grid-loops you prove such a value by hand.

::: check chk:curr-computing
1. A grid has $N = 1$. Compute the smallest price for the boundary of one square, and give the form $w$ that proves it.
2. Why is the minimum on the grid not smaller than $\mathbf{F}(T)$?
3. In step 3, why is $B_s = 0$ for a square $s$ with a flow of $0$ from the outside?
:::
