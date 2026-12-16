---
title: Solutions
---

## Check yourself

::: answer chk:dig-basics
1. Vertex 1 must come first and vertex 4 last, so the orders are $1, 2, 3, 4$ and $1, 3, 2, 4$.
2. The left side of @eq:dig-degree-sum is 0 for every set $X$, so $a^{+}(X) = a^{-}(X)$.
3. Start at any vertex and follow arcs out of it as long as possible. No vertex repeats, since the graph has no directed cycle, so the walk stops after at most $n$ steps, at a sink. The last vertex of a topological order is also a sink.
:::

::: answer chk:dig-strong
1. The components are $\{1, 2, 3\}$, $\{4, 5\}$ and $\{6\}$. The condensation is the path $\{1, 2, 3\} \to \{4, 5\} \to \{6\}$, from the arcs $34$ and $56$.
2. If $D$ is strong, a path from a vertex of $X$ to a vertex outside $X$ uses an arc that leaves $X$. Conversely, let $R$ be the set of the vertices that $v$ reaches. No arc leaves $R$, so $R = V$. This holds for every $v$, so $D$ is strong.
3. $K_4$ and $K_{2,3}$ are connected and have no bridge, so they have strong orientations by @thm:dig-robbins. Every edge of $P_4$ is a bridge, so $P_4$ has none.
:::

::: answer chk:dig-tournaments
1. There are $2^3 = 8$ tournaments. Two of them are directed cycles, and the other 6 are transitive, one for each order of $1, 2, 3$.
2. Binary insertion tests 3 first. Vertex $v$ loses to 3, so it tests 4, and $v$ beats 4. So it gives $1 \to 2 \to 3 \to v \to 4$. The proof sees $v \to 1$ and puts $v$ in front: $v \to 1 \to 2 \to 3 \to 4$.
3. No. One vertex beats the other, and the loser cannot reach the winner.
:::

::: answer chk:dig-kings-scores
1. The partial sums of $(0, 2, 2, 2)$ are $0, 2, 4, 6 \ge 0, 1, 3, 6$, so it is a score sequence. For $(0, 0, 3, 3)$ the sum of the two smallest scores is $0 < 1$, so it is not.
2. Only 1 is a king, since no other vertex reaches 1 at all.
3. $\binom{5}{3} - 5 \binom{2}{2} = 10 - 5 = 5$.
:::

::: answer chk:dig-gallai-roy
1. Color the cycle $v_1 \dots v_5$ with $1, 2, 1, 2, 3$ and orient each edge from the smaller color to the larger. A path goes up in color, so $\ell(D) \le 2$, and $v_3 \to v_4 \to v_5$ has two arcs. If $\ell(D) = 1$, then @thm:dig-gallai-roy gives $\chi(C_5) \le 2$, which is false.
2. $P(C_4, -1) = (-2)^4 + (-2) = 14$, so $C_4$ has 14 acyclic orientations. Indeed, only 2 of the 16 orientations are directed cycles.
3. No path has two arcs, since its middle vertex would be neither a source nor a sink. So $\ell(D) \le 1$, $\chi(G) \le 2$, and $G$ is bipartite.
:::

::: answer chk:dig-de-bruijn
1. The eight words, read from each position around the end, are $000$, $001$, $010$, $101$, $011$, $111$, $110$ and $100$. These are all binary words of length 3.
2. It has $3^1 = 3$ vertices and $3^2 = 9$ arcs, three of them loops.
3. Yes. Vertex 1 has in-degree and out-degree 2, the others have 1 and 1, and the underlying graph is connected. An Euler circuit is $1 \to 2 \to 3 \to 1 \to 4 \to 1$.
:::

::: answer chk:dig-kernels
1. Decide from the end by @eq:dig-kernel-rule: 5 is in, 4 is out, 3 is in, 2 is out, 1 is in. The kernel is $\{1, 3, 5\}$.
2. A semi-kernel is independent, so it has at most one vertex, and the empty set fails. The set $\{1\}$ works: $3 \to 1$ and $2 \to 3 \to 1$. By symmetry each of the three vertices gives a semi-kernel, so it is not unique.
3. The graph has a sink, as in @chk:dig-basics, and each sink lies in the kernel.
:::

## Exercises

::: solution exr:dig-topological-count
If $D$ has a Hamiltonian path $v_1 \to \dots \to v_n$, every topological order puts $v_i$ before $v_{i+1}$, so it is $v_1, \dots, v_n$. Conversely, let $v_1, \dots, v_n$ be the only topological order. If $v_i v_{i+1}$ is not an arc for some $i$, swap $v_i$ and $v_{i+1}$. No arc goes from $v_{i+1}$ to $v_i$, so the new list is again a topological order, which is false. So all arcs $v_i v_{i+1}$ exist, and they form a Hamiltonian path.
:::

::: solution exr:dig-strong-components
The components are $\{1, 2\}$, $\{3, 4, 5\}$ and $\{6, 7, 8\}$, with the cycles $1 \to 2 \to 1$, $3 \to 4 \to 5 \to 3$ and $6 \to 7 \to 8 \to 6$. The condensation is the path $\{1, 2\} \to \{3, 4, 5\} \to \{6, 7, 8\}$, from the arcs $23$ and $46$. With the vertices renamed $0, \dots, 7$, `Strong` gives the sink component $\{6, 7, 8\}$ the number 0 and the source component the number 2.
:::

::: solution exr:dig-scores
The nine sequences that satisfy @eq:dig-landau are $(0, 1, 2, 3, 4)$, $(0, 1, 3, 3, 3)$, $(0, 2, 2, 2, 4)$, $(0, 2, 2, 3, 3)$, $(1, 1, 1, 3, 4)$, $(1, 1, 2, 2, 4)$, $(1, 1, 2, 3, 3)$, $(1, 2, 2, 2, 3)$ and $(2, 2, 2, 2, 2)$. By @exr:dig-strong-scores the strong ones are those whose partial sums before the last stay above $0, 1, 3, 6$: $(1, 1, 2, 3, 3)$, $(1, 2, 2, 2, 3)$ and $(2, 2, 2, 2, 2)$.
:::

::: solution exr:dig-transitive-triangle
A transitive tournament has no directed cycle at all, by @prop:dig-transitive. Conversely, let $T$ not be transitive. Then $u \to v$ and $v \to w$ for some $u, v, w$, but not $u \to w$. The vertices $u$ and $w$ are different, since the arcs $uv$ and $vu$ cannot both be there. So $w \to u$, and $u \to v \to w \to u$ is a directed cycle of length 3.
:::

::: solution exr:dig-count-n4
The transitive tournaments give $(0, 1, 2, 3)$, one for each of the $4! = 24$ orders. For $(1, 1, 1, 3)$, choose the vertex that beats all others and one of the 2 directed cycles on the rest: $4 \cdot 2 = 8$. For $(0, 2, 2, 2)$, choose the vertex that loses to all others in the same way: 8. The remaining $64 - 40 = 24$ tournaments have $(1, 1, 2, 2)$, since there are no other score sequences.
:::

::: solution exr:dig-unique-path
By @prop:dig-transitive the tournament comes from an order $v_1, \dots, v_n$, with $v_i \to v_j$ for $i < j$. Every arc goes forward in this order, so a directed path visits its vertices in increasing order. A path through all vertices is then $v_1 \to v_2 \to \dots \to v_n$, and this is a path. So there is exactly one. @exr:dig-topological-count gives the same result, since a Hamiltonian path of an acyclic graph is a topological order.
:::

::: solution exr:dig-de-bruijn-3-2
The vertices are the letters $0, 1, 2$, and $a \to b$ is an arc for all $a$ and $b$, a loop when $a = b$. An Euler circuit from 0 is
$$ 0 \to 0 \to 1 \to 0 \to 2 \to 1 \to 1 \to 2 \to 2 \to 0 , $$
and its last letters give the sequence $0\,1\,0\,2\,1\,1\,2\,2\,0$. Its nine words, read around the end, are $01, 10, 02, 21, 11, 12, 22, 20, 00$. `DeBruijn(3, 2)` returns this sequence.
:::

::: solution exr:dig-three-kings
First we prove the hint. Let $I$ be the set of the vertices that beat $u$, with $I$ not empty, and let $w$ be a king of the subtournament on $I$, by @thm:dig-landau-king. Then $w$ reaches each vertex of $I$ in at most two steps inside $I$. It beats $u$, and it reaches each vertex that $u$ beats along $w \to u \to x$. So $w$ is a king of $T$.

Now let $v$ be a king of $T$. Some vertex beats $v$, so the hint gives a king $w$ that beats $v$. Some vertex beats $w$, so the hint gives a king $x$ that beats $w$. Then $x \ne w$, and $x \ne v$ since $w$ beats $v$. So $v$, $w$ and $x$ are three kings.
:::

::: solution exr:dig-robbins-dfs
Every tree edge points away from $r$, so $r$ reaches every vertex. By @prop:conn-dfs-ancestor, each edge that is not in the tree joins a vertex to one of its ancestors, so it points to the ancestor. Let $v \ne r$, let $p$ be its parent, and let $S$ be the set of the descendants of $v$, with $v$ in $S$. The edge $vp$ is not a bridge, so some other edge joins $S$ to a vertex outside $S$. The only tree edge that leaves $S$ is $vp$, so this edge joins a descendant $x$ of $v$ to a proper ancestor $y$ of $v$. Then $v$ reaches $x$ along tree arcs and then $y$. So every vertex reaches a vertex nearer to the root, and by induction on the depth every vertex reaches $r$. So the orientation is strong.
:::

::: solution exr:dig-camion-direct
A strong tournament has no vertex that beats all others, since no other vertex could reach it. So $T$ is not transitive, and by @prop:dig-transitive it has a directed cycle. Let $C = v_0 \to v_1 \to \dots \to v_{k-1} \to v_0$ be a longest one, and suppose $k < n$. In a tournament every directed cycle has at least 3 vertices, so $k \ge 3$. If a vertex $x$ off $C$ beats one vertex of $C$ and loses to another, then $v_i \to x \to v_{i+1}$ for some $i$, and we can insert $x$ into $C$. Otherwise let $A$ be the vertices off $C$ that beat all of $C$, and $B$ those that lose to all of $C$. As in the proof of @thm:dig-moon, $A$ and $B$ are not empty, and some $b \in B$ beats some $a \in A$. Then $v_0 \to b \to a \to v_2 \to \dots \to v_{k-1} \to v_0$ is a cycle of length $k + 1$. Both cases contradict the choice of $C$, so $k = n$.
:::

::: solution exr:dig-strong-scores
Let $T$ not be strong. By the discussion after @thm:dig-moon, the strong components come in a line $T_1, \dots, T_k$ with $k \ge 2$. Let $T_k$ have $m < n$ vertices. Its vertices win only inside $T_k$, so their scores are at most $m - 1$ and add up to $\binom{m}{2}$. Every other vertex beats all of $T_k$, so its score is at least $m$. So the $m$ smallest scores belong to $T_k$, and $s_1 + \dots + s_m = \binom{m}{2}$.

Conversely, let $s_1 + \dots + s_k = \binom{k}{2}$ for some $k < n$, and let $X$ be the $k$ vertices with these scores. They win $\binom{k}{2}$ games among themselves, so they win no game against the other vertices. No arc leaves $X$, so $T$ is not strong.
:::

::: solution exr:dig-richardson-strong
Let $W_1$ and $W_2$ be walks from $r$ to $v$ whose lengths have different parities, and let $P$ be a walk from $v$ to $r$. Then $W_1 P$ and $W_2 P$ are closed walks, and one of them has odd length. A closed walk of odd length contains a directed cycle of odd length: if a vertex repeats inside it, it splits into two shorter closed walks, and one of them is odd. This contradicts the hypothesis.

So each vertex $v$ has a parity $p(v)$, the parity of every walk from $r$ to $v$, and $p(w) \ne p(v)$ for each arc $vw$. Let $K$ be the set of the vertices with $p(v) = 0$, which are those at even distance from $r$. No arc has both ends in $K$, so $K$ is independent. If $D$ has one vertex, $K = \{r\}$. Otherwise each vertex $v \notin K$ has an arc $vw$ out of it, since $D$ is strong, and $p(w) = 0$, so $w \in K$. So $K$ is a kernel.
:::

::: solution exr:dig-insertion-count
Fix the algorithm, and run it on the $n!$ transitive tournaments on the $n$ vertices. Its questions and their answers form a binary tree, and each input leads to a leaf. On a transitive tournament the only Hamiltonian path is the order of the tournament, by @exr:dig-unique-path. Different orders give different paths, so the $n!$ inputs end at $n!$ different leaves. A binary tree of depth $d$ has at most $2^d$ leaves, so $2^d \ge n!$ and $d \ge \log_2 n!$. Since $\log_2 n! = n \log_2 n - O(n)$, binary insertion is best possible up to the lower terms.
:::

::: solution exr:dig-robbins-paper
Robbins asks when the streets of a town can all be made one-way so that one can still drive from any place to any other. His answer is @thm:dig-robbins: exactly when no street is a bridge. His proof grows a strongly oriented part of the graph by adding paths with both ends in it, as the proof by ears here does.
:::

::: solution exr:dig-landau-paper
Landau studied the dominance relations among the members of a group of animals, such as the pecking order of hens, and asked which lists of numbers of wins can occur. His proof of the score theorem is longer than the one here. Many short proofs came later, and the proof by Hall's theorem is one of them. It turns the question into a matching of games to wins.
:::

::: solution exr:dig-semi-kernel-paper
Chvátal and Lovász find an independent set $S$ such that every vertex outside $S$ can be reached from $S$ by a path of length at most 2. Applied to the graph with all arcs reversed, this is @thm:dig-semi-kernel. Their induction removes a vertex together with the heads of the arcs out of it, which is our proof with the arcs reversed.
:::
