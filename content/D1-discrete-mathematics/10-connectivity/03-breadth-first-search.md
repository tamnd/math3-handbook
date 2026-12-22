---
title: Distance and breadth-first search
---

How many changes of train does the shortest trip from one town to another need? In a graph the question asks for the fewest steps of a walk. This section defines the distance between two vertices and gives the algorithm that computes all distances from one vertex.

## Distance

::: definition def:graph-distance (Distance)
Let $u$ and $v$ be vertices of a graph $G$. The **distance** $d(u, v)$ is the smallest length of a walk from $u$ to $v$. When $v$ is not reachable from $u$, we set $d(u, v) = \infty$.
:::

::: lean def:graph-distance
:::

A shortest walk is a path, by @prop:walk-contains-path, so $d(u, v)$ is also the smallest length of a path from $u$ to $v$. The distance has the properties of a distance in geometry: $d(u, v) = 0$ exactly when $u = v$, $d(u, v) = d(v, u)$, and
$$ d(u, w) \le d(u, v) + d(v, w) , $$ {#eq:conn-triangle}
since a shortest walk from $u$ to $v$ followed by a shortest walk from $v$ to $w$ is a walk from $u$ to $w$. The [diameter]{.idx} of a connected graph is the largest distance between two of its vertices. In $C_n$ it is $\lfloor n/2 \rfloor$, and in the hypercube $Q_d$ it is $d$, since the distance between two words is the number of places in which they differ.

## The search

Fix a start vertex $s$. The vertices at distance 1 are the neighbours of $s$. The vertices at distance 2 are the neighbours of these that were not seen before, and so on. The search that follows this idea is **breadth-first search**. It keeps the vertices that it has found but not yet looked at in a [queue]{.idx}. New entries go to the back of the queue, and the next entry to work on comes from the front.

::: algorithm alg:bfs (Breadth-first search from s)
1. set $\mathrm{dist}(s) = 0$, and $\mathrm{dist}(v) = -1$ for each other vertex $v$; put $s$ in the queue
2. while the queue is not empty:
3. $\quad$ take the vertex $u$ at the front of the queue
4. $\quad$ for each neighbour $v$ of $u$ with $\mathrm{dist}(v) = -1$:
5. $\quad\quad$ set $\mathrm{dist}(v) = \mathrm{dist}(u) + 1$ and $\mathrm{parent}(v) = u$, and put $v$ at the back of the queue
:::

::: lean alg:bfs
:::

The value $-1$ marks a vertex that the search has not found yet. The function `Search` of `examples/D1/bfs` does these steps on the graph type of Chapter 9:

```go file=examples/D1/bfs/bfs.go region=bfs
dist[s] = 0
queue := []int{s}
for len(queue) > 0 {
    u := queue[0] // take the vertex at the front of the queue
    queue = queue[1:]
    for _, v := range g.Neighbors(u) {
        if dist[v] == -1 { // v is new: it goes into the next layer
            dist[v] = dist[u] + 1
            parent[v] = u
            queue = append(queue, v)
        }
    }
}
```

Each vertex goes into the queue at most once, since its mark changes from $-1$ when it goes in. When $u$ leaves the queue, the search looks at its $\deg(u)$ neighbours. So the time is proportional to $n + \sum_u \deg(u) = n + 2m$ by @thm:handshake: the search reads each adjacency list once. The edges from each vertex $v \ne s$ to its parent form the [search tree]{.idx}, drawn in colour in @fig:bfs-layers.

::: figure fig:bfs-layers {fig=d1-bfs-layers width=0.85}
Breadth-first search from $s$. Each vertex stands in the column of its distance from $s$, written below. The coloured edges join each vertex to its parent; the grey edges are the other edges of the graph. No edge skips a column.
:::

## Why the search is correct

The search finds the vertices in the order of their distance from $s$. The proof follows this idea.

::: theorem thm:bfs-distance (Breadth-first search finds distances)
When @alg:bfs stops, $\mathrm{dist}(v) = d(s, v)$ for every vertex $v$ that is reachable from $s$, and $\mathrm{dist}(v) = -1$ for the other vertices. For each $v \ne s$ with $\mathrm{dist}(v) \ge 0$, the walk back along parents, $(v, \mathrm{parent}(v), \mathrm{parent}(\mathrm{parent}(v)), \dots, s)$, is a shortest path from $v$ to $s$.
:::

::: proof
First, $\mathrm{dist}(v) \ge d(s, v)$ for every found vertex $v$. Indeed, the parents give a walk from $v$ to $s$ of length $\mathrm{dist}(v)$, since each vertex is adjacent to its parent and its value is one more than the value of its parent.

Second, the values in the queue never go down, and at each time they take at most two neighbouring values $t$ and $t + 1$. This holds at the start, when the queue holds only $s$. A step takes a vertex $u$ with the smallest value $t$ from the front and puts vertices with the value $t + 1$ at the back. So the two properties stay true. It follows that the vertices leave the queue in an order in which $\mathrm{dist}$ does not go down.

Third, $\mathrm{dist}(v) \le d(s, v)$. Suppose not, and among the reachable vertices for which this fails choose $v$ with the smallest $d(s, v) = k$. Then $v \ne s$, so $k \ge 1$. Let $u$ be the vertex before $v$ on a shortest path from $s$ to $v$. Then $d(s, u) = k - 1$, so $\mathrm{dist}(u) = k - 1$ by the choice of $v$, and $u$ leaves the queue at some time. At that time, either $v$ is already found or $u$ finds it. If $u$ finds it, $\mathrm{dist}(v) = k$. If $v$ was found before, it was found by a vertex $w$ that left the queue before $u$, so $\mathrm{dist}(v) = \mathrm{dist}(w) + 1 \le \mathrm{dist}(u) + 1 = k$. In both cases $\mathrm{dist}(v) \le k$, a contradiction. In particular every reachable vertex is found.

A vertex that is not reachable is never found, since the search moves only along edges. So $\mathrm{dist}(v) = d(s, v)$ for the reachable vertices, and the walk along parents has length $d(s, v)$, so it is a shortest walk and therefore a path.
:::

::: lean thm:bfs-distance
:::

The theorem has a picture: in @fig:bfs-layers no edge joins two columns that are not next to each other. An edge $uv$ gives $d(s, v) \le d(s, u) + 1$ by @eq:conn-triangle, and also the other way round, so the two distances differ by at most 1.

## What the search gives

The function `Path` of `examples/D1/bfs` returns the walk along parents in the order from $s$ to $t$, a shortest path. The function `Components` runs the search from each vertex that no earlier search has found, and gives each vertex the number of its component. Its time is again proportional to $n + m$, since each vertex is found by exactly one search.

::: example ex:conn-bfs-run (A search by hand)
Take the cycle $C_6$ with the vertices $0, \dots, 5$ in order, and add the edge $14$. Start at $s = 0$, with the neighbours in increasing order. The queue is $(0)$, then $(1, 5)$, then $(5, 2, 4)$ after 1 finds 2 and 4, then $(2, 4)$, since 5 finds nothing new, then $(4, 3)$ and $(3)$. The distances are $0, 1, 2, 3, 2, 1$ for the vertices $0, \dots, 5$, and the path to 3 along parents is $(0, 1, 2, 3)$.
:::

::: pitfall pit:conn-mark-early (Mark a vertex when it enters the queue)
The search sets $\mathrm{dist}(v)$ when $v$ goes into the queue, not when it comes out. If it waits, a vertex with two neighbours in one layer goes into the queue twice, and in a dense graph the queue can grow to the order of $m$ entries.
:::

::: check chk:conn-bfs
1. Find the distances from one vertex of the Petersen graph to all others. What is the diameter of the Petersen graph?
2. In @ex:conn-bfs-run, what changes if the search takes the neighbours in decreasing order?
3. Why does a search that uses a stack, where the next entry comes from the back, not find the distances?
:::
