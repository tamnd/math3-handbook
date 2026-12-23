---
title: Minimum spanning trees again
---

## Two properties of the cut and the cycle

D1 found a [[minimum-spanning-tree|minimum spanning tree]] of a connected weighted graph $G = (V, E)$ with $n$ vertices and $m$ edges in two greedy ways. Kruskal's algorithm (@alg:kruskal) takes the edges from the lightest up and keeps each edge that closes no cycle. Prim's algorithm (@alg:prim) grows one tree from a vertex and adds the lightest edge that leaves it. Both rest on the cut property (@thm:cut-property). Take a set of edges that lies in a minimum spanning tree and does not cross the cut of a set $S$. Then a lightest edge in the cut may be added to it. The proof of the cut property in D1 is an exchange argument. A second property is its mirror image. It tells which edges are never needed.

::: proposition prop:grd-cycle-property (The cycle property) {lean="none: this library has no minimum spanning trees yet"}
Let $C$ be a cycle of $G$, and let $e$ be an edge of $C$ that is heavier than every other edge of $C$. Then no minimum spanning tree contains $e$.
:::

::: proof
Let $T$ be a spanning tree that contains $e = uv$. Removing $e$ from $T$ leaves two trees, with the vertex sets $S \ni u$ and $V \setminus S \ni v$. The path $C - e$ goes from $u$ to $v$, so it has an edge $e'$ in the cut of $S$. Then $T - e + e'$ is connected and has $n - 1$ edges, so it is a spanning tree. Its weight is $w(T) - w(e) + w(e') < w(T)$. So $T$ is not a minimum spanning tree.
:::

The cycle property gives a third greedy algorithm, the reverse of Kruskal's: take the edges from the heaviest down, and remove each edge that does not disconnect the graph. When the weights are distinct, the two properties also show that the tree is unique.

::: proposition prop:grd-mst-unique (Distinct weights give one tree) {lean="none: this library has no minimum spanning trees yet"}
If the weights of the edges of $G$ are pairwise distinct, then $G$ has exactly one minimum spanning tree.
:::

::: proof
Let $T$ and $T'$ be two different minimum spanning trees, and let $e$ be the lightest edge that lies in one of them but not in both. Say $e \in T \setminus T'$. Then $T' + e$ contains a cycle $C$ through $e$. The cycle $C$ is not inside $T$, so it has an edge $e' \notin T$, and $e' \in T' \setminus T$. By the choice of $e$ and the distinct weights, $w(e') > w(e)$. So $T' + e - e'$ is a spanning tree lighter than $T'$, a contradiction.
:::

Equal weights can be made distinct without changing the problem: compare two edges by weight, and by their index when the weights are equal. A tree that is minimum for this order is minimum for the weights. The Go function `lighter` does this.

## Borůvka's algorithm

The oldest algorithm for minimum spanning trees is from 1926 [@boruvka1926]. O. Borůvka designed it for an electric network in Moravia. It works in phases. In each phase every component of the forest built so far picks its lightest outgoing edge, and all these edges are added at once.

::: algorithm alg:grd-boruvka (Borůvka's algorithm)
Input: a connected graph on the vertices $1, \dots, n$ with distinct weights.

1. set $F = \emptyset$, so that each vertex is a component of $(V, F)$
2. while $(V, F)$ has more than one component:
3. $\quad$ for each component $K$, let $e_K$ be the lightest edge with one end in $K$ and one end outside $K$
4. $\quad$ add all the edges $e_K$ to $F$
5. return $F$
:::

The Go function `Boruvka` keeps the components in the union-find structure of Chapter 5. One pass over the edges finds the lightest outgoing edge of each root. Then a call of `Union` (@alg:dsu-union) adds each edge, and it skips an edge that two components both picked.

```go file=examples/D12/greedy/boruvka.go region=boruvka
for {
    best := make([]int, n) // the lightest edge that leaves each component, or -1
    for i := range best {
        best[i] = -1
    }
    for i, ed := range e {
        r, s := f.Find(ed.U), f.Find(ed.V)
        if r == s {
            continue
        }
        for _, c := range []int{r, s} {
            if best[c] < 0 || lighter(e, i, best[c]) {
                best[c] = i
            }
        }
    }
    added := false
    for c := range n {
        if i := best[c]; i >= 0 && f.Union(e[i].U, e[i].V) { // skip an edge chosen twice
            tree = append(tree, e[i])
            total += e[i].W
            added = true
        }
    }
    if !added {
        break
    }
    phases++
}
```

::: theorem thm:grd-boruvka (Borůvka's algorithm) {lean="none: the proof needs minimum spanning trees and the cut property, which this library has not stated yet"}
For a connected graph with distinct weights, @alg:grd-boruvka returns the minimum spanning tree. Each phase at least halves the number of components, so there are at most $\lfloor \log_2 n \rfloor$ phases, and the algorithm runs in $O(m \log n)$ steps.
:::

::: proof
Let $T$ be the minimum spanning tree, which is unique by @prop:grd-mst-unique. In a phase, the edge $e_K$ is the lightest edge of the cut of $K$. Suppose that $F \subseteq T$ at the start of the phase. Apply @thm:cut-property with the set $F$ and the set $K$, whose cut contains no edge of $F$. It gives a minimum spanning tree that contains $F \cup \{e_K\}$, and this tree is $T$. So every edge added in the phase lies in $T$. By induction $F \subseteq T$ at all times. In particular the edges of a phase close no cycle together, and at the end $F$ is a spanning tree inside $T$, so $F = T$.

In a phase, each component adds an edge to another component. So each component of the new forest joins at least two old components, and the number $k$ of components becomes at most $k / 2$. After $j$ phases at most $n / 2^j$ components are left. The last phase starts with at least 2 components, so the number of phases $p$ satisfies $2 \le n / 2^{p-1}$, and $p \le \log_2 n$. One phase reads each edge once and makes $O(m)$ calls of `Find` and `Union`. With path compression and union by size these take $O(m \, \alpha(n))$ steps (@thm:dsu-alpha). This gives $O(m \, \alpha(n) \log n)$ steps. If we relabel the vertices by their components after each phase and use a plain array, one phase takes $O(n + m)$ steps. For a connected graph $n \le m + 1$, and the bound is $O(m \log n)$.
:::

@fig:grd-boruvka shows a run on twelve vertices. The first phase adds eight edges and leaves four components. The second phase adds two edges and the third phase one.

::: figure fig:grd-boruvka {fig=d12-grd-boruvka width=0.95}
Borůvka's algorithm on twelve vertices and 23 edges with the weights 1 to 23. Phase 1 adds the eight edges $1, 2, 3, 4, 5, 6, 7, 13$ and leaves four components. Phase 2 adds the edges 9 and 10, and phase 3 adds the edge 12. The dashed edges are not in the tree.
:::

The algorithm has two strengths. The components pick their edges independently, so a parallel computer can run a phase fast. And a phase shrinks the graph, which makes Borůvka's phases a part of the fastest known algorithms. The randomized algorithm of Karger, Klein and Tarjan runs in expected time $O(m)$, and it alternates Borůvka phases with random samples of the edges [@karger1995].

::: check chk:grd-mst
1. In a graph with the edges $ab, bc, ca, cd$ of weights $1, 3, 2, 4$, which edge is in no minimum spanning tree, by @prop:grd-cycle-property?
2. Run @alg:grd-boruvka on a path $1, 2, 3, 4, 5$ with the edge weights $2, 1, 4, 3$. How many phases does it take?
3. Give a graph with equal weights and two minimum spanning trees.
:::
