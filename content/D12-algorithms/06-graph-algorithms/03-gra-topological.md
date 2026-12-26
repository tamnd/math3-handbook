---
title: Topological sort
---

The tasks of a project, the courses of a programme and the cells of a spreadsheet depend on each other. An arc $(u, v)$ says that $u$ must come before $v$. A plan must list the vertices so that every arc goes forward. This is possible exactly when the graph has no cycle.

::: definition def:gra-topological (Acyclic graphs and topological orders)
A directed graph is acyclic if it has no directed cycle. A topological order of a directed graph is a list $v_1, v_2, \dots, v_n$ of all its vertices, each once, such that every arc $(v_i, v_j)$ has $i < j$.
:::

::: lean def:gra-topological
:::

D3 studies acyclic graphs and their orders. Here we find an order fast. If the graph has a cycle $w_0, w_1, \dots, w_k = w_0$, no order exists: the positions of $w_0, w_1, \dots, w_k$ in the list would increase strictly, but the last vertex is the first one. The converse holds too, and depth-first search proves it.

::: theorem thm:gra-topological-sort (Topological sort by finish times) {lean="none: this library has only that a topological order exists exactly for acyclic graphs, not the order by finish times"}
A directed graph has a topological order exactly when it is acyclic. In a depth-first search of an acyclic graph, every arc $(u, v)$ has $f(v) < f(u)$. So the vertices in decreasing order of finish time form a topological order, and it is found in $O(n + m)$ steps.
:::

::: proof
We showed above that a graph with a cycle has no topological order. Let the graph be acyclic and let $(u, v)$ be an arc. By @prop:gra-back-arc the search finds no back arc, so the arc is a tree arc, a forward arc or a cross arc. For a tree or forward arc, $v$ is a descendant of $u$, and $f(v) < f(u)$ by @lem:gra-parenthesis. For a cross arc, $f(v) < d(u) < f(u)$, as we showed in @sec:gra-dfs. So in the order of decreasing finish times, $u$ comes before $v$.
:::

This method is a **topological sort**: it computes the finish times with one search and lists the vertices as they finish, in reverse. The method `TopoSort` of the Go package returns `Order` of @alg:gra-dfs-times, or reports a cycle.

## Kahn's algorithm

A second method removes vertices one at a time. A source is a vertex with in-degree 0. A source can come first in a topological order, since no arc enters it. After its removal the rest of the graph is still acyclic, and the method repeats.

::: algorithm alg:gra-kahn (Kahn's algorithm)
Input: a directed graph with lists of out-neighbours.

1. compute the in-degree $\mathrm{in}(v)$ of each vertex, and put each $v$ with $\mathrm{in}(v) = 0$ into a queue $Q$
2. while $Q$ is not empty:
3. $\quad$ take $u$ from the front of $Q$ and append it to the output list
4. $\quad$ for each out-neighbour $v$ of $u$: set $\mathrm{in}(v) = \mathrm{in}(v) - 1$, and if $\mathrm{in}(v) = 0$, put $v$ at the back of $Q$
5. if the output has $n$ vertices, return it; otherwise report a cycle
:::

```go file=examples/D12/graphs/dfs.go region=kahn
func (g *Digraph) Kahn() ([]int, bool) {
    in := g.InDegrees()
    var queue, order []int
    for v, d := range in {
        if d == 0 {
            queue = append(queue, v)
        }
    }
    for len(queue) > 0 {
        u := queue[0]
        queue = queue[1:]
        order = append(order, u) // remove the source u
        for _, a := range g.Out[u] {
            in[a.To]--
            if in[a.To] == 0 {
                queue = append(queue, a.To)
            }
        }
    }
    return order, len(order) == g.N()
}
```

::: proposition prop:gra-kahn (Kahn's algorithm is correct) {lean="none: this library has topological orders, but not Kahn's algorithm"}
@alg:gra-kahn runs in $O(n + m)$ steps. If the graph is acyclic, it outputs all $n$ vertices in a topological order. If the graph has a cycle, no vertex of the cycle is output, and the algorithm reports a cycle.
:::

::: proof
Call the vertices not yet output the rest. The loop keeps an invariant: $\mathrm{in}(v)$ is the number of arcs into $v$ from vertices of the rest, and $Q$ holds the vertices of the rest with $\mathrm{in}(v) = 0$. Line 4 keeps it when $u$ leaves the rest.

An acyclic graph with at least one vertex has a source. To see this, start at any vertex and step back along an arc that enters it, as long as there is one. The vertices of this backward walk are different, since a repeated vertex would close a cycle. So the walk stops after at most $n - 1$ steps, at a source. While the rest is not empty, it is an acyclic graph, so it has a source and $Q$ is not empty. So the loop outputs all $n$ vertices. When $v$ is output, $\mathrm{in}(v) = 0$, so every in-neighbour of $v$ was output before $v$, and every arc goes forward in the output.

Let $C$ be a cycle. Each vertex of $C$ has an in-neighbour on $C$, and keeps $\mathrm{in}(v) \ge 1$ until that in-neighbour is output. So the first vertex of $C$ to be output cannot exist, and no vertex of $C$ is output. Each vertex enters $Q$ at most once, and each list is read once, which gives $O(n + m)$ steps.
:::

@fig:gra-kahn shows a run on six vertices. At the start $a$ is the only source. Its removal makes $b$ and $d$ sources, and the queue gives the order $a, b, d, c, e, f$.

::: figure fig:gra-kahn {fig=d12-gra-kahn width=0.95}
Kahn's algorithm on the arcs $ab, ad, bc, dc, de, cf, ef$. Each panel shows the graph that remains, with the sources shaded and the in-degrees beside the vertices. The removed vertices are grey and the output so far is written below. The final output is $a, b, d, c, e, f$.
:::

The queue may be replaced by a stack or by a heap. Each choice gives some topological order. A heap of the sources keyed by their names gives the least order in the dictionary order of lists, with $O(\log n)$ extra steps per vertex. In @fig:gra-opening the queue gives the order $1, 2, 3, 4, 10, 5, \dots$, and the heap gives $1, 2, \dots, 12$.

## Paths in acyclic graphs

Many questions about paths are easy on an acyclic graph, because a topological order lets a program treat each vertex after all its in-neighbours. This is a dynamic program, and Chapter 8 develops the method in general.

::: algorithm alg:gra-dag-paths (Paths from s in an acyclic graph)
Input: an acyclic graph with weights $w(u, v)$, a topological order, and a vertex $s$.

1. set $N(s) = 1$, $S(s) = L(s) = 0$, and $N(v) = 0$, $S(v) = \infty$, $L(v) = -\infty$ for $v \ne s$
2. for each vertex $u$ in the topological order with $N(u) > 0$:
3. $\quad$ for each arc $(u, v)$: add $N(u)$ to $N(v)$, set $S(v) = \min(S(v), S(u) + w(u, v))$ and $L(v) = \max(L(v), L(u) + w(u, v))$
4. return $N$, $S$ and $L$
:::

When the loop reaches $v$, all in-neighbours of $v$ have been treated, since they come earlier in the order. By induction along the order, $N(v)$ is then the number of paths from $s$ to $v$, and $S(v)$ and $L(v)$ are the least and the largest weight of such a path. Each path to $v$ ends with one arc $(u, v)$ after a path to $u$, and each of these is counted once. The algorithm takes $O(n + m)$ steps, and the weights may be negative.

In @fig:gra-opening, with weight 1 on each arc, $L(12) = 6$ from $s = 1$: the longest chain has six arcs. In a graph with cycles the problem is different, since a path may not repeat a vertex. A path of $n - 1$ arcs is a path through all vertices, and Chapter 11 treats the question whether one exists.

::: check chk:gra-topological
1. Give two topological orders of the graph with the arcs $ab, ac, bd, cd$. How many are there?
2. Run @alg:gra-kahn on the arcs $ab, bc, ca, cd$. Which vertices are output?
3. Count the paths from $a$ to $f$ in the graph of @fig:gra-kahn.
:::
