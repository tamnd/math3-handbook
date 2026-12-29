---
title: The cuckoo graph
---

Pagh and Rodler found a dynamic table with a lookup time of $O(1)$ in the worst case and simple insertions [@paghrodler2004]. It uses two tables $T_1$ and $T_2$, each with $r$ cells, and two hash functions $h_1, h_2 \colon U \to \{0, \dots, r - 1\}$. Each key $x$ lives in cell $h_1(x)$ of $T_1$ or in cell $h_2(x)$ of $T_2$, and each cell holds at most one key. A lookup of $x$ reads these two cells only. This section asks when a set of keys can be placed in this way.

::: definition def:hash-cuckoo-graph (Cuckoo graph) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $S$ be a finite set of keys, and let $h_1, h_2 \colon S \to \{0, \dots, r - 1\}$. The **cuckoo graph** of $S$ is the [[bipartite-graph|bipartite]] [[multigraph]] with the $2r$ vertices $(1, i)$ and $(2, i)$ for $0 \le i \le r - 1$, and with one edge for each key $x \in S$. The edge of $x$ joins $(1, h_1(x))$ and $(2, h_2(x))$. The vertex $(j, i)$ stands for cell $i$ of $T_j$.
:::

Two keys with $h_1(x) = h_1(y)$ and $h_2(x) = h_2(y)$ give two parallel edges. A placement chooses one end of each edge, the cell of the key, and it is valid if no vertex is chosen twice. So it is an orientation of the edges in which every vertex has at most one incoming edge.

@fig:hash-cuckoo-graph shows a cuckoo graph with $r = 5$ and the keys $A, \dots, F$. Here
$$ (h_1, h_2)(A, B, C, D, E, F) = \bigl((0,1), (0,2), (1,1), (1,3), (0,1), (1,2)\bigr) . $$
The keys $A, \dots, E$ form one [[connected-component|component]] with $5$ vertices and $5$ edges, and the dashed key $F$ adds a sixth edge.

::: figure fig:hash-cuckoo-graph {fig=d15-hash-cuckoo-graph width=0.5}
The cuckoo graph of six keys with $r = 5$. The left column is $T_1$ and the right column is $T_2$, cell $0$ at the top. The keys $A$ to $E$ form one component with $5$ vertices and $5$ edges, whose only cycle is made by the parallel edges $A$ and $E$. The dashed key $F$ would give $6$ edges on the same $5$ vertices. The hollow cells have no edge.
:::

::: proposition prop:hash-cuckoo-placeable (When the keys can be placed) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
The keys of $S$ have a valid placement exactly when every connected component of the cuckoo graph has at most as many edges as vertices.
:::

::: proof
Suppose that a valid placement exists, and let $K$ be a component with $e$ edges and $v$ vertices. Each edge of $K$ points to a vertex of $K$, and no vertex receives two edges. So $e \le v$.

Conversely, let every component $K$ have $e \le v$. A connected graph with $v$ vertices has at least $v - 1$ edges, so $e = v - 1$ or $e = v$. If $e = v - 1$, then $K$ is a tree. Choose a root, and point each edge away from the root. Then every vertex other than the root receives exactly the edge from its parent, and the root receives none. If $e = v$, then $K$ has exactly one cycle $Z$, since a spanning tree of $K$ leaves out exactly one edge. Removing the edges of $Z$ leaves trees, each attached to $Z$ at one vertex. Point the edges of $Z$ around the cycle in one direction, and point the edges of each tree away from its vertex on $Z$. Then each vertex of $Z$ receives one edge of $Z$, and each other vertex receives the edge from its parent. In both cases no vertex receives two edges.
:::

In @fig:hash-cuckoo-graph the keys $A, \dots, E$ can be placed, and with $F$ they cannot. A component with more edges than vertices contains a small witness. A theta graph consists of two vertices joined by three paths with no common inner vertex. A dumbbell consists of two cycles with no common vertex, joined by a path, or two cycles with exactly one common vertex. Both have one more edge than vertices. For $F$ the witness is a theta: the vertices $(1, 0)$ and $(2, 1)$ are joined by the paths $A$, $E$ and $B, F, C$.

::: lemma lem:hash-cuckoo-witness (Witnesses of failure) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $K$ be a connected multigraph with no loops, let $T$ be a spanning tree of $K$, and let $e_1 \ne e_2$ be edges of $K$ not in $T$. Then $T \cup \{e_1, e_2\}$ contains a theta graph or a dumbbell that contains $e_1$.
:::

::: proof
For $j = 1, 2$, let $C_j$ be the cycle formed by $e_j$ and the path of $T$ between the ends of $e_j$. If $C_1$ and $C_2$ have no common vertex, let $P$ be a shortest path in $T$ from a vertex of $C_1$ to a vertex of $C_2$. No inner vertex of $P$ lies on $C_1$ or $C_2$, so $C_1 \cup P \cup C_2$ is a dumbbell.

Otherwise, $C_1$ and $C_2$ share a vertex. The edge $e_2$ is not on $C_1$, since $C_1$ consists of $e_1$ and edges of $T$. Walk along $C_2$ from $e_2$ in both directions until the first vertex of $C_1$ is reached. This gives a path $P \subseteq C_2$ that contains $e_2$, with ends $u$ and $w$ on $C_1$ and no inner vertex on $C_1$. If $u \ne w$, then $C_1$ consists of two paths from $u$ to $w$, and $P$ is a third one, so $C_1 \cup P$ is a theta graph. If $u = w$, then $P = C_2$ and $C_2$ meets $C_1$ only in $u$, so $C_1 \cup C_2$ is a dumbbell. In all cases the graph contains $C_1$, and so it contains $e_1$.
:::

From now on, $h_1$ and $h_2$ are fully random: the $2n$ values $h_1(x)$ and $h_2(x)$, for $x \in S$, are independent and uniform on $\{0, \dots, r - 1\}$. We write $q = n/r$, so that $q \le 1/(1 + \varepsilon) < 1$ if $r \ge (1 + \varepsilon)n$. A path of length $\ell$ in the cuckoo graph is a sequence of distinct keys $x_1, \dots, x_\ell$ and distinct vertices $w_0, \dots, w_\ell$ such that the edge of $x_j$ joins $w_{j-1}$ and $w_j$.

::: lemma lem:hash-cuckoo-paths (Paths and witnesses are rare) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $S$ have $n$ keys, let $h_1$ and $h_2$ be fully random, and let $q = n/r$.

1. For fixed vertices $w$ and $w'$ and $\ell \ge 1$, the probability that a path of length $\ell$ goes from $w$ to $w'$ is at most $q^\ell/r$. For $w = w'$ the same bound holds for a cycle of length $\ell$ through $w$.
2. Fix a key $x \in S$, and condition on the values $h_1(x)$ and $h_2(x)$. For a vertex $w$ that is a function of these values, the conditional probability that a path of length $\ell$ starts at $w$ and does not use $x$ is at most $q^\ell$.
3. If $r \ge (1 + \varepsilon)n$, the probability that some component of the cuckoo graph has more edges than vertices is at most
$$ \frac{2}{r}\sum_{s \ge 1} s^2 q^s = \frac{2q(1 + q)}{r(1 - q)^3} \le \frac{2(2 + \varepsilon)(1 + \varepsilon)}{\varepsilon^3 r} . $$
4. If $r \ge (1 + \varepsilon)n$, then for each fixed key $x \in S$, the probability that the component of the edge of $x$ has more edges than vertices is at most
$$ \frac{2}{r^2}\sum_{s \ge 1} s^4 q^{s-1} = \frac{2(1 + 11q + 11q^2 + q^3)}{r^2(1 - q)^5} \le \frac{48(1 + \varepsilon)^5}{\varepsilon^5 r^2} . $$
:::

::: proof
All four parts use the union bound (@thm:union-bound) over lists of keys and vertices. Fix distinct keys $x_1, \dots, x_k$ and a list of required ends for their edges, one vertex of each side for each key. Each key has its required ends with probability $r^{-2}$, since $h_1$ and $h_2$ must take given values. The keys are independent, so all of them have their required ends with probability $r^{-2k}$. A required edge inside one side has probability $0$, and this only helps.

*Part 1.* A path from $w$ to $w'$ of length $\ell$ is fixed by the keys $x_1, \dots, x_\ell$, at most $n^\ell$ lists, and the inner vertices $w_1, \dots, w_{\ell-1}$. The sides alternate along the path, so the side of each inner vertex is fixed by the side of $w$, and there are at most $r^{\ell-1}$ lists of inner vertices. So the probability is at most $n^\ell r^{\ell-1} r^{-2\ell} = q^\ell/r$. A cycle through $w$ is the case $w' = w$.

*Part 2.* Given $h_1(x)$ and $h_2(x)$, the vertex $w$ is fixed, and the values of the other keys are still independent and uniform. Now the end $w_\ell$ is free as well, so there are at most $n^\ell r^\ell$ lists, and the probability is at most $n^\ell r^\ell r^{-2\ell} = q^\ell$.

*Part 3.* By @lem:hash-cuckoo-witness, applied to a spanning tree of a component with $e \ge v + 1$, which leaves out $e - v + 1 \ge 2$ edges, the graph contains a theta graph or a dumbbell. Such a graph with $s$ edges has $s - 1$ vertices. We describe it by a shape and then by keys and vertices. A theta graph has three paths of lengths $a, b, c \ge 1$ with $a + b + c = s$, so there are $\binom{s-1}{2}$ shapes. A dumbbell has cycles of lengths $a, b \ge 1$ and a path of length $c \ge 0$ with $a + b + c = s$, so there are $\binom{s}{2}$ shapes. In all there are $\binom{s-1}{2} + \binom{s}{2} = (s - 1)^2$ shapes of size $s$. Given the shape, we list its edges and vertices in a fixed order. We choose the keys in at most $n^s$ ways, the side of the first vertex in $2$ ways, which fixes all sides, and the vertices in at most $r^{s-1}$ ways. So the probability that a witness of size $s$ exists is at most
$$ (s - 1)^2 \cdot 2 n^s r^{s-1} r^{-2s} \le \frac{2}{r} s^2 q^s . $$
Summing over $s$ and using $\sum_{s \ge 1} s^2 q^s = q(1 + q)/(1 - q)^3$ gives the first bound. This function of $q$ increases on $(0, 1)$. At $q = 1/(1 + \varepsilon)$ we have $1 - q = \varepsilon/(1 + \varepsilon)$, and the value is $(2 + \varepsilon)(1 + \varepsilon)/\varepsilon^3$.

*Part 4.* Let $K$ be the component of the edge of $x$, with $e \ge v + 1$. We find a connected subgraph $H'$ of $K$ that contains $x$ and has one more edge than vertices. If $x$ is not a bridge of $K$, then $K$ minus the edge of $x$ is connected and has a spanning tree $T$. Then $x$ and at least one more edge are not in $T$, and @lem:hash-cuckoo-witness with $e_1 = x$ gives a theta graph or a dumbbell $H' \ni x$. If $x$ is a bridge, take any witness $H$ in $K$. If $x \in H$, let $H' = H$. Otherwise $H$ lies on one side of the bridge. Let $Q$ be a shortest path on that side from $H$ to the end of $x$ there. Then $H' = H \cup Q \cup \{x\}$ adds as many edges as vertices to $H$, since the other end of $x$ is on the other side.

So $H'$ is either a witness of size $s$ that contains $x$, or a witness of size $j \le s - 1$ with a tail of $s - j$ edges that ends with the edge of $x$. The number of shapes is at most $s(s - 1)^2$ in the first case, for the position of $x$. It is at most $\sum_{j=2}^{s-1} (j - 1)^2 (j - 1)$ in the second case, for the shape of $H$ and the vertex where the tail starts. The sum is $\bigl((s - 2)(s - 1)/2\bigr)^2 \le s^4/4$, and $s(s - 1)^2 \le s^3 \le \frac{3}{4}s^4$ for $s \ge 2$. So there are at most $s^4$ shapes. The key $x$ is fixed, so we choose only $s - 1$ keys, in at most $n^{s-1}$ ways. With $2r^{s-1}$ choices of vertices, the probability for size $s$ is at most
$$ s^4 \cdot 2 n^{s-1} r^{s-1} r^{-2s} = \frac{2}{r^2} s^4 q^{s-1} . $$
The sum is $\sum_{s \ge 1} s^4 q^{s-1} = (1 + 11q + 11q^2 + q^3)/(1 - q)^5$. Its numerator is at most $24$, and $(1 - q)^{-5} \le (1 + \varepsilon)^5/\varepsilon^5$.
:::

The closed forms of the two series follow from $\sum_{s \ge 0} q^s = 1/(1 - q)$ by differentiating and multiplying by $q$. Part 3 says that all $n$ keys can be placed with probability $1 - O(1/n)$. This is the right order: three keys that share both cells already make a witness, and this happens with probability of order $1/n$ (@exr:hash-cuckoo-tight). Part 4 is smaller by a factor $1/r$, because the edge of one given key must lie in the witness, and the next section needs this.

::: pitfall pit:hash-cuckoo-placeable (Placeable is not the same as easy to insert)
@prop:hash-cuckoo-placeable says when a placement exists, not that the insertion algorithm of the next section finds it quickly. That algorithm may also give up and rehash, even though a placement exists.
:::

::: check chk:hash-cuckoo-graph

1. In @fig:hash-cuckoo-graph, how many edges and vertices has the component of $D$ without $F$, and with $F$?
2. Give a valid orientation for a cycle of length $4$ with one extra edge hanging from one of its vertices.
3. Why do the bounds of @lem:hash-cuckoo-paths need $q < 1$?
:::
