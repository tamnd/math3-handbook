---
title: All pairs
---

A table of distances between all pairs of towns, or of all reachability relations of a program, asks for $\delta(u, v)$ for all $n^2$ pairs. The Bellman-Ford algorithm from each vertex takes $O(n^2(n + m))$ steps, which is $O(n^4)$ for a dense graph. This section gives two better ways.

## The Floyd-Warshall algorithm

Number the vertices $1, \dots, n$. The inner vertices of a path are its vertices other than the two ends. Let $D^{(k)}(i, j)$ be the least weight of a path from $i$ to $j$ whose inner vertices all lie in $\{1, \dots, k\}$. For $k = 0$ there are no inner vertices, so $D^{(0)}(i, j)$ is $0$ for $i = j$, $w(i, j)$ for an arc, and $\infty$ otherwise. A best path with inner vertices in $\{1, \dots, k\}$ either avoids $k$, or passes once through $k$ and splits there into two paths with inner vertices in $\{1, \dots, k - 1\}$. So
$$
D^{(k)}(i, j) = \min\bigl(D^{(k-1)}(i, j), \; D^{(k-1)}(i, k) + D^{(k-1)}(k, j)\bigr),
$$
when there is no negative cycle. With $k = n$ all vertices are allowed, and $D^{(n)}(i, j) = \delta(i, j)$. The **Floyd-Warshall algorithm** computes the tables $D^{(1)}, \dots, D^{(n)}$ in one table that it updates in place.

::: algorithm alg:gra-floyd-warshall (Floyd-Warshall algorithm)
Input: a directed graph on the vertices $1, \dots, n$ with weights.

1. set $D(i, i) = 0$, $D(i, j) = w(i, j)$ for each arc $(i, j)$, and $D(i, j) = \infty$ for the other pairs
2. for $k = 1, \dots, n$:
3. $\quad$ for each pair $i, j$: if $D(i, k) + D(k, j) < D(i, j)$, set $D(i, j) = D(i, k) + D(k, j)$
4. if some $D(i, i) < 0$, report a negative cycle; otherwise return $D$
:::

```go file=examples/D12/graphs/shortest.go region=floyd-warshall
func (g *Digraph) FloydWarshall() ([][]int, bool) {
    n := g.N()
    d := make([][]int, n)
    for i := range n {
        d[i] = make([]int, n)
        for j := range n {
            d[i][j] = Inf
        }
        d[i][i] = 0
        for _, a := range g.Out[i] {
            d[i][a.To] = min(d[i][a.To], a.W)
        }
    }
    for k := range n { // now allow k as an inner vertex
        for i := range n {
            for j := range n {
                if d[i][k] < Inf && d[k][j] < Inf && d[i][k]+d[k][j] < d[i][j] {
                    d[i][j] = d[i][k] + d[k][j]
                }
            }
        }
    }
    for i := range n {
        if d[i][i] < 0 {
            return d, false
        }
    }
    return d, true
}
```

::: theorem thm:gra-floyd-warshall (Floyd-Warshall algorithm is correct) {lean="none: this library has not stated the Floyd-Warshall algorithm yet"}
@alg:gra-floyd-warshall takes $O(n^3)$ steps. If the graph has no negative cycle, it returns $D(i, j) = \delta(i, j)$ for all pairs. If the graph has a negative cycle, then some $D(i, i) < 0$ at the end, and the algorithm reports it.
:::

::: proof
Each finite entry is always the weight of a walk from $i$ to $j$. This holds at the start, and line 3 joins a walk from $i$ to $k$ and a walk from $k$ to $j$. The entries only go down.

We show by induction on $k$: after round $k$, $D(x, y) \le w(Q)$ for every path or cycle $Q$ from $x$ to $y$ whose inner vertices lie in $\{1, \dots, k\}$. For $k = 0$, such a $Q$ is a single vertex or a single arc, and line 1 covers it. Let $k \ge 1$. If $k$ is not an inner vertex of $Q$, the claim held after round $k - 1$, and entries only go down. Otherwise $Q$ passes once through $k$ and splits there into a path $Q_1$ from $x$ to $k$ and a path $Q_2$ from $k$ to $y$, with inner vertices in $\{1, \dots, k - 1\}$. When round $k$ treats the pair $x, y$, we have $D(x, k) \le w(Q_1)$ and $D(k, y) \le w(Q_2)$, so after line 3, $D(x, y) \le w(Q_1) + w(Q_2) = w(Q)$.

Let there be no negative cycle. If $\delta(i, j)$ is finite, it is the weight of a path, so $D(i, j) \le \delta(i, j)$ at the end. Each entry is the weight of a walk, so $D(i, j) \ge \delta(i, j)$, and they are equal. If $j$ is not reachable from $i$, then $D(i, j)$ stays $\infty$. Every $D(i, i)$ is the weight of a closed walk, which is at least 0, so no cycle is reported. Now let $C$ be a negative cycle, let $k$ be its largest vertex, and let $i$ be another vertex of $C$. Read $C$ as a cycle from $i$ to $i$ with inner vertices in $\{1, \dots, k\}$. After round $k$, $D(i, i) \le w(C) < 0$. Three nested loops of $n$ rounds give $O(n^3)$ steps.
:::

@fig:gra-floyd-warshall shows the five tables of a graph with four vertices and the negative arc $13$ of weight $-2$. In round 3 the path $1, 3, 2$ of weight $1$ replaces the arc $12$ of weight 6, and in round 4 the vertex 2 reaches 1 and 3 through 4.

::: figure fig:gra-floyd-warshall {fig=d12-gra-floyd-warshall width=0.95}
The graph with the arcs $12, 13, 23, 24, 32, 41$ of weights $6, -2, 5, 2, 3, 0$, and the tables $D^{(0)}, \dots, D^{(4)}$ of the Floyd-Warshall algorithm. Round $k$ may use the vertex $k$ inside paths. The entries that round $k$ lowers are shaded. The table $D^{(4)}$ holds all $\delta(i, j)$, and its diagonal is 0.
:::

The same loops answer reachability. The **transitive closure of a graph** $G$ is the directed graph $G^*$ on the same vertices with the arc $(i, j)$ whenever $j$ is reachable from $i$, including $i = j$. Warshall's algorithm [@warshall1962] runs the loops of @alg:gra-floyd-warshall with the logical values true and false. It starts with $T(i, j)$ true when $i = j$ or $(i, j)$ is an arc, and line 3 becomes $T(i, j) = T(i, j) \lor (T(i, k) \land T(k, j))$. It takes $O(n^3)$ steps, or $O(n^3 / \ell)$ when each row is a vector of bits in words of $\ell$ bits. The method `Closure` of the Go package does this, and its test compares it with breadth-first search.

## Johnson's reweighting

For a graph with few arcs, $n$ runs of Dijkstra's algorithm with a heap take $O(n m \log n)$ steps, much less than $n^3$ when $m$ is near $n$. But Dijkstra's algorithm needs weights $w \ge 0$. **Johnson's reweighting** [@johnson1977] makes all weights nonnegative without changing the shortest paths.

::: proposition prop:gra-johnson (Reweighting)
Let $h$ be any function from the vertices to the real numbers, and put $w_h(u, v) = w(u, v) + h(u) - h(v)$. Then each walk $p$ from $u$ to $v$ has $w_h(p) = w(p) + h(u) - h(v)$. So the two weights have the same shortest paths and the same negative cycles. Now add a new vertex $q$ with an arc of weight 0 to each vertex, and let $h(v) = \delta(q, v)$. If $G$ has no negative cycle, then $w_h(u, v) \ge 0$ for every arc.
:::

::: proof
In the sum of $w_h$ along $p = (u = v_0, \dots, v_k = v)$, each inner $h(v_i)$ appears once with $+$ and once with $-$. Only $h(v_0) - h(v_k)$ is left. All walks from $u$ to $v$ change by the same amount, so their order by weight does not change, and a closed walk keeps its weight. The new vertex has no arcs into it, so it lies on no cycle, and $h(v)$ is finite: $q$ reaches every vertex. A shortest walk to $u$ followed by the arc $(u, v)$ is a walk to $v$, so $\delta(q, v) \le \delta(q, u) + w(u, v)$. This is $w_h(u, v) \ge 0$.
:::

::: lean prop:gra-johnson
:::

::: algorithm alg:gra-johnson (Johnson's algorithm)
Input: a directed graph with weights.

1. add a vertex $q$ and the arcs $(q, v)$ of weight 0, and run @alg:gra-bellman-ford from $q$; if it reports a negative cycle, report it and stop
2. set $h(v) = \delta(q, v)$ and $w_h(u, v) = w(u, v) + h(u) - h(v)$ for each arc of $G$
3. for each vertex $u$: run Dijkstra's algorithm from $u$ with the weights $w_h$, and set $\delta(u, v) = D(v) - h(u) + h(v)$
:::

```go file=examples/D12/graphs/shortest.go region=johnson
func (g *Digraph) Johnson() ([][]int, bool) {
    n := g.N()
    q := New(n + 1) // g with a new vertex n and the arcs (n, v) of weight 0
    for u := range n {
        q.Out[u] = g.Out[u]
        q.AddArc(n, u, 0)
    }
    h, _, ok := q.BellmanFord(n)
    if !ok {
        return nil, false
    }
    r := New(n) // the same arcs with the weights w(u, v) + h(u) - h(v) >= 0
    for u := range n {
        for _, a := range g.Out[u] {
            r.AddArc(u, a.To, a.W+h[u]-h[a.To])
        }
    }
    d := make([][]int, n)
    for u := range n {
        d[u] = r.Dijkstra(u)
        for v := range n {
            if d[u][v] < Inf {
                d[u][v] += h[v] - h[u] // undo the reweighting
            }
        }
    }
    return d, true
}
```

Line 1 takes $O(n(n + m))$ steps and line 3 takes $n$ runs of $O((n + m) \log n)$ steps with the heap of @prop:dst-heap-ops. In total, Johnson's algorithm takes $O(n(n + m) \log n)$ steps. A Fibonacci heap [@fredman1987] brings this down to $O(n^2 \log n + nm)$. The test of the Go package checks on random graphs, some with negative cycles, that Bellman-Ford from each vertex, Floyd-Warshall and Johnson give the same tables and the same verdicts.

::: check chk:gra-all-pairs
1. In @fig:gra-floyd-warshall, which path gives $\delta(2, 1) = 2$?
2. Compute $h$ and $w_h$ for the arcs $ab$ of weight $-1$, $bc$ of weight $-2$, $ac$ of weight 4.
3. When is $n$ times Dijkstra faster than Floyd-Warshall?
:::
