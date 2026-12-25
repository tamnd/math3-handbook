---
title: Shortest paths and negative arcs
---

Now each arc $(u, v)$ has a weight $w(u, v)$, a real number that may be negative. A negative weight is a gain: a refund on a route, or an exchange of money that ends with more than it started. The weight of a walk is the sum of the weights of its arcs.

::: definition def:gra-shortest-weight (Shortest-path weight)
In a directed graph with weights, the **shortest-path weight** $\delta(u, v)$ is the infimum of the weights of the walks from $u$ to $v$. It is $\infty$ if $v$ is not reachable from $u$, and $-\infty$ if there are walks of arbitrarily small weight. A **negative cycle** is a cycle whose weight is negative. A walk from $u$ to $v$ of weight $\delta(u, v)$ is a shortest path.
:::

::: lean def:gra-shortest-weight
:::

A walk that passes through a vertex of a negative cycle can go round the cycle $k$ times, and its weight tends to $-\infty$ as $k$ grows. So $\delta(u, v) = -\infty$ when a walk from $u$ to $v$ meets a negative cycle. Otherwise $\delta(u, v)$ is the weight of a path. A walk that repeats a vertex contains a closed walk, which splits into cycles. These cycles meet the walk, so their weights are at least 0, and cutting out the closed walk does not raise the weight. There are finitely many paths, so the least weight is attained. In particular, a path that is shortest has at most $n - 1$ arcs.

A part of a shortest path is a shortest path. If $\delta(s, v)$ is finite and the path $s = v_0, \dots, v_k = v$ has the weight $\delta(s, v)$, then the part up to $v_i$ has the weight $\delta(s, v_i)$. A lighter walk to $v_i$, followed by the rest of the path, would be a lighter walk to $v$.

## Relaxation

The algorithms for one source $s$ keep an estimate $D(v)$ of $\delta(s, v)$ and a parent $P(v)$ for each vertex. They start with $D(s) = 0$, $D(v) = \infty$ for $v \ne s$, and no parents. Then they change the estimates only by one step.

::: definition def:gra-relax (Relaxation)
The **relaxation** of the arc $(u, v)$ is the step: if $D(u) + w(u, v) < D(v)$, set $D(v) = D(u) + w(u, v)$ and $P(v) = u$.
:::

::: lean def:gra-relax
:::

D1 relaxes edges in the same way in Dijkstra's algorithm (@alg:dijkstra, line 5). The algorithms differ only in the order of the relaxations.

::: proposition prop:gra-relaxation (Properties of relaxation) {lean="none: this library has only part 1, not part 2 on relaxing the arcs of a shortest path in order"}
Start with the estimates above and relax arcs in any order. Then:

1. each finite $D(v)$ is the weight of a walk from $s$ to $v$, so $D(v) \ge \delta(s, v)$ at all times, and once $D(v) = \delta(s, v)$ it does not change;
2. let no negative cycle be reachable from $s$, and let $s = v_0, v_1, \dots, v_k$ be a shortest path; if the arcs $(v_0, v_1), (v_1, v_2), \dots, (v_{k-1}, v_k)$ are relaxed in this order, perhaps with other relaxations between them, then $D(v_k) = \delta(s, v_k)$ afterwards.
:::

::: proof
For the first claim, use induction on the number of relaxations. At the start $D(s) = 0$ is the weight of the walk of length 0. A relaxation sets $D(v) = D(u) + w(u, v)$, the weight of a walk to $u$ followed by the arc $(u, v)$. An estimate only goes down, and it never goes below $\delta(s, v)$, so it stays at $\delta(s, v)$ once it gets there.

For the second claim, no negative cycle is reachable, so $\delta(s, s) = 0 = D(s)$, and $D(s)$ stays 0. After the relaxation of $(v_{i-1}, v_i)$, we have $D(v_i) \le D(v_{i-1}) + w(v_{i-1}, v_i)$. By induction on $i$, $D(v_{i-1}) = \delta(s, v_{i-1})$ at that time, and the part of the path up to $v_i$ is a shortest path. So $D(v_i) \le \delta(s, v_i)$, and the first claim gives equality, which then stays.
:::

Dijkstra's algorithm works on directed graphs with $w \ge 0$. The proof of @thm:dijkstra-correct holds word for word with arcs in place of edges. With a negative arc it fails.

::: pitfall pit:gra-dijkstra-negative (Dijkstra's algorithm with a negative arc)
Take the arcs $sa$ of weight 2, $sb$ of weight 3 and $ba$ of weight $-2$. Dijkstra's algorithm puts $s$ into $F$, then $a$ with $D(a) = 2$, then $b$. The arc $ba$ is not relaxed, since $a$ is in $F$ already. So $D(a) = 2$, but $\delta(s, a) = 1$. The rule "a vertex in $F$ is final" needs weights $w \ge 0$. Adding a constant $c$ to every weight does not help: a path with $k$ arcs gains $kc$, so paths with few arcs are favoured.
:::

## The Bellman-Ford algorithm

The **Bellman-Ford algorithm** relaxes every arc in each pass. A shortest path has at most $n - 1$ arcs, and pass $i$ relaxes its $i$-th arc, so $n - 1$ passes are enough when there is no negative cycle. A pass $n$ that still lowers an estimate shows a negative cycle.

::: algorithm alg:gra-bellman-ford (Bellman-Ford algorithm)
Input: a directed graph with weights and a vertex $s$.

1. set $D(s) = 0$, $D(v) = \infty$ for $v \ne s$, and no parents
2. for $\mathrm{pass} = 1, 2, \dots, n$:
3. $\quad$ for each vertex $u$ with $D(u) < \infty$, relax each arc $(u, v)$
4. $\quad$ if no estimate changed in this pass, return $D$ and $P$
5. report that a negative cycle is reachable from $s$
:::

```go file=examples/D12/graphs/shortest.go region=bellman-ford
func (g *Digraph) BellmanFord(s int) (dist, parent []int, ok bool) {
    n := g.N()
    dist, parent = make([]int, n), make([]int, n)
    for v := range n {
        dist[v], parent[v] = Inf, -1
    }
    dist[s] = 0
    for pass := 1; pass <= n; pass++ {
        changed := false
        for u := range n {
            if dist[u] == Inf {
                continue
            }
            for _, a := range g.Out[u] {
                if dist[u]+a.W < dist[a.To] { // relax the arc (u, a.To)
                    dist[a.To] = dist[u] + a.W
                    parent[a.To] = u
                    changed = true
                }
            }
        }
        if !changed {
            return dist, parent, true
        }
    }
    return dist, parent, false // pass n changed an estimate: a negative cycle
}
```

::: theorem thm:gra-bellman-ford (Bellman-Ford algorithm is correct) {lean="none: this library has relaxation, but not the passes of the Bellman-Ford algorithm"}
Let $G$ have $n$ vertices, $m$ arcs and weights, and let $s$ be a vertex. If no negative cycle is reachable from $s$, then @alg:gra-bellman-ford returns $D(v) = \delta(s, v)$ for every vertex $v$, and the parents give shortest paths. If a negative cycle is reachable from $s$, the algorithm reports it. It takes $O(n(n + m))$ steps.
:::

::: proof
A pass in which no estimate changes leaves all estimates as they are, so every later pass changes nothing too. Let no negative cycle be reachable. Each $v$ with $\delta(s, v) < \infty$ has a shortest path with at most $n - 1$ arcs. Pass $i$ relaxes all arcs, so it relaxes the $i$-th arc of this path after the earlier ones. By @prop:gra-relaxation, $D(v) = \delta(s, v)$ after pass $n - 1$. The vertices that $s$ does not reach keep $D(v) = \infty = \delta(s, v)$. So pass $n$ changes nothing, and the algorithm returns at the latest in pass $n$. At that time $D(v) = \delta(s, v)$, whether it returned early or not. For $v \ne s$ with $D(v)$ finite, the last relaxation that changed $D(v)$ gives $D(v) = D(P(v)) + w(P(v), v)$, so the parents trace a shortest path back to $s$.

Now let the cycle $v_0, v_1, \dots, v_k = v_0$ have negative weight and be reachable from $s$. Suppose that some pass changes nothing. Then $D(v) \le D(u) + w(u, v)$ for every arc with $D(u) < \infty$. Since $D(s) = 0$, all vertices that $s$ reaches then have finite estimates, the vertices of the cycle among them. Add the inequalities $D(v_i) \le D(v_{i-1}) + w(v_{i-1}, v_i)$ for $i = 1, \dots, k$. The sums of $D$ on both sides are equal, so $0 \le w(v_0, \dots, v_k) < 0$, a contradiction. So every pass changes an estimate, and line 5 reports the cycle. Each pass reads all lists in $O(n + m)$ steps, and there are at most $n$ passes.
:::

@fig:gra-bellman-ford shows a run with the vertices in the order $s, a, b, c, d$. Pass 1 already uses the negative arc $ba$, and pass 3 changes nothing. The cycle $b, a, c, d, b$ has the weight $-3 + 3 - 1 + 2 = 1$, so there is no negative cycle.

::: figure fig:gra-bellman-ford {fig=d12-gra-bellman-ford width=0.95}
Left: a graph with the source $s$ and the negative arc $ba$ of weight $-3$. Right: the estimates $D$ after each pass, when the passes relax the lists of $s, a, b, c, d$ in this order. The changed entries are shaded. Pass 3 changes nothing, and the last column is $\delta(s, \cdot)$. The arcs of the shortest-path tree are in the accent colour.
:::

The order of the arcs within a pass matters for speed, not for correctness. In an acyclic graph, the arcs in a topological order of their tails need only one pass: this is @alg:gra-dag-paths, in $O(n + m)$ steps. The method `BellmanFord` returns early, so on many graphs it needs far fewer than $n$ passes.

::: check chk:gra-bellman-ford
1. Run @alg:gra-bellman-ford on the arcs $sa$ of weight 2, $sb$ of weight 3 and $ba$ of weight $-2$. How many passes does it make?
2. Run it on the arcs $ab$ of weight 1 and $ba$ of weight $-2$, with the source $a$. What does it report, and after which pass?
3. Why does a vertex that $s$ does not reach never take part in a relaxation?
:::
