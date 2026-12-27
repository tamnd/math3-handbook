---
title: The cheapest cycle for each step
---

A machine runs in steps. Its states are the vertices of a digraph, each step is an arc, and the cost of the arc is paid at that step. The machine runs for years. What does a step cost in the long run, if we choose the steps well? A long walk must go around cycles. So the question is which cycle is the cheapest *for each step*. @fig:spst-karp shows an example that we work out by hand.

::: figure fig:spst-karp {fig=c7-spst-karp width=0.95}
The formula of Karp on a small digraph. Left: the arcs with their costs. The two arcs of the best cycle are thick. Right: the row $k$ has the smallest cost $d_k(v)$ of a walk with exactly $k$ arcs from $s$ to $v$, and $\infty$ means that there is no such walk. The last row has the largest quotient for each vertex except $s$, which no walk with 5 arcs reaches. The smallest of these numbers is $3/2$.
:::

## A table of walks

Take the digraph on the left of the figure. The arcs from $s$ are $s \to a$ of cost 1 and $s \to c$ of cost 4. The others are $a \to b$ of cost 2, $b \to c$ of cost 1, $c \to a$ of cost 2, $c \to d$ of cost 1 and $d \to c$ of cost 2. There are two cycles. The cycle $a, b, c$ costs 5 and has 3 arcs, so its mean is $5/3$. The cycle $c, d$ costs 3 and has 2 arcs, so its mean is $3/2$. The second cycle is better.

::: definition def:spst-mean-cycle (Smallest mean)
Let $D$ be a digraph with real costs $c$. The *mean* of a cycle $C$ with $\lvert C \rvert$ arcs is $c(C) / \lvert C \rvert$. If $D$ has a cycle, then $\mu^*$ is the smallest mean of a cycle. A cycle with the mean $\mu^*$ is a **minimum mean cycle**.
:::

A digraph can have a huge number of cycles. But there is a certificate. Lower the cost of each arc by a number $\mu$. A cycle $C$ then has the cost $c(C) - \mu \lvert C \rvert$, and this is negative exactly if its mean is smaller than $\mu$. By @sec:spst-potentials we get
$$ \mu^* = \max \{ \mu : \text{the costs } c - \mu \text{ have a feasible potential} \} . $$ {#eq:spst-mean-dual}
For $\mu = 3/2$ in the example, the potential $\pi(s) = 0$, $\pi(a) = -\tfrac12$, $\pi(b) = 0$, $\pi(c) = -\tfrac12$, $\pi(d) = -1$ is feasible for the costs $c - \tfrac32$. This proves that no cycle has a mean below $\tfrac32$. The right side is a linear program with the unknowns $\mu$ and $\pi(v)$.

Binary search for $\mu$ would work, with one run of Bellman and Ford for each value. Karp found a formula that needs only one table [@karp1978]. For $k \ge 0$ let $d_k(v)$ be the smallest cost of a walk with *exactly* $k$ arcs from $s$ to $v$, and $\infty$ if there is none. The rows of the table come from
$$ d_0(s) = 0, \quad d_0(v) = \infty \ (v \ne s), \quad d_k(w) = \min_{a = (v, w)} \bigl( d_{k-1}(v) + c(a) \bigr) . $$ {#eq:spst-karp-rows}

::: theorem thm:spst-karp (Karp) {lean="none: Mathlib has no minimum mean cycle; checked by the Go tests"}
Let $D$ have $n$ vertices and $m$ arcs, let all vertices be reachable from $s$, and let $D$ have a cycle. Then
$$ \mu^* = \min_{v : \, d_n(v) < \infty} \ \max_{0 \le k < n, \ d_k(v) < \infty} \ \frac{d_n(v) - d_k(v)}{n - k} . $$ {#eq:spst-karp}
Let the minimum be attained at $v$, and let $W$ be a walk with $n$ arcs and the cost $d_n(v)$ from $s$ to $v$. Then $W$ contains a cycle, and *each* cycle on $W$, a part of $W$ that closes without another repeated vertex, has the mean $\mu^*$. The table and the minimum take $O(nm)$ steps.
:::

::: proof
Replace $c$ by $c - \mu^*$. Then $d_k(v)$ falls by $k \mu^*$, so each quotient falls by $\mu^*$, and the means of the cycles fall by $\mu^*$ too. So we may assume $\mu^* = 0$. Now there is no negative cycle, and some cycle $C$ has the cost 0. We write $M(v)$ for the maximum in @eq:spst-karp.

*$M(v) \ge 0$ for each $v$ with $d_n(v) < \infty$.* Since there is no negative cycle, some shortest path from $s$ to $v$ has no repeated vertex. It has $k \le n - 1$ arcs, so $d_k(v) = \delta(s, v)$. A walk with $n$ arcs is not cheaper, so $d_n(v) - d_k(v) \ge 0$.

*$M(v) = 0$ for some $v$.* Let $u$ be a vertex on $C$. Go from $s$ to $u$ on a shortest path, and then around $C$ again and again. Each part of this infinite walk is a shortest path from $s$ to the vertex where it ends. For suppose that the part up to $x$ on $C$ costs more than $\delta(s, x)$. Then a cheapest walk to $x$, continued on $C$ to the next visit of $u$, is cheaper than the part up to there. But that part costs $\delta(s, u) + 0$, a contradiction. Before $u$ the walk is a shortest path, and parts of it from $s$ are shortest too. Let $v$ be the vertex after $n$ arcs. Then $d_n(v) = \delta(s, v)$. All $d_k(v)$ are at least $\delta(s, v)$, so $M(v) \le 0$.

*The cycle.* Let $M(v) = 0$, and let $W$ be a walk with $n$ arcs and the cost $d_n(v)$. By $M(v) \le 0$ we have $d_n(v) \le d_k(v)$ for each $k \le n - 1$, and one of these numbers is $\delta(s, v)$. So $W$ costs $\delta(s, v)$. It visits $n + 1$ vertices with repetitions, so it contains a cycle. Remove a cycle $C'$ from $W$. The rest is a walk from $s$ to $v$ and costs at least $\delta(s, v)$. So $c(C') \le 0$, and hence $c(C') = 0$.

*The time.* Each row of the table looks at each arc once. There are $n$ rows after the first one. The quotients take $O(n^2)$ steps, and $n - 1 \le m$ since all vertices are reachable.
:::

In the example $n = 5$, and row 5 has finite entries at $a$, $b$, $c$ and $d$. For $c$ we have $d_5(c) = 7$, and the earlier finite entries are $d_1 = 4$, $d_3 = 4$, $d_4 = 9$. The quotients are
$$ \frac{7 - 4}{5 - 1} = \frac34, \quad \frac{7 - 4}{5 - 3} = \frac32, \quad \frac{7 - 9}{5 - 4} = -2 . $$
The largest is $3/2$. The other vertices have 5, $5/3$ and 5. The minimum is $3/2$ at $c$. The walk with 5 arcs and cost 7 is $s, a, b, c, d, c$, and it contains the cycle $c, d$.

::: pitfall pit:spst-karp-infinite (Entries that are not there)
The maximum runs over finite entries $d_k(v)$ only, and the minimum over the vertices with a finite $d_n(v)$. If a program stores a large number for $\infty$, then one quotient can become a large negative or a large positive number, and the answer is wrong. If $d_n(v) = \infty$ for each $v$, then no walk has $n$ arcs, and the digraph has no cycle.
:::

What if not every vertex is reachable from one vertex? Then add a new vertex $q$ and an arc of cost 0 from $q$ to each vertex. This creates no cycle. In the new digraph, with $n + 1$ vertices, the walks from $q$ with $k + 1$ arcs are the walks of $D$ with $k$ arcs that start anywhere. For $v \ne q$ we have $d_0(v) = \infty$ in the new table. So @eq:spst-karp holds again for $D$, with $d_0(v) = 0$ for *each* vertex $v$. The program does it in this way, and it compares the quotients without fractions.

```go file=examples/C7/paths/karp.go region=karp
end, num, den := -1, 0, 1 // the best quotient so far is num/den, at the vertex end
for v := range n {
    if cost[n][v] == None {
        continue
    }
    p, q := cost[n][v]-cost[0][v], n // the largest quotient at v, over k from 0 to n−1
    for k := 1; k < n; k++ {
        if cost[k][v] != None && (cost[n][v]-cost[k][v])*q > p*(n-k) {
            p, q = cost[n][v]-cost[k][v], n-k
        }
    }
    if end < 0 || p*den < num*q {
        end, num, den = v, p, q
    }
}
```

::: check chk:spst-mean-cycle
1. In the example the arc $c \to d$ costs 2 instead of 1. What is $\mu^*$ now?
2. Replace each edge of a graph by two arcs with the cost of the edge. What is $\mu^*$?
3. How do you find a cycle with the *largest* mean?
:::
