---
title: Depth-first search in directed graphs
---

Depth-first search (@alg:dfs) follows unused arcs as far as it can and goes back only when it is stuck. In a directed graph one search from $s$ finds only the vertices that $s$ reaches. So the full search starts again at each vertex that no earlier search has found, and it records two times at each vertex.

## Discovery and finish times

::: algorithm alg:gra-dfs-times (Depth-first search with times)
Input: a directed graph with lists of out-neighbours.

1. colour every vertex white, and set $t = 0$
2. for each vertex $u$ in the order $0, 1, \dots, n - 1$: if $u$ is white, set $\mathrm{parent}(u) = \mathrm{none}$ and call $\mathrm{visit}(u)$
3. where $\mathrm{visit}(u)$ does the following:
4. $\quad$ set $t = t + 1$ and $d(u) = t$, and colour $u$ grey
5. $\quad$ for each out-neighbour $v$ of $u$: if $v$ is white, set $\mathrm{parent}(v) = u$ and call $\mathrm{visit}(v)$
6. $\quad$ set $t = t + 1$ and $f(u) = t$, and colour $u$ black
:::

::: definition def:gra-dfs-times (Discovery and finish times) {lean="none: this library has no depth-first search yet"}
In a run of @alg:gra-dfs-times, the discovery time $d(u)$ and the finish time $f(u)$ are the values set in lines 4 and 6. The interval of $u$ is $[d(u), f(u)]$. The parent links form the search forest, whose roots are the vertices of line 2. A vertex $v$ is a descendant of $u$ if the path of parent links from $v$ goes through $u$, and then $u$ is an ancestor of $v$. Each vertex is its own descendant.
:::

The vertex $u$ is white before $d(u)$, grey from $d(u)$ to $f(u)$, and black after $f(u)$. The grey vertices at any moment are the vertices whose calls of visit have started and not ended. They form the path of the forest from a root to the current vertex. Each vertex is visited once, and the call of $\mathrm{visit}(u)$ reads its list once, so the search takes $O(n + m)$ steps. The $2n$ times are the numbers $1, \dots, 2n$, each used once.

```go file=examples/D12/graphs/dfs.go region=dfs-times
func (g *Digraph) DFS() Search {
    n := g.N()
    s := Search{D: make([]int, n), F: make([]int, n), Parent: make([]int, n)}
    time := 0
    var visit func(u int)
    visit = func(u int) {
        time++
        s.D[u] = time // u turns grey
        for _, a := range g.Out[u] {
            if s.D[a.To] == 0 { // a.To is white
                s.Parent[a.To] = u
                visit(a.To)
            }
        }
        time++
        s.F[u] = time // u turns black
        s.Order = append(s.Order, u)
    }
    for u := range n {
        if s.D[u] == 0 {
            s.Parent[u] = -1
            visit(u)
        }
    }
    slices.Reverse(s.Order)
    return s
}
```

The list `Order` collects the vertices as they finish and is reversed at the end, so it holds the vertices in decreasing order of $f$. @sec:gra-topological and @sec:gra-strong use this order.

The running example of this section and of @sec:gra-strong has the vertices $a, \dots, h$ and the arcs
$$
ab, \; ac, \; bc, \; bd, \; ca, \; de, \; ef, \; fd, \; gh, \; hg, \; he,
$$
where $ab$ is the arc $(a, b)$. The lists are in alphabetical order, and the search starts at $a$. It visits $a, b, c$ and finds the arc $ca$ to the grey vertex $a$. Then $c$ finishes, $b$ goes on to $d, e, f$, and so on. @fig:gra-dfs-intervals shows the times. The vertex $a$ has the interval $[1, 12]$, which contains the intervals of $b, c, d, e, f$. A new tree starts at $g$ with $[13, 16]$.

::: figure fig:gra-dfs-intervals {fig=d12-gra-dfs-intervals width=0.9}
The intervals $[d(v), f(v)]$ of a depth-first search of the running example, on a time axis from 1 to 16. The interval of each vertex lies inside the interval of its parent, and two intervals either nest or do not meet. The two trees of the search forest have the roots $a$ and $g$.
:::

::: lemma lem:gra-parenthesis (Parenthesis lemma) {lean="none: the statement uses the discovery and finish times of a depth-first search, which this library has not stated yet"}
In a depth-first search, any two intervals $[d(u), f(u)]$ and $[d(v), f(v)]$ either do not meet or one of them contains the other. The interval of $v$ lies inside the interval of $u$ exactly when $v$ is a descendant of $u$.
:::

::: proof
Let $d(u) < d(v)$. If $d(v) < f(u)$, then $v$ was discovered while $u$ was grey, that is, while the call of $\mathrm{visit}(u)$ was running. So the call of $\mathrm{visit}(v)$ was made inside it, and $v$ is a descendant of $u$. This inner call ends first, so $f(v) < f(u)$ and the interval of $v$ lies inside the interval of $u$. If $d(v) > f(u)$, the two intervals do not meet. Conversely, a descendant $v$ of $u$ is discovered inside the call of $\mathrm{visit}(u)$, so its interval lies inside that of $u$.
:::

The name comes from writing "$(u$" at $d(u)$ and "$u)$" at $f(u)$: the result is a well-formed expression of parentheses. The next theorem tells which vertices end up below $u$ by the colours at the time $d(u)$.

::: theorem thm:gra-white-path (White-path theorem) {lean="none: the statement uses the discovery and finish times of a depth-first search, which this library has not stated yet"}
Consider a depth-first search of a directed graph. The vertex $v$ is a descendant of $u$ exactly when, at the time $d(u)$, there is a path from $u$ to $v$ whose vertices other than $u$ are all white.
:::

::: proof
Let $v$ be a descendant of $u$. Each vertex $w$ on the path of the forest from $u$ to $v$ is a descendant of $u$. So $d(u) < d(w)$ for $w \ne u$ by @lem:gra-parenthesis, and $w$ is white at the time $d(u)$.

Conversely, let $u = w_0, w_1, \dots, w_k = v$ be a path whose vertices $w_1, \dots, w_k$ are white at the time $d(u)$. Suppose that some $w_i$ is not a descendant of $u$, and take the least such $i$. Then $i \ge 1$, and $w_{i-1}$ is a descendant of $u$, so $f(w_{i-1}) \le f(u)$. The call of $\mathrm{visit}(w_{i-1})$ reads the arc $(w_{i-1}, w_i)$ before it ends. At that moment $w_i$ is either discovered already or discovered now, so $d(w_i) < f(w_{i-1}) \le f(u)$. Also $d(u) < d(w_i)$, since $w_i$ was white at the time $d(u)$. So the interval of $w_i$ meets the interval of $u$ and starts later. By @lem:gra-parenthesis it lies inside, and $w_i$ is a descendant of $u$, a contradiction.
:::

## Four kinds of arcs

A depth-first search puts each arc of the graph into one of four classes. This **classification of arcs** is the main tool of the next sections. Let $(u, v)$ be an arc.

- It is a [tree arc]{.idx} if $v$ was discovered along it, so that $\mathrm{parent}(v) = u$.
- It is a [back arc]{.idx} if $v$ is an ancestor of $u$.
- It is a [forward arc]{.idx} if $v$ is a descendant of $u$ and the arc is not a tree arc.
- It is a [cross arc]{.idx} if neither of $u$ and $v$ is a descendant of the other.

The colour of $v$ at the moment when $\mathrm{visit}(u)$ reads the arc tells the class. If $v$ is white, the arc is a tree arc. If $v$ is grey, then $v$ is on the path of grey vertices from a root to $u$, so it is an ancestor of $u$, and the arc is a back arc. If $v$ is black, then $v$ finished before this moment, so $f(v) < f(u)$. When $d(u) < d(v)$ the interval of $v$ lies inside that of $u$ and the arc is a forward arc. When $d(v) < d(u)$ the two intervals do not meet, so $f(v) < d(u)$ and the arc is a cross arc. Cross arcs always go to a vertex that finished earlier.

In the running example the tree arcs are $ab, bc, bd, de, ef, gh$, the back arcs are $ca, fd, hg$, the arc $ac$ is a forward arc, and $he$ is a cross arc. @fig:gra-arc-classes draws them. The method `Class` of the Go package gives the class of an arc from the four times $d(u), f(u), d(v), f(v)$ and the parent of $v$.

::: figure fig:gra-arc-classes {fig=d12-gra-arc-classes width=0.85}
The search forest of the running example with its two trees. Tree arcs are solid and black. The back arcs $ca$, $fd$ and $hg$ are dashed and in the accent colour, the forward arc $ac$ is dotted, and the cross arc $he$ is grey. Each vertex carries its interval $d/f$.
:::

::: proposition prop:gra-back-arc (Cycles and back arcs) {lean="none: the statement uses the back arcs of a depth-first search, which this library has not stated yet"}
A directed graph has a cycle exactly when a depth-first search of it finds a back arc. This holds for every order of the vertices and of the lists.
:::

::: proof
A back arc $(u, v)$ goes from $u$ to its ancestor $v$, and $v \ne u$ since there are no loops. The path of the forest from $v$ to $u$ and the arc $(u, v)$ form a cycle.

Conversely, let $C$ be a cycle, let $v$ be the vertex of $C$ that the search discovers first, and let $u$ be the vertex before $v$ on $C$. At the time $d(v)$, the path along $C$ from $v$ to $u$ has all its vertices other than $v$ white. By @thm:gra-white-path, $u$ is a descendant of $v$. So the arc $(u, v)$ goes to an ancestor of $u$, and it is a back arc.
:::

The method `HasCycle` runs one search and looks for a back arc, in $O(n + m)$ steps. In a graph without directions every edge of a depth-first search joins an ancestor and a descendant (@prop:conn-dfs-ancestor). With directions, cross arcs appear. They go only from a later tree or branch to an earlier one, never the other way.

::: pitfall pit:gra-grey-black (Seen is not enough)
The search of D1 marks a vertex only as seen or not seen. To find cycles, a search must tell the grey vertices from the black ones. An arc to a black vertex closes no cycle. In the graph with the arcs $ab$, $ac$ and $cb$, the search from $a$ finishes $b$ and later finds the arc $cb$ to the black vertex $b$. But the graph has no cycle. A test "the arc goes to a seen vertex" would report a cycle here.
:::

::: check chk:gra-dfs
1. Run @alg:gra-dfs-times on the graph with the arcs $(1, 2), (1, 3), (2, 4), (3, 4), (4, 1)$, with the lists in increasing order. Give the times of each vertex.
2. Classify the five arcs of this search.
3. Can a cross arc go from $u$ to $v$ with $d(u) < d(v)$?
:::
