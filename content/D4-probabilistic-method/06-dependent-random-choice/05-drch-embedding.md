---
title: Embedding bipartite graphs
---

This section finds a copy of a sparse bipartite graph with the help of the set $U$ of @thm:drch-lemma. The map is greedy: one part of $H$ goes into $U$ in any way, and the other part goes into common neighborhoods, one vertex at a time.

::: lemma lem:drch-embedding (Embedding into a rich set) {lean="none: a greedy embedding of a bipartite graph; the proof is long"}
Let $H$ be a [[bipartite-graph|bipartite graph]] with parts $A$ and $B$, where $\lvert A \rvert = a$ and $\lvert B \rvert = b$, and let $r \ge 1$. Suppose that each vertex of $B$ has at most $r$ neighbors. Let $G$ be a graph with a set $U$ of vertices such that $\lvert U \rvert \ge \max(a, r)$ and every $r$ vertices of $U$ have at least $a + b$ common neighbors. Then $G$ contains $H$.
:::

::: proof
We build an injective map $f$ from $V(H)$ to $V(G)$ that sends each edge of $H$ to an edge of $G$. Since $\lvert U \rvert \ge a$, we can send $A$ into $U$ by any injective map. List $B$ as $b_1, \dots, b_b$, and map these vertices in this order.

At step $j$, let $S = f(N(b_j))$, the set of images of the neighbors of $b_j$. Then $S \subseteq U$ and $\lvert S \rvert \le r$. Since $\lvert U \rvert \ge r$, the set $S$ lies in a set $R$ of $r$ vertices of $U$. Each common neighbor of $R$ is a common neighbor of $S$, so $\lvert N(S) \rvert \ge \lvert N(R) \rvert \ge a + b$. So far $a + j - 1 < a + b$ vertices are used. So $N(S)$ has an unused vertex $w$, and we put $f(b_j) = w$.

The map $f$ is injective, since each step takes an unused vertex. Each edge of $H$ joins some $b_j$ to a vertex $x \in A$. Then $f(x) \in S$ and $f(b_j) \in N(S)$, so $f(x) f(b_j)$ is an edge of $G$.
:::

If $b_j$ has no neighbors, then $S = \emptyset$ and $N(S) = V(G)$. The proof still works: some $r$ vertices of $U$ have $a + b$ common neighbors, so $G$ has at least $a + b$ vertices. The condition $\lvert U \rvert \ge r$ is needed: by @pit:drch-small-u, a set with fewer than $r$ vertices has the property for no reason, and then $S$ need not have any common neighbors.

@fig:drch-embedding shows the lemma for the 6-cycle. Here $a = b = 3$ and $r = 2$, so each pair of $U$ needs $6$ common neighbors.

::: figure fig:drch-embedding {fig=d4-drch-embedding width=1}
(a) The 6-cycle $H$ as a bipartite graph, with $A = \{a_1, a_2, a_3\}$ and $B = \{b_1, b_2, b_3\}$. (b) A graph with a set $U = \{u_1, u_2, u_3\}$ and 8 more vertices $w_1, \dots, w_8$ on the bottom row, from left to right, in which each pair of $U$ has exactly 6 common neighbors. The map sends $a_i$ to $u_i$, and $b_1, b_2, b_3$ to $w_1, w_2, w_3$, the first unused common neighbors of the images of their neighbors.
:::

## The embedding as a program

The proof is an algorithm. It needs no search, since every choice of an unused common neighbor works.

::: algorithm alg:drch-embed (Greedy embedding)
1. send the $i$-th vertex of $A$ to the $i$-th vertex of $U$, and mark these vertices as used
2. for each vertex $b_j$ of $B$ in order: let $S$ be the set of images of the neighbors of $b_j$
3. send $b_j$ to the first unused vertex of $N(S)$, and mark it as used; if there is none, report failure
4. return the map
:::

The function `Embed` in `examples/D4/dependent` follows the steps. The graph $H$ is given by $a$ and by a list `hb`, in which `hb[j]` holds the neighbors in $A$ of the $j$-th vertex of $B$.

```go file=examples/D4/dependent/dependent.go region=embed
used := make([]bool, g.N)
f = make([]int, a+len(hb))
for i := 0; i < a; i++ {
    f[i] = u[i]
    used[u[i]] = true
}
s := []int{}
for j, nb := range hb {
    s = s[:0]
    for _, i := range nb {
        s = append(s, f[i])
    }
    found := false
    for _, w := range g.CommonNeighbors(s) {
        if !used[w] {
            f[a+j], used[w], found = w, true, true
            break
        }
    }
    if !found {
        return nil, false
    }
}
```

The tests run `Choose` and then `Embed` on $G(60, 0.7)$ (seed 3) for $K_{3,3}$, $Q_3$ and the 1-subdivision of $K_5$, and check that each map is injective and sends edges to edges. A last test checks that `Embed` reports failure for $K_{2,2}$ and a pair $U$ with one common neighbor.

The proof uses a little less than $a + b$ common neighbors. At step $j$ only $a + j - 1$ vertices are used, and the vertices of $S$ among them are not common neighbors of $S$. @exr:drch-embedding-tight shows that $a + b - 1$ common neighbors are enough.

::: check chk:drch-embedding
1. Where does the proof of @lem:drch-embedding use that $\lvert U \rvert \ge r$?
2. Which vertices of $G$ can be the image of $b_j$, and why is the choice of $f$ on $A$ free?
3. In @fig:drch-embedding, why is $b_3$ sent to $w_3$ and not to $w_2$?
:::
