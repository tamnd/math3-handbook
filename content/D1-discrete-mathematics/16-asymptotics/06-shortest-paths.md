---
title: Shortest paths
---

A map of roads is a graph whose edges have lengths. To find the shortest route from one town to all others, breadth-first search is not enough: it counts edges, and a route with more edges can be shorter. In 1956 E. W. Dijkstra found a method that solves this problem in about twenty minutes of thought, and he published it in 1959 [@dijkstra1959]. It is still the basis of route planners today.

## Distances with weights

Let $G$ be a graph in which each edge $e$ has a weight $w(e) \ge 0$, as in the weighted graphs of Chapter 11. The length of a walk is the sum of the weights of its edges, each edge counted as often as the walk uses it. The distance $d_w(s, v)$ is the smallest length of a walk from $s$ to $v$, and $d_w(s, v) = \infty$ when no walk from $s$ reaches $v$. When all weights are 1, this is the distance of @def:graph-distance.

A smallest length exists. A walk from $s$ to $v$ contains a path from $s$ to $v$ (@prop:walk-contains-path), whose edges are some of the edges of the walk. Since the weights are nonnegative, the path is not longer than the walk. There are finitely many paths, so one of them has the smallest length, and no walk is shorter. Such a path is a shortest path.

Shortest paths have a useful property: each part of a shortest path is a shortest path between its ends. If a part could be replaced by a shorter walk, the whole path would become shorter. In particular, if the last edge of a shortest path from $s$ to $v$ is $uv$, then
$$ d_w(s, v) = d_w(s, u) + w(uv) . $$ {#eq:asy-last-edge}

## The algorithm

Dijkstra's algorithm finds the vertices in the order of their distance from $s$. It keeps a set $F$ of finished vertices, whose distances are known, and for each other vertex $v$ a tentative distance $D(v)$: the length of the best walk to $v$ found so far. In each round it finishes the unfinished vertex with the smallest tentative distance, and then it looks at the edges from this vertex.

::: algorithm alg:dijkstra (Dijkstra's algorithm)
Input: a graph with weights $w(e) \ge 0$ and a vertex $s$.

1. set $D(s) = 0$, and $D(v) = \infty$ for $v \ne s$; set $F = \emptyset$
2. while some vertex $v \notin F$ has $D(v) < \infty$:
3. $\quad$ choose such a vertex $u$ with the smallest $D(u)$, and add $u$ to $F$
4. $\quad$ for each edge $uv$ with $v \notin F$:
5. $\quad\quad$ if $D(u) + w(uv) < D(v)$: set $D(v) = D(u) + w(uv)$ and $P(v) = u$
6. return $D$ and $P$
:::

Line 5 is called relaxing the edge $uv$: the walk to $u$ found so far, followed by the edge $uv$, is a better walk to $v$. The vertex $P(v)$ is the vertex before $v$ on this walk. @fig:dijkstra-steps shows a run on a graph with six vertices.

::: figure fig:dijkstra-steps {fig=d1-dijkstra-steps width=1.0}
Dijkstra's algorithm from $s$ in four frames. Finished vertices are filled, and each vertex carries its tentative distance $D$. The edges from $P(v)$ to $v$ are drawn thick, and a distance that went down since the frame before is coloured. (a) After $s$ is finished. (b) After $b$: the distance of $a$ drops from 4 to 3. (c) After $a$ and $c$. (d) At the end; the thick edges form a tree of shortest paths.
:::

In the run, the algorithm finishes $s$ (0), $b$ (1), $a$ (3), $c$ (8), $d$ (10) and $t$ (13). Four tentative distances go down. When $b$ is finished, $D(a)$ goes from 4 to 3, and when $a$ is finished, $D(c)$ goes from 9 to 8. When $c$ is finished, $D(d)$ goes from 11 to 10, and when $d$ is finished, $D(t)$ goes from 14 to 13. The path from $t$ back along $P$ is $t, d, c, a, b, s$, of length $3 + 2 + 5 + 2 + 1 = 13$.

::: theorem thm:dijkstra-correct (Dijkstra's algorithm is correct)
Let $G$ be a finite graph with weights $w(e) \ge 0$, and $s$ a vertex. When Dijkstra's algorithm stops, $D(v) = d_w(s, v)$ for every vertex $v$. For each $v \ne s$ with $D(v) < \infty$, the walk back from $v$ along $P$ reaches $s$, and reversed it is a shortest path from $s$ to $v$.
:::

::: proof
Call a walk from $s$ to $v$ an $F$-walk if all its vertices except possibly $v$ lie in $F$. We show that the algorithm keeps three invariants.

(I1) If $D(v) < \infty$, then $D(v)$ is the length of a walk from $s$ to $v$; for $v \ne s$, it ends with the edge from $P(v)$ to $v$, and $D(v) = D(P(v)) + w(P(v) v)$ with $P(v) \in F$. In particular $D(v) \ge d_w(s, v)$.

(I2) $D(u) = d_w(s, u)$ for every $u \in F$.

(I3) For $v \notin F$ with $F \ne \emptyset$, $D(v)$ is the smallest length of an $F$-walk from $s$ to $v$, or $\infty$ if there is none.

At the start $F$ is empty, $D(s) = 0$ is the length of the walk with no edges, and all three hold. Look at a round in which $u$ is added to $F$.

First, $D(u) = d_w(s, u)$. In the first round $u = s$ and $D(s) = 0$. In a later round, take any walk $W$ from $s$ to $u$. It starts in $F$, since $s$ was finished first, and it ends outside $F$. Let $y$ be its first vertex outside $F$. The part of $W$ from $s$ to $y$ is an $F$-walk, so by (I3) its length is at least $D(y)$, and $D(y) \ge D(u)$ by the choice of $u$ in line 3. The rest of $W$ has a length at least 0, since the weights are nonnegative. So $W$ has a length at least $D(u)$, and by (I1) $D(u)$ is the length of a walk. So $D(u) = d_w(s, u)$, and (I2) holds for $F \cup \{u\}$.

Next, (I3) holds after the round. Let $v \notin F \cup \{u\}$, and let $W$ be a shortest $(F \cup \{u\})$-walk from $s$ to $v$. If $W$ does not pass through $u$, it is an $F$-walk, and its length is at least the old $D(v)$. If the vertex before $v$ on $W$ is $u$, its length is at least $d_w(s, u) + w(uv) = D(u) + w(uv)$. If $W$ passes through $u$ earlier, then the vertex $x$ before $v$ lies in $F$. Replace the part of $W$ up to $x$ by a shortest path from $s$ to $x$. By (I1) and (I2), applied when $x$ was finished, such a path runs along $P$ inside the vertices finished before $x$. The new walk is no longer and avoids $u$, so its length is again at least the old $D(v)$. So the smallest length of an $(F \cup \{u\})$-walk to $v$ is the minimum of the old $D(v)$ and $D(u) + w(uv)$, and this is the new $D(v)$ after lines 4 and 5. Line 5 also keeps (I1).

The loop runs at most once for each vertex, so it stops. Then $D(v) = d_w(s, v)$ for $v \in F$, by (I2). Let $v \notin F$. Then $D(v) = \infty$ by the condition of line 2. If some walk led from $s$ to $v$, its first vertex $y$ outside $F$ would have $D(y) < \infty$ by (I3), and the loop would not have stopped. So $d_w(s, v) = \infty = D(v)$. Finally, by (I1) the values $D(P(v)), D(P(P(v))), \dots$ go down, or stay the same along edges of weight 0, and each $P$-step goes to a vertex finished earlier. So the walk back along $P$ reaches $s$ without repeating a vertex. Its length is $D(v) = d_w(s, v)$, so it is a shortest path.
:::

::: pitfall pit:asy-negative-weights (Negative weights)
The proof uses $w(e) \ge 0$ where it says that the rest of $W$ is not negative. Without this, the algorithm can fail. Take the vertices $s$, $a$, $b$ and the weights $w(sa) = 2$, $w(sb) = 3$ and $w(ab) = -2$. The algorithm finishes $s$, then $a$ with $D(a) = 2$, then $b$ with $D(b) = 0$. But the path $s, b, a$ has the length $3 - 2 = 1 < 2$. (In this graph, the walk $a, b, a, b, \dots$ even has an arbitrarily negative length, so $d_w$ is not defined.)
:::

## The running time

Let the graph have $n$ vertices and $m$ edges. The loop runs at most $n$ times. If line 3 looks through all unfinished vertices, it takes at most $n$ steps per round. In the whole run, lines 4 and 5 look at each edge at most twice, once from each end. So this simple version takes $O(n^2 + m) = O(n^2)$ steps, since $m \le \binom{n}{2}$.

For a graph with few edges, such as a road map, a faster way to find the smallest $D(u)$ helps. A [binary heap]{.idx} keeps the pairs $(D(v), v)$ in a binary tree that is filled level by level. Each vertex of the tree holds a pair with a $D$ at most those of its children, so the root holds the smallest one. Inserting a pair and removing the root each move pairs only along one path from the root to a leaf. A binary tree with $N$ vertices, filled level by level, has the height $\lfloor \log_2 N \rfloor$ (compare @prop:tree-binary-height), so each of these operations takes $O(\log N)$ steps. The function `ShortestPaths` of `examples/D1/dijkstra` uses the heap of the Go library. When $D(v)$ goes down it inserts a new pair, and it skips old pairs of finished vertices:

```go file=examples/D1/dijkstra/dijkstra.go region=dijkstra
for h.Len() > 0 {
    u := heap.Pop(h).(item).v // a vertex with the smallest tentative distance
    if done[u] {
        continue // an old entry, pushed before dist[u] went down
    }
    done[u] = true
    order = append(order, u)
    for _, e := range g[u] {
        if d := dist[u] + e.W; !done[e.To] && d < dist[e.To] {
            dist[e.To], prev[e.To] = d, u
            heap.Push(h, item{e.To, d})
        }
    }
}
```

Each relaxation in line 5 inserts one pair, so the heap receives at most $1 + 2m$ pairs, and each pair is removed once. With $\log(2m + 1) = O(\log n)$, the running time is $O((n + m) \log n)$. For a road map with a million towns and a few million roads, this is a few times $10^7$ steps instead of $10^{12}$.

::: check chk:asy-dijkstra
1. In @fig:dijkstra-steps, change the weight of the edge $bc$ from 8 to 4. Which distances change, and in which order does the algorithm finish the vertices?
2. Why does the algorithm never change $D(v)$ for a finished vertex $v$?
3. With all weights equal to 1, in which order does Dijkstra's algorithm finish the vertices? Compare with breadth-first search.
:::
