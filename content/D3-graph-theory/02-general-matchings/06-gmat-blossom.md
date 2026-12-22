---
title: Edmonds' blossom algorithm
---

Edmonds repaired the search of D1 in 1965 [@edmonds1965]. When the search meets an odd cycle, it shrinks the cycle to one vertex and goes on. This section builds the algorithm and proves it correct with a barrier.

## Alternating forests

The search grows trees from all free vertices at once. Each vertex of a tree is even or odd, by its distance from the root.

::: definition def:gmat-alternating-tree (Alternating forest)
Let $M$ be a matching of $G$. An **alternating forest** for $M$ is a forest $F$ in $G$ with these properties. Each tree of $F$ contains exactly one free vertex, its root. A vertex at even distance from its root is even, and one at odd distance is odd. Each odd vertex has exactly two neighbours in $F$: its parent, and its partner in $M$ as its only child. A tree of $F$ is an **alternating tree**.
:::

::: lean def:gmat-alternating-tree
:::

In an alternating tree the path from the root to any vertex is alternating. It starts with an edge outside $M$, and it reaches each even vertex other than the root by an edge of $M$. @fig:gmat-alternating-tree shows a forest with two trees.

::: figure fig:gmat-alternating-tree {fig=d3-gmat-alternating-tree width=0.55}
An alternating forest with the roots $r$ and $r'$. Even vertices are filled, odd vertices hollow, and the thick edges lie in $M$. The dashed edge $b_3 b_4$ joins even vertices of two trees. The dashed edge $b_1 b_3$ joins even vertices of one tree.
:::

The search takes an even vertex $u$ and an edge $uv$ outside $M$. There are four cases.

- The vertex $v$ is not in the forest. Then $v$ is covered, and $v$ becomes odd with the parent $u$, and its partner becomes even.
- The vertex $v$ is odd. Then the edge gives nothing new.
- The vertex $v$ is even in another tree. The tree path from the root of $u$ to $u$, the edge $uv$, and the tree path from $v$ to its root form an augmenting path. In @fig:gmat-alternating-tree the edge $b_3 b_4$ gives $r\,a_2\,b_2\,a_3\,b_3\,b_4\,a_4\,r'$.
- The vertex $v$ is even in the same tree. The tree paths from $u$ and $v$ meet at an even vertex $b$, and with the edge $uv$ they close an odd cycle. In @fig:gmat-alternating-tree the edge $b_1 b_3$ closes $r\,a_1\,b_1\,b_3\,a_3\,b_2\,a_2\,r$.

The last case is the one that the bipartite search never meets. In a bipartite graph two even vertices lie on the same side and are not adjacent.

## Blossoms and shrinking

::: definition def:gmat-blossom (Blossom)
Let $M$ be a matching of $G$. A **blossom** for $M$ is an odd cycle $B$ of $G$ with $(\lvert B \rvert - 1)/2$ edges in $M$. Its base is the one vertex of $B$ that these edges miss. The graph $G/B$ comes from $G$ by the contraction of $B$ to one vertex $v_B$, with loops and parallel edges removed, and $M/B$ is $M$ without the edges of $B$.
:::

::: lean def:gmat-blossom
:::

In the last case above, the odd cycle is a blossom with the base $b$, and the tree path from the root to $b$ is its stem. In $G/B$ the vertex $v_B$ takes the place of $b$, so the forest stays an alternating forest, and $v_B$ is even. @fig:gmat-blossom shows a search that meets a blossom.

::: figure fig:gmat-blossom {fig=d3-gmat-blossom width=0.7}
The search from the free vertices $r$ and $f$ with $M = \{ub, c_1 c_2, c_3 c_4, hg\}$. The tree of $r$ has the odd vertices $u$, $c_1$ and $c_4$ and the even vertices $b$, $c_2$ and $c_3$. The edge $c_2 c_3$ closes the shaded blossom with the base $b$ and the stem $r\,u\,b$.
:::

::: theorem thm:gmat-shrinking (Shrinking lemma) {lean="none: needs the contraction of a blossom and alternating paths; the proof is long"}
Let $B$ be a blossom for $M$ whose base $b$ is free, or is joined to a free vertex by an alternating path of even length that meets $B$ only in $b$. Then $M$ is a maximum matching of $G$ if and only if $M/B$ is a maximum matching of $G/B$.
:::

::: proof
If $b$ is not free, switch $M$ and $M/B$ along the stem. The sizes do not change, $B$ stays a blossom, and $b$ becomes free. So let $b$ be free. Then $v_B$ is free for $M/B$, and every edge of $M$ at a vertex of $B$ lies in $B$.

Let $M/B$ have an augmenting path $P'$ in $G/B$. If $P'$ avoids $v_B$, it is an augmenting path for $M$. Otherwise $v_B$ is an end of $P'$, and the first edge of $P'$ comes from an edge $cy$ of $G$ with $c \in B$. One of the two paths along $B$ from $b$ to $c$ has an even number of edges, and it ends at $c$ with an edge of $M$ unless $c = b$. Followed by $cy$ and the rest of $P'$, it is an augmenting path for $M$.

Conversely, let $M$ have an augmenting path $P$ in $G$. If $P$ avoids $B$, it is an augmenting path for $M/B$. Otherwise, $b$ is the only free vertex of $B$, so some end $x$ of $P$ lies outside $B$. Let $c$ be the first vertex of $B$ on $P$ from $x$. The edge of $P$ that enters $c$ comes from outside $B$, so it is not in $M$. In $G/B$ the part of $P$ from $x$ to $c$ becomes a path from $x$ to the free vertex $v_B$ that ends with an edge outside $M/B$. It is an augmenting path for $M/B$. Now Berge's theorem (@thm:berge) gives both directions.
:::

@fig:gmat-shrink shows the shrink and the lift for the blossom of @fig:gmat-blossom.

::: figure fig:gmat-shrink {fig=d3-gmat-shrink width=1.0}
Left: the graph $G/B$ for the blossom of @fig:gmat-blossom. The edge $c_1 h$ became $v_B h$, and the search finds the augmenting path $r\,u\,v_B\,h\,g\,f$. Right: the path lifted to $G$. It enters $B$ at $c_1$ and goes round the side of even length to the base $b$.
:::

## The algorithm

The algorithm grows a forest, shrinks each blossom it meets, and stops a round at the first augmenting path.

::: algorithm alg:gmat-blossom (Edmonds' blossom algorithm)
1. start with any matching $M$, for example $M = \emptyset$
2. make each free vertex the root of a tree; the roots are even and wait in a queue
3. while the queue is not empty, take an even vertex $u$ from it; for each edge $uv$ with $v$ outside the blossom of $u$ and $v$ not the partner of $u$:
4. $\quad$ if $v$ is not in the forest: make $v$ odd and its partner $w$ even, and put $w$ in the queue
5. $\quad$ if $v$ is even in another tree: switch $M$ along the augmenting path, lifted through the blossoms, and go to step 2
6. $\quad$ if $v$ is even in the same tree: shrink the blossom that $uv$ closes; its odd vertices become even and join the queue
7. return $M$; the odd vertices form a barrier
:::

The program does not build $G/B$. It gives every vertex a base, the base of the largest blossom that contains it. Two vertices lie in one shrunk vertex exactly when they have the same base. This is the search loop of `examples/D3/blossom`:

```go file=examples/D3/blossom/blossom.go region=search
for len(s.queue) > 0 {
    u := s.queue[0]
    s.queue = s.queue[1:]
    for _, v := range s.g.Neighbors(u) {
        switch {
        case s.base[u] == s.base[v] || s.mate[u] == v:
            continue
        case s.even[v] && s.root[v] != s.root[u]:
            return u, v
        case s.even[v]:
            s.shrink(u, v)
        case s.root[v] == -1: // v is not in the forest yet, so it is matched
            w := s.mate[v]
            s.parent[v], s.root[v], s.root[w], s.even[w] = u, s.root[u], s.root[u], true
            s.queue = append(s.queue, w)
        }
    }
}
```

The function `shrink` finds the base as the first common base on the paths from $u$ and $v$ to the root. It records parent pointers around the cycle, so that `flip` can lift an augmenting path through the blossom later. In @fig:gmat-blossom the queue holds $r$ and $f$ first. The vertex $b$ makes $c_1$ and $c_4$ odd, and then $c_2$ finds the even vertex $c_3$ of its own tree. After the shrink $c_1$ is even, and its edge to the even vertex $h$ of the tree of $f$ gives the path of @fig:gmat-shrink.

::: theorem thm:gmat-blossom-correct (The blossom algorithm is correct) {lean="none: a statement about the blossom algorithm, and Mathlib has no model of it"}
@alg:gmat-blossom returns a maximum matching $M$. The set $A$ of the odd vertices of its last forest is a barrier.
:::

::: proof
Each switch is along an augmenting path of $G$, by the lifting in the proof of @thm:gmat-shrinking, so $M$ grows by one edge. After at most $n/2$ rounds a round ends with an empty queue.

Look at the last forest. Each even vertex was scanned after it became even. So each edge at an even vertex $u$ goes to an odd vertex or into the blossom of $u$. Otherwise the later scan would have added a vertex, augmented or shrunk. So each shrunk even vertex, and each even vertex in no blossom, is a component of $G - A$. It has an odd number of vertices, since a blossom shrinks an odd number of parts with an odd number of vertices each.

In the shrunk forest, each odd vertex has one child, which is even. Each even vertex except a root has an odd parent. So the even vertices number $\lvert A \rvert$ plus the number of trees, and there is one tree for each free vertex. So $\operatorname{odd}(G - A) - \lvert A \rvert \ge n - 2\lvert M \rvert$. By @prop:gmat-deficiency-parity equality holds, and @cor:gmat-barrier-maximum shows that $M$ is maximum and $A$ is a barrier.
:::

A round scans each edge at most twice. A shrink takes time proportional to $n$ and removes at least two vertices of the shrunk graph, so a round has at most $n/2$ shrinks. One round takes time proportional to $n^2 + m$, and the algorithm time proportional to $n^3$. The test of `examples/D3/blossom` checks `Max` on 3000 random graphs with at most 12 vertices against a search over all matchings, and on 500 bipartite graphs against `examples/D1/matching`.

## The Gallai-Edmonds sets from one search

The last search also gives the sets of @thm:gmat-gallai-edmonds.

::: algorithm alg:gmat-gallai-edmonds (Gallai-Edmonds sets from a maximum matching)
1. grow the forest of @alg:gmat-blossom once from a maximum matching $M$; it finds no augmenting path
2. return $D$ = the even vertices, $A$ = the odd vertices, and $C$ = the vertices outside the forest
:::

Inside a blossom each vertex $c$ has an alternating path of even length to the base, along the even side, and with nested blossoms the same holds by induction. So each even vertex $v$ has an alternating path of even length from its root. The switch along it gives a maximum matching that misses $v$, so $v \in D$.

The odd vertices form a barrier $A'$. By @cor:gmat-barrier-maximum every maximum matching covers $A'$ and the vertices outside the forest. These vertices are matched among themselves and have no even neighbour, so they form the even components of $G - A'$. So $D$ is the set of even vertices. Each odd vertex has an even parent, so $A'$ is the set of the neighbours of $D$ outside $D$. In @fig:gmat-gallai-edmonds the search from $d_1$, missed by a maximum matching, returns the sets of the figure. The function `GallaiEdmonds` does this, and its test checks the four parts of @thm:gmat-gallai-edmonds on random graphs.

::: check chk:gmat-blossom
1. In @fig:gmat-alternating-tree, which vertices of the blossom closed by $b_1 b_3$ are odd before the shrink?
2. Why does a blossom have an odd number of vertices in each round, even after it absorbs other blossoms?
3. Lift the path $r\,u\,v_B\,h\,g\,f$ of @fig:gmat-shrink if $h$ were adjacent to $c_4$ in place of $c_1$.
:::
