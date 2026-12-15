---
title: Solutions
---

## Check yourself

::: answer chk:gmat-odd-components
1. For $K_{1,3}$, $\nu = 1$, and $S$ the center gives $3 - 1 = 2$, so $\operatorname{def} = 2$. For $P_5$, $\nu = 2$ and $\operatorname{def} = 1$, from $S = \emptyset$.
2. The switch removes $ab$ and $cd$ and adds $rd$, $cb$ and $af$. The new matching $\{rd, bc, af\}$ covers all six vertices.
3. The $n - \lvert S \rvert$ vertices of $G - S$ split into the components. The even components have an even total, so $\operatorname{odd}(G - S) \equiv n - \lvert S \rvert \equiv \lvert S \rvert \pmod 2$.
:::

::: answer chk:gmat-tutte
1. The two odd components become one component with an even number of vertices. The other components do not change.
2. The vertex $d$ is not $a$ or $c$, since both of them are adjacent to $b$. So the edge of $M_1$ at $d$ is not $ac$, and it is an edge of $G^*$ different from $ac$.
3. Take two copies of $K_4$ with one edge $uv$ removed. Add a vertex $z$ adjacent to $u$ and $v$ in each copy, and join the two vertices $z$ by an edge, the bridge. A perfect matching takes the bridge and, in each copy, two edges that join $u$ and $v$ to the other two vertices.
:::

::: answer chk:gmat-tutte-berge
1. The value is $\nu = 1$. The center $S$ gives $\operatorname{def}_G(S) = k - 1 = (k + 1) - 2$, so it is a barrier.
2. The matching $\{s_1 u_3, s_2 u_2, s_3 a, bc, de, gh\}$ has 6 edges and misses $u_1$.
3. This is the second part of @cor:gmat-barrier-maximum: each vertex of $S$ is matched into an odd component.
:::

::: answer chk:gmat-factor-critical
1. For $C_5$: $P_0 = v_1$ and the closed ear $P_1 = C_5$. For $K_5$: $P_0 = 1$, the closed ear $1\,2\,3\,1$, the closed ear $1\,4\,5\,1$, and the six other edges as ears of length 1.
2. The graph $G - w$ has the perfect matching $\{xp, qy, st\}$, and $G - t$ has $\{ws, xp, qy\}$.
3. Let $v$ have the only neighbour $u$, and let $w$ be a third vertex. In $G - u$ the vertex $v$ is isolated, so $G - u$ has no perfect matching.
:::

::: answer chk:gmat-gallai-edmonds
1. For $K_{1,3}$: $D$ is the set of leaves, $A$ the center, and $C = \emptyset$. For $P_4$: $D = A = \emptyset$ and $C$ is all of $P_4$, since $P_4$ has a perfect matching.
2. Here $n = 9$, $c(D) = 2$ and $\lvert A \rvert = 1$, so $\nu = (9 - 2 + 1)/2 = 4$.
3. The matching $\{a_1 d_4, a_2 d_5, d_1 d_3, c_1 c_2, c_3 c_4\}$ has 5 edges and misses $d_2$.
:::

::: answer chk:gmat-blossom
1. The cycle is $r\,a_1\,b_1\,b_3\,a_3\,b_2\,a_2\,r$, and its odd vertices are $a_1$, $a_2$ and $a_3$. They become even after the shrink.
2. A blossom is an odd cycle of the shrunk graph. Each of its vertices stands for an odd number of vertices of $G$, by induction, and an odd sum of odd numbers is odd.
3. The path enters $B$ at $c_4$. The side of even length from $b$ to $c_4$ is $b\,c_1\,c_2\,c_3\,c_4$, so the lifted path is $r\,u\,b\,c_1\,c_2\,c_3\,c_4\,h\,g\,f$.
:::

::: answer chk:gmat-gallai-identities
1. For $P_5$: $\alpha = 3$, $\beta = 2$, $\nu = 2$ and $\beta' = 3$. Both sums are 5.
2. Any one edge of a triangle has its two ends covered by the other two edges, so it can be removed.
3. Each leaf needs its own edge, so $\beta' = k$. Also $\nu = 1$, and $1 + k = n$.
:::

## Exercises

::: solution exr:gmat-tutte-small
1. $\nu = 1$, and the center is a barrier with $\operatorname{def} = 4 - 1 = 3$.
2. $\nu = 3$, and $\emptyset$ is a barrier with $\operatorname{def} = 1$.
3. $\nu = 3$: the joining edge and one edge in each triangle. The graph has a perfect matching, so $\operatorname{def} = 0$ and $\emptyset$ is a barrier.
4. $\nu = 5$, and $\{s, t\}$ is a barrier: $G - \{s, t\}$ has the four odd components $abc$, $def$, $hij$ and $g$, so $\operatorname{def} = 4 - 2 = 2$.
5. $\nu = 2$, and the side with two vertices is a barrier with $\operatorname{def} = 5 - 2 = 3$.

`Max` returns the sizes, and `Odd` of each barrier gives $\nu = (n - \operatorname{odd} + \lvert S \rvert)/2$. `GallaiEdmonds` returns the barrier $A$ in each case.
:::

::: solution exr:gmat-find-barrier
Every edge of $T$ has the end $b$ or $d$, so a matching has at most two edges, and $\{ab, de\}$ has two. So $\nu(T) = 2$. The set $\{b, d\}$ leaves the five single vertices $a$, $f$, $c$, $e$ and $g$, so $\operatorname{def}_T(\{b, d\}) = 3 = 7 - 2 \cdot 2$. It is a barrier.

In @fig:gmat-gallai-edmonds, $n = 11$ and $\nu = 5$, so $\operatorname{def} = 1$. The graph is connected and odd, so $\operatorname{def}(\emptyset) = 1$. The graph minus $a_1$ has the odd components $d_1 d_2 d_3$ and the other seven vertices, so the value is $2 - 1 = 1$. The graph minus $a_1$ and $a_2$ has the odd components $d_1 d_2 d_3$, $d_4$ and $d_5$ and the even component $C$, so the value is $3 - 2 = 1$.
:::

::: solution exr:gmat-ge-path-star
For $n$ even, $P_n$ has a perfect matching, so $C$ is all of $P_n$. For $n$ odd, number the vertices $1, \dots, n$. The graph $P_n - v$ has a perfect matching exactly when $v$ is odd, since then both parts have an even number of vertices. So $D$ is the set of odd positions, $A$ the set of even positions, and $C = \emptyset$. For $K_{1,k}$ with $k \ge 2$, every maximum matching has one edge, and it misses every leaf but one. The center is always covered. So $D$ is the set of leaves and $A$ is the center.
:::

::: solution exr:gmat-tree-unique
Let $M$ and $M'$ be perfect matchings of a tree. Each vertex has degree 0 or 2 in $M \mathbin{\triangle} M'$, so its edges form disjoint cycles. A tree has no cycles, so $M \mathbin{\triangle} M' = \emptyset$ and $M = M'$.
:::

::: solution exr:gmat-petersen-minus
Number the outer cycle $0, \dots, 4$, the spokes $i \,(i + 5)$, and the inner cycle $5\,7\,9\,6\,8\,5$. By @thm:match-petersen, $P$ has a perfect matching, so $\nu(P - v) \ge 4$, and $P - v$ has 9 vertices, so $\nu(P - v) = 4$.

The Petersen graph has diameter 2. Its automorphisms carry each edge to each other edge, and each pair at distance 2 to each other such pair. If $u$ and $v$ are adjacent, take a perfect matching of $P$ and an automorphism that carries one of its edges to $uv$. The image minus $uv$ is a perfect matching of $P - u - v$. For $u = 0$ and $v = 2$, the matching $\{1\,6, 3\,4, 5\,8, 7\,9\}$ is perfect in $P - u - v$.
:::

::: solution exr:gmat-edge-through
Let $G' = G - x - y$ and let $S' \subseteq V(G')$. Put $S = S' \cup \{x, y\}$. As in the proof of @cor:gmat-petersen-again, each odd component of $G - S$ sends at least 3 edges to $S$. The vertices of $S$ have at most $3\lvert S \rvert$ edge ends, and the edge $xy$ uses two of them inside $S$. So $3 \operatorname{odd}(G - S) \le 3\lvert S \rvert - 2$, and $\operatorname{odd}(G - S) \le \lvert S \rvert - 1$. The graph $G$ has an even number of vertices, so $\operatorname{odd}(G - S)$ and $\lvert S \rvert$ have the same parity, and $\operatorname{odd}(G - S) \le \lvert S \rvert - 2$. Since $G' - S' = G - S$, this is $\operatorname{odd}(G' - S') \le \lvert S' \rvert$. By @thm:gmat-tutte, $G'$ has a perfect matching, and with $xy$ it is a perfect matching of $G$.
:::

::: solution exr:gmat-blossom-run
Round 1: the roots are 1, 2 and 3. The vertex 1 scans 2, which is even in another tree. The switch gives $M = \{12, 45, 67, 89\}$.

Round 2: the root is 3, the only free vertex. It scans 2, 4 and 7. They become odd, and 1, 5 and 6 become even. The vertex 1 scans only its partner. The vertex 5 scans 6, which is even in its own tree. The paths up from 5 and 6 meet at 3, so the blossom $3\,4\,5\,6\,7$ with the base 3 is shrunk, and 4 and 7 become even. The vertex 6 scans only vertices of the blossom. The vertex 4 scans 8, which becomes odd, and 9 becomes even. The vertices 7 and 9 add nothing, and the queue is empty.

The odd vertices give $A = \{2, 8\}$, and $\nu = 4$. The graph $G - A$ has the odd components $\{1\}$, $\{3, 4, 5, 6, 7\}$ and $\{9\}$. So $\operatorname{def}(A) = 3 - 2 = 1 = 9 - 2 \cdot 4$, and @eq:gmat-tutte-berge holds.
:::

::: solution exr:gmat-cube-gallai
The cube $Q_3$ is bipartite with two sides of 4 vertices, and it has a perfect matching. So $\nu = 4$, $\beta = 4$ by Kőnig's theorem, $\alpha = 8 - 4 = 4$ and $\beta' = 8 - 4 = 4$.

The Petersen graph has a perfect matching, so $\nu = 5$ and $\beta' = 5$. An independent set has at most 2 vertices on the outer 5-cycle and at most 2 on the inner one, and $\{0, 2, 8, 9\}$ is independent. So $\alpha = 4$ and $\beta = 10 - 4 = 6$.
:::

::: solution exr:gmat-factor-critical-condition
Let $G$ be factor-critical, $S$ nonempty and $v \in S$. By @thm:gmat-tutte for $G - v$, $\operatorname{odd}(G - S) = \operatorname{odd}((G - v) - (S - v)) \le \lvert S \rvert - 1$. Conversely, let the condition hold and let $v$ be a vertex. For $S' \subseteq V(G - v)$, put $S = S' \cup \{v\}$. Then $\operatorname{odd}((G - v) - S') = \operatorname{odd}(G - S) \le \lvert S' \rvert$, so $G - v$ has a perfect matching by @thm:gmat-tutte.
:::

::: solution exr:gmat-tutte-berge-from-tutte
By @prop:gmat-deficiency-parity, $d \equiv n \pmod 2$, so $G'$ has the even number $n + d$ of vertices. Let $S' \subseteq V(G')$. If $S'$ misses a new vertex, that vertex is adjacent to all others, so $G' - S'$ is connected or empty. Its number of vertices has the parity of $n + d - \lvert S' \rvert$, which is that of $\lvert S' \rvert$. If it is odd, then $\lvert S' \rvert \ge 1$, and $\operatorname{odd}(G' - S') \le 1 \le \lvert S' \rvert$. Otherwise $\operatorname{odd}(G' - S') = 0$. If $S'$ contains all new vertices, let $S = S' \cap V(G)$. Then $G' - S' = G - S$, and $\operatorname{odd}(G - S) \le \lvert S \rvert + d = \lvert S' \rvert$ by the definition of $d$.
:::

::: solution exr:gmat-factor-critical-ears
Let $P$ have the ends $x$ and $y$ in $H$, with $x = y$ for a closed ear, and the inner vertices $p_1, \dots, p_{2k}$ in order from $x$. Let $v$ be a vertex of $H \cup P$. If $v \in H$, a perfect matching of $H - v$ with the edges $p_1 p_2, \dots, p_{2k-1} p_{2k}$ works. If $v = p_i$ with $i$ odd, take $p_1 p_2, \dots, p_{i-2} p_{i-1}$ and $p_{i+1} p_{i+2}, \dots, p_{2k-2} p_{2k-1}$, the edge $p_{2k} y$, and a perfect matching of $H - y$. If $i$ is even, take $x p_1$, $p_2 p_3, \dots, p_{i-2} p_{i-1}$ and $p_{i+1} p_{i+2}, \dots, p_{2k-1} p_{2k}$, and a perfect matching of $H - x$.
:::

::: solution exr:gmat-stability
Every maximum matching $M$ of $G$ covers $a$, as $a \notin D(G)$. Without its edge at $a$, $M$ is a matching of $G - a$ with $\nu(G) - 1$ edges. A matching of $G - a$ with $\nu(G)$ edges would be a maximum matching of $G$ that misses $a$. So $\nu(G - a) = \nu(G) - 1$. This argument applied to an $M$ that misses $v \in D(G)$ shows that $v \in D(G - a)$.

Now let $v \in D(G - a)$, and take $M'$, $b$ and $N$ as in the hint. If $b = v$ we are done. If $M'$ misses $b$, then $M' + ab$ is a maximum matching of $G$ that misses $v$. Otherwise $b$ is the end of a path $Q$ in $M' \mathbin{\triangle} N$ that starts with an edge of $M'$. If $Q$ had an odd number of edges, $N \mathbin{\triangle} Q$ would be a matching larger than $N$. So $Q$ is even, and its other end $z$ is missed by $M'$. If $z = a$, then $N \mathbin{\triangle} Q$ would be a maximum matching of $G$ that misses $a$. So $Q$ avoids $a$. If $z \ne v$, then $(M' \mathbin{\triangle} Q) + ab$ is a maximum matching of $G$ that misses $v$. If $z = v$, then $N \mathbin{\triangle} Q$ is one. In all cases $v \in D(G)$.

So $D(G - a) = D(G)$. A vertex of $G - a$ is in $A(G - a)$ exactly when it is outside $D$ with a neighbour in $D$, so $A(G - a) = A(G) - a$, and the rest is $C(G)$.
:::

::: solution exr:gmat-dulmage-mendelsohn
1. By @thm:gmat-gallai-edmonds each component of $G[D]$ is factor-critical. A bipartite factor-critical graph is a single vertex, so $D$ is independent.
2. An edge inside $D$ does not exist, and no edge joins $D$ to $C$. An edge inside $C$ has one end in $C \cap X$. All other edges have an end in $A$. So $A \cup (C \cap X)$ is a vertex cover. The graph $G[C]$ has a perfect matching, and each edge has one end in $X$, so $\lvert C \cap X \rvert = \lvert C \rvert / 2$. Since $c(D) = \lvert D \rvert$, part 3 of @thm:gmat-gallai-edmonds gives $\nu = (\lvert A \rvert + \lvert C \rvert + \lvert A \rvert)/2 = \lvert A \rvert + \lvert C \cap X \rvert$. So $\beta \le \nu$, and $\nu \le \beta$ holds always.
:::

::: solution exr:gmat-nested-blossoms
Use induction on the shrinks. A new blossom is an odd cycle $X_1, \dots, X_{2k+1}$ in the shrunk graph, and each $X_j$ is a vertex of $G$ or, by induction, a set that induces a factor-critical subgraph. Let $x \in X_i$. Go round the cycle from $X_{i+1}$ and pair $X_{i+1}$ with $X_{i+2}$, $X_{i+3}$ with $X_{i+4}$, and so on. For each pair take an edge of $G$ that gives the edge of the cycle. Each $X_j$ with $j \ne i$ meets exactly one chosen edge, at a vertex $w_j$. Add a perfect matching of $X_j - w_j$ for each $j \ne i$ and of $X_i - x$. The result is a perfect matching of the union minus $x$. This agrees with part 1 of @thm:gmat-gallai-edmonds, since the final blossoms are the components of $G[D]$.
:::

::: solution exr:gmat-tutte-matrix
Write $\det T = \sum_\sigma \operatorname{sgn}(\sigma) \prod_i T_{i \sigma(i)}$. A term is nonzero only if $i\,\sigma(i)$ is an edge for all $i$. Let $\sigma$ give a nonzero term and have an odd cycle. It has no fixed points, since $T_{ii} = 0$, so its odd cycles have length at least 3. Let $\sigma'$ run backward the odd cycle that contains the smallest vertex on an odd cycle. Then $\sigma'$ has the same cycle type and sign, and $\sigma'' = \sigma$. Its product has the same variables, and each of the odd number of entries on the cycle changes sign, so the two terms cancel. The terms that remain come from $\sigma$ with only even cycles. Every other edge of each even cycle gives a perfect matching. So if $G$ has no perfect matching, $\det T = 0$.

Conversely, let $M$ be a perfect matching, and let $\sigma_M$ swap the ends of each edge of $M$. Its term is $\pm \prod_{e \in M} x_e^2$. A permutation with this monomial uses each edge $ij$ of $M$ twice, as $\sigma(i) = j$ and $\sigma(j) = i$. So $\sigma_M$ is the only one, and the monomial has the coefficient $\pm 1$ in $\det T$.
:::

::: solution exr:gmat-anderson
Use induction on $n$. Tutte's condition with $S = \emptyset$ makes $n$ even, so $\operatorname{odd}(G) = 0$, and a largest $S$ exists. If $G$ has a vertex, then $S \ne \emptyset$, since $S = \emptyset$ with no even components leaves no vertices. By the parity of @prop:gmat-deficiency-parity, $\operatorname{odd}(G - S') \equiv \lvert S' \rvert$ for all $S'$.

If $G - S$ had an even component $K$, take $v \in K$ and $S' = S \cup \{v\}$. Then $K - v$ is odd and has an odd component, so $\operatorname{odd}(G - S') \ge \lvert S \rvert + 1 = \lvert S' \rvert$. With Tutte's condition this is equality, and $S$ was not largest.

Let $K$ be an odd component and $v \in K$. If $K - v$ fails Tutte's condition for some $T$, then $\operatorname{odd}(K - v - T) \ge \lvert T \rvert + 2$ by parity. For $S' = S \cup \{v\} \cup T$, $\operatorname{odd}(G - S') \ge \lvert S \rvert - 1 + \lvert T \rvert + 2 = \lvert S' \rvert$, so again $S$ was not largest. So $K - v$ satisfies Tutte's condition, and by induction it has a perfect matching. So $K$ is factor-critical.

Let $H$ be the bipartite graph between the odd components and $S$, with $K$ adjacent to $s$ when $s$ has a neighbour in $K$. A set $\mathcal{K}$ of components with neighbours $N \subseteq S$ consists of odd components of $G - N$. So $\lvert \mathcal{K} \rvert \le \operatorname{odd}(G - N) \le \lvert N \rvert$, and Hall's theorem matches all components into $S$. The two sides have $\lvert S \rvert$ elements, so this is a perfect matching. Match each $K$ to its vertex of $S$ by an edge with the end $v_K \in K$, and add a perfect matching of each $K - v_K$.
:::

::: solution exr:gmat-blocks
Let $G$ be factor-critical, let $B$ be a block, and let $v \in B$. For a cut vertex $c \ne v$ of $G$ in $B$, let $G_c$ be $c$ together with the vertices that $c$ separates from $B - c$. Let $M_v$ and $M_c$ be perfect matchings of $G - v$ and $G - c$. The vertices of $G_c - c$ have no neighbours outside $G_c$. In $M_c$ they are matched among themselves, so $\lvert G_c \rvert$ is odd. If $M_v$ matched $c$ into $G_c$, then $G_c$ would be matched within itself and $\lvert G_c \rvert$ would be even. So $M_v$ matches each vertex of $B - v$ to a vertex of $B$, and its edges in $B$ form a perfect matching of $B - v$. A factor-critical graph is connected, as shown in @sec:gmat-factor-critical.

Conversely, let $G$ be connected with factor-critical blocks. Add the blocks one at a time, each new block $B$ meeting the union of the earlier ones in one cut vertex $c$. By @thm:gmat-factor-critical-ears, $B$ has an odd ear decomposition with $P_0 = c$. Its ears are ears or closed ears of the union so far, so $G$ has an odd ear decomposition and is factor-critical.
:::
