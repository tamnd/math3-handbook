---
title: The Edmonds-Karp algorithm
---

The bound of @prop:flw-ford-fulkerson-integer grows with the value of the flow, and a poor choice of paths can meet it. In @fig:flw-slow the maximum flow $2C$ needs two augmentations, along $s, a, t$ and $s, b, t$. The paths $s, a, b, t$ and $s, b, a, t$ have residual capacity 1 in turn, since the second cancels the unit on $ab$. Taking them in turn needs $2C$ augmentations.

::: figure fig:flw-slow {fig=d12-flw-slow width=0.95}
A network where a poor choice of paths is slow. The arcs $sa$, $sb$, $at$ and $bt$ have capacity $C$, and $ab$ has capacity 1. Left: the path $s, a, b, t$. Right: the path $s, b, a, t$, which runs back along $ab$. Each adds 1 to the value, so taking them in turn needs $2C$ augmentations.
:::

For $C = 10^9$, written with 30 bits, the method makes two billion augmentations. So the running time of the Ford-Fulkerson method is not bounded by a polynomial in the size of the input. J. Edmonds and R. M. Karp proposed two rules that fix this [@edmonds1972]. The first rule takes a path with the largest residual capacity, and @exr:flw-edmonds-karp-paper treats it. The second rule is the subject of this section.

## Shortest augmenting paths

The **Edmonds-Karp algorithm** is the Ford-Fulkerson method in which each augmenting path has the fewest arcs. Breadth-first search finds such a path (@alg:bfs, @thm:bfs-distance).

::: algorithm alg:flw-edmonds-karp (The Edmonds-Karp algorithm)
Input: a flow network $N$ with the source $s$ and the sink $t$.

1. set $f(u, v) = 0$ for all pairs
2. loop:
3. $\quad$ run breadth-first search from $s$ in $N_f$, and record for each vertex reached the arc that reached it
4. $\quad$ if $t$ was not reached, return $f$
5. $\quad$ follow the recorded arcs back from $t$ to $s$; this gives a shortest path $P$ from $s$ to $t$
6. $\quad$ augment $f$ along $P$ by its residual capacity $\delta$
:::

The Go function `ShortestAugment` does one pass of the loop. The search stops as soon as it reaches `t`. The array `parent` holds the arc that first reached each vertex, and two walks back from `t` find $\delta$ and push it.

```go file=examples/D12/flow/edmondskarp.go region=edmonds-karp
parent := make([]int, g.N()) // the arc by which the search first reached each vertex
for i := range parent {
    parent[i] = -1
}
reached := make([]bool, g.N())
reached[s] = true
queue := []int{s}
for len(queue) > 0 && !reached[t] { // breadth-first search in the residual network
    u := queue[0]
    queue = queue[1:]
    for _, i := range g.Out[u] {
        if a := g.Arcs[i]; a.Cap > a.Flow && !reached[a.To] {
            reached[a.To] = true
            parent[a.To] = i
            queue = append(queue, a.To)
        }
    }
}
if !reached[t] {
    return 0
}
d := math.MaxInt // the residual capacity of the path
for v := t; v != s; v = g.Arcs[parent[v]].From {
    d = min(d, g.residual(parent[v]))
}
for v := t; v != s; v = g.Arcs[parent[v]].From {
    g.push(parent[v], d)
}
return d
```

On the network of @fig:flw-slow the algorithm takes the paths $s, a, t$ and $s, b, t$, of two arcs each, and stops after two augmentations. The test `TestSlowNetwork` checks this for $C = 1000$.

## The distances never decrease

Let $d_f(v)$ be the distance from $s$ to $v$ in $N_f$, the least number of arcs of a path, with $d_f(v) = \infty$ if $s$ does not reach $v$. The analysis rests on one lemma.

::: lemma lem:flw-distances (Distances never decrease) {lean="none: the statement uses the shortest augmenting paths of the Edmonds-Karp algorithm, which this library has not stated yet"}
Let $f'$ be the flow after one augmentation of @alg:flw-edmonds-karp, from the flow $f$. Then $d_{f'}(v) \ge d_f(v)$ for each vertex $v$.
:::

::: proof
Suppose not. Among the vertices $v$ with $d_{f'}(v) < d_f(v)$, choose one with the least $d_{f'}(v)$. Then $v \ne s$, since $d_{f'}(s) = d_f(s) = 0$. Let $u$ be the vertex before $v$ on a shortest path from $s$ to $v$ in $N_{f'}$. Then $d_{f'}(u) = d_{f'}(v) - 1$, and by the choice of $v$, $d_{f'}(u) \ge d_f(u)$. There are two cases.

If $(u, v)$ is an arc of $N_f$, then $d_f(v) \le d_f(u) + 1 \le d_{f'}(u) + 1 = d_{f'}(v)$. This contradicts the choice of $v$.

If $(u, v)$ is not an arc of $N_f$, then $c_f(u, v) = 0 < c_{f'}(u, v)$. By @prop:flw-augment, the residual capacity of $(u, v)$ grows only when $(v, u)$ lies on the augmenting path. That path is a shortest path in $N_f$, so $d_f(u) = d_f(v) + 1$. Then $d_f(v) = d_f(u) - 1 \le d_{f'}(u) - 1 = d_{f'}(v) - 2$. This again contradicts the choice of $v$.
:::

@fig:flw-distances follows the distances on a network with eight vertices and fifteen arcs. The five augmenting paths have 1, 2, 2, 3 and 6 arcs. The distance of each vertex stays level or grows, and after the last augmentation all arcs out of $s$ are full, so $s$ reaches no other vertex.

::: figure fig:flw-distances {fig=d12-flw-distances width=0.95}
The distance from $s$ of each vertex in the residual network, before each augmentation of @alg:flw-edmonds-karp and after the last, on a network with eight vertices and fifteen arcs. The distance of $t$, in the accent colour, is $1, 2, 2, 3, 6$, and then $t$ is out of reach. No line goes down. The value of the final flow is 8.
:::

## The number of augmentations

An arc $(u, v)$ of a path $P$ is critical if its residual capacity equals $\delta$, the residual capacity of $P$. Each augmenting path has at least one critical arc, and after the augmentation its critical arcs have the residual capacity 0, by @prop:flw-augment. So they leave the residual network.

::: theorem thm:flw-edmonds-karp (Edmonds and Karp) {lean="none: the proof needs the distances in the residual network, which this library has not stated yet"}
For any real capacities, @alg:flw-edmonds-karp stops after at most $nm$ augmentations and returns a maximum flow. If each vertex lies on an arc, it runs in $O(nm^2)$ steps.
:::

::: proof
Each augmenting path uses pairs $(u, v)$ such that $(u, v)$ or $(v, u)$ is an arc of $N$, and there are at most $2m$ such pairs. We show that each pair is critical at most $n/2$ times.

Let $(u, v)$ be critical in the augmentation from $f$. The path is a shortest path, so $d_f(v) = d_f(u) + 1$. After this augmentation $(u, v)$ is not in the residual network. It comes back only when an augmentation from a later flow $g$ uses $(v, u)$, and then $d_g(u) = d_g(v) + 1$. By @lem:flw-distances, $d_g(v) \ge d_f(v)$, so
$$d_g(u) = d_g(v) + 1 \ge d_f(v) + 1 = d_f(u) + 2.$$
So between two times at which $(u, v)$ is critical, the distance of $u$ grows by at least 2. When $(u, v)$ is critical, $u$ lies on a path from $s$ to $t$ and $u \ne t$, so $0 \le d(u) \le n - 2$. Thus $(u, v)$ is critical at most $(n - 2)/2 + 1 = n/2$ times.

Each augmentation has a critical pair, so there are at most $2m \cdot n/2 = nm$ augmentations. Then the loop stops, and $N_f$ has no path from $s$ to $t$. By @thm:flw-max-flow-min-cut the flow is maximum. Each pass of the loop is one search and one walk along a path, in $O(n + m) = O(m)$ steps. The total is $O(nm^2)$.
:::

The bound holds for irrational capacities too, since the proof never uses integers. The tests check the bound $nm$ on 500 random networks, and `TestDistancesGrow` checks @lem:flw-distances. In practice the counts are far below the bound (@exr:flw-random-compute).

## Faster algorithms

In 1970 Y. Dinitz found a better use of the distances [@dinitz2006]. Fix the distances $d$ of the residual network, and keep only the arcs $(u, v)$ of $N_f$ with $d(v) = d(u) + 1$. These arcs form the level graph. Each shortest path from $s$ to $t$ in $N_f$ is a path of the level graph. A blocking flow is a flow in the level graph that fills at least one arc of each path from $s$ to $t$ there.

::: algorithm alg:flw-dinitz (Dinitz's algorithm)
Input: a flow network $N$ with the source $s$ and the sink $t$.

1. set $f(u, v) = 0$ for all pairs
2. while $N_f$ has a path from $s$ to $t$:
3. $\quad$ compute the distances $d$ from $s$ in $N_f$ by breadth-first search
4. $\quad$ while the level graph has a path from $s$ to $t$ with no full arc:
5. $\quad\quad$ augment $f$ along such a path by its residual capacity
6. return $f$
:::

One pass of the outer loop is a phase. The inner loop builds a blocking flow, one path at a time. Its search never goes back to an arc it has found useless. In Go, `next[u]` is the first arc of the list of `u` that may still lead to `t`. When a search from `u` along an arc fails, the arc is useless for the rest of the phase, and `next[u]` moves past it.

```go file=examples/D12/flow/dinitz.go region=dinitz
if u == t {
    return limit
}
for ; next[u] < len(g.Out[u]); next[u]++ {
    i := g.Out[u][next[u]]
    a := g.Arcs[i]
    if r := a.Cap - a.Flow; r > 0 && level[a.To] == level[u]+1 { // an arc of the level graph
        if d := g.blocking(a.To, t, min(limit, r), level, next); d > 0 {
            g.push(i, d)
            return d
        }
    }
}
return 0 // no path from u: later searches skip u
```

Each path of a phase fills an arc of the level graph. Such an arc never comes back within the phase, since no path uses an arc from a level down to the level below. So a phase finds at most $2m$ paths. Each path takes $O(n)$ steps plus the steps that move the pointers `next`, which add up to $O(m)$ per phase. So a phase takes $O(nm)$ steps. After a phase each path from $s$ to $t$ in $N_f$ is longer than before, so $d_f(t)$ grows and there are at most $n - 1$ phases (@exr:flw-dinitz-paper). This gives $O(n^2 m)$ steps in all.

Other methods do not use paths at all. The push-relabel method of A. V. Goldberg and R. E. Tarjan keeps a preflow, in which a vertex may receive more than it sends [@goldberg1988]. It pushes the excess along arcs towards vertices with lower labels, and raises the label of a vertex that cannot push. Its simplest form takes $O(n^2 m)$ steps, and with good data structures $O(nm \log(n^2/m))$. In 2022 L. Chen, R. Kyng, Y. P. Liu, R. Peng, M. Probst Gutenberg and S. Sachdeva found an algorithm for integer capacities of polynomial size that runs in $m^{1 + o(1)}$ time [@chen2022]. It uses methods from continuous optimization, and it also finds flows of minimum cost.

::: check chk:flw-edmonds-karp
1. In @fig:flw-opening, start from the zero flow. How many arcs does the first path of @alg:flw-edmonds-karp have, and which paths of this length are there?
2. In @fig:flw-slow with $C = 5$, how many augmentations does Dinitz's algorithm make, and in how many phases?
3. Show that at most $2m$ augmentations in a row of @alg:flw-edmonds-karp leave the distance of $t$ the same.
:::
