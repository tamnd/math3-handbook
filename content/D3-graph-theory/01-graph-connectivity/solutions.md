---
title: Solutions
---

## Check yourself

::: answer chk:kcon-separators
1. The common vertex disconnects the graph, so $\kappa = 1$. Each edge lies on a triangle, so no edge is a bridge, and $\kappa' = 2 = \delta$.
2. Split $Q_3$ into two 4-cycles $C$ and $C'$ joined by a perfect matching. If both removed vertices lie in $C$, the cycle $C'$ stays whole, and each remaining vertex of $C$ is matched into it. If one lies in each, $C$ and $C'$ become paths, and at most two of the four matching edges are lost. So $\kappa(Q_3) \ge 3 = \delta$.
3. More than $k$ vertices is part of the definition. By @thm:kcon-whitney-inequality, $\delta \ge k$, so the handshake lemma gives at least $(k + 1)k/2$ edges.
:::

::: answer chk:kcon-blocks
1. The blocks of $P_5$ are its four edges, and its three inner vertices are cut vertices. The two triangles are the blocks of the second graph, and their common vertex is its cut vertex.
2. A path: the kite on $a, b, c, d$, then $d$, the 4-cycle on $d, e, f, g$, then $f$, the bridge $fh$, then $h$, and the triangle on $h, i, j$.
3. The vertex $e$ with its child $k$, since $\mathrm{low}(k) = 5 = \mathrm{pre}(e)$. The root $a$ has only one child.
:::

::: answer chk:kcon-ears
1. It has $6 - 4 + 1 = 3$ paths, so two ears: for example the cycle $1\,2\,3\,1$, the ear $1\,4\,2$ and the ear $3\,4$.
2. The common vertex is a cut vertex. One triangle is $P_0$, and the other is a closed ear.
3. The vertices $5$, $6$, $8$ and $9$. The vertex $7$ has degree 3.
:::

::: answer chk:kcon-three-connected
1. Yes. With the sides $a_1, a_2, a_3$ and $b_1, b_2, b_3$, the contraction of $a_1b_1$ gives a hub adjacent to the 4-cycle $a_2\,b_2\,a_3\,b_3$, the wheel $W_4$.
2. All twelve. Let $x, y$ lie in the 4-cycle $C$ of a split of $Q_3$ into two 4-cycles $C$ and $C'$ joined by a matching, and let $z$ be a third vertex. If $z \in C$, the last vertex of $C$ is matched into the whole of $C'$. If $z \in C'$, then $C - \{x, y\}$ is an edge and $C' - z$ is a path, and one of the two matching edges from $C - \{x, y\}$ avoids $z$. So no set $\{x, y, z\}$ separates $Q_3$, and @lem:kcon-bad-contraction applies.
3. A rim neighbour of $v$ has the neighbours $h$, $v$ and one more rim vertex, and $h$ and $v$ become one vertex.
:::

::: answer chk:kcon-menger
1. $000\,100\,110\,111$, $000\,010\,011\,111$ and $000\,001\,101\,111$.
2. No set of other vertices separates adjacent vertices, since the edge $xy$ is a path that no such set meets.
3. For example $0\,1\,3$, $0\,2\,4$, $0\,9\,7\,5$ and $0\,8\,6$.
:::

::: answer chk:kcon-directed
1. The cycle $1 \to 2 \to 3 \to 4 \to 1$. Both sums in @eq:kcon-directed-handshake are $4 = \lvert A(D) \rvert$.
2. The first path is $s\,a\,b\,t$. The next search goes from $s$ to $c$ and $b$, back along $ba$ to $a$, and on to $d$, but not to $t$. So $X = \{s, a, b, c, d\}$, and only the arc $bt$ leaves it.
3. A smallest edge cut has the vertex $0$ on one side. A smallest separating set may contain $0$.
:::

::: answer chk:kcon-mader
1. Here $\gamma = 4$, and a rich subgraph needs more than $4(n_H - 2)$ edges. This exceeds $\binom{n_H}{2}$ for $n_H = 4, 5, 6$, and for $n_H = 7$ it forces $K_7$. So $H = K_7$, which is 6-connected.
2. It gives $n_H \ge 2k + 1$, and it makes $H - v$, $H_1$ and $H_2$ candidates for the minimality of $H$. Without it, $K_1$ would be rich for $k \ge 2$, since $0 > \gamma(1 - k)$.
:::

## Exercises

::: solution exr:kcon-small-values
In the order of the list: $\kappa = \kappa' = \delta = 2$; $\kappa = \kappa' = \delta = 3$; $\kappa = \kappa' = \delta = 3$; $\kappa = \kappa' = 1$, from the cut vertex $d$ and the bridge $fh$, with $\delta = 2$; and $\kappa = \kappa' = \delta = 4$.
:::

::: solution exr:kcon-blocks-example
The cut vertices are $3, 4, 5, 6, 7$, and the bridges are $34$, $67$ and $5\,10$. The blocks are $\{1, 2, 3\}$, $\{3, 4\}$, $\{4, 5, 6\}$, $\{5, 10\}$, $\{6, 7\}$ and $\{7, 8, 9\}$. In the tree, $\{4, 5, 6\}$ is joined to $4$, $5$ and $6$, and these lead to $\{3, 4\}$, $3$, $\{1, 2, 3\}$, to $\{5, 10\}$, and to $\{6, 7\}$, $7$, $\{7, 8, 9\}$. The leaf blocks are $\{1, 2, 3\}$, $\{5, 10\}$ and $\{7, 8, 9\}$.
:::

::: solution exr:kcon-cube-ears
It has $12 - 8 + 1 = 5$ paths, for example $P_0 = 000\,001\,011\,010\,000$, $P_1 = 000\,100\,101\,001$, $P_2 = 010\,110\,111\,011$, $P_3 = 100\,110$ and $P_4 = 101\,111$.
:::

::: solution exr:kcon-cube
@thm:kcon-whitney-inequality gives $\kappa(Q_d) \le d$. For $\kappa(Q_d) \ge d$ use induction on $d$, with $Q_1 = K_2$. Let $Q'$ and $Q''$ be the two copies of $Q_{d-1}$, and let $S$ have at most $d - 1$ vertices. If $S$ meets both copies, each loses at most $d - 2$ vertices and stays connected by induction. At most $d - 1 < 2^{d-1}$ matching edges meet $S$, so one joins the two parts. If $S$ lies in $Q'$, then $Q''$ is whole, and each vertex of $Q' - S$ is matched into it.
:::

::: solution exr:kcon-leaf-block
By @prop:kcon-blocks-meet, a vertex $u$ that is not a cut vertex lies in one block, with all its edges. If a leaf block were an edge $cu$ with the cut vertex $c$, then $u$ would have degree 1. So a leaf block has at least three vertices, and it is 2-connected. The cut vertices are not leaves of the tree, so it has at least two leaf blocks. Two triangles joined by an edge show the last part.
:::

::: solution exr:kcon-line-graph
A path of $L(G')$ from $x'x$ to $yy'$ is a sequence $x'x, e_1, \dots, e_{r-1}, yy'$ in which consecutive edges share an end. Here $e_1$ has the end $x$ and $e_{r-1}$ has the end $y$, so $e_1, \dots, e_{r-1}$ contain a path of $G$ from $x$ to $y$. Conversely, a path of $G$ from $x$ to $y$ gives a path of $L(G')$ in the same way. So internally disjoint paths of $L(G')$ give edge-disjoint paths of $G$, and conversely. A set of edges of $G$ meets every path from $x$ to $y$ exactly when it meets every path from $x'x$ to $yy'$ in $L(G')$. As $x'x$ and $yy'$ are not adjacent, the second part of @thm:kcon-menger in $L(G')$ is @thm:kcon-menger-edge in $G$.
:::

::: solution exr:kcon-diameter-two
Let $\delta = \delta(G)$, suppose a smallest edge cut $[X, \overline{X}]$ has $k < \delta$ edges, and let $a = \lvert X \rvert$. A vertex of $X$ has at most $a - 1$ neighbours in $X$, so at least $\delta - a + 1$ in $\overline{X}$. If $a \le \delta$, the cut has at least $a(\delta - a + 1) \ge \delta$ edges, as $a(\delta - a + 1) - \delta = (a - 1)(\delta - a) \ge 0$. So $\lvert X \rvert > \delta > k$, and in the same way $\lvert \overline{X} \rvert > k$. The $k$ edges of the cut touch at most $k$ vertices on each side. So some $x \in X$ and some $y \in \overline{X}$ have no neighbour across the cut, and they have no common neighbour, a contradiction.
:::

::: solution exr:kcon-dirac-sharp
By the example of @sec:kcon-separators, $\kappa(K_{k,k+1}) = k$. A cycle alternates between the sides, so it has at most $k$ vertices on each side.
:::

::: solution exr:kcon-block-tree
The block-cutvertex graph is bipartite, so $r \ge 2$, and the blocks $B_i$ are different, with $c_i \in B_i \cap B_{i+1}$ and $B_{r+1} = B_1$. Let $H = B_1 \cup \dots \cup B_r$ and $w \in H$. The parts $B_i - w$ are connected, and consecutive parts meet at $c_i$ unless $w = c_i$. A ring of connected parts with at most one broken link is connected, so $H - w$ is connected. So $H$ is connected and has no cut vertex. It is larger than $B_1$, since $B_2$ has at least two vertices and shares only $c_1$ with $B_1$. This contradicts the maximality of $B_1$.
:::

::: solution exr:kcon-closed-ears
By @prop:conn-bridge-cycle, a connected graph has no bridge exactly when every edge lies on a cycle. Let $H$ be connected without bridges. The edges of an ear $P$ from $a$ to $b$ lie on the cycle that $P$ forms with a path from $b$ to $a$ in $H$, and a closed ear is a cycle. So adding ears and closed ears keeps a graph connected and without bridges.

Conversely, let $G$ be 2-edge-connected. Take a largest subgraph $H$ with a closed-ear decomposition, which exists since each edge lies on a cycle. An edge of $G$ between two vertices of $H$ is in $H$. If $V(H) \ne V(G)$, take an edge $uv$ with $u \in H$ and $v \notin H$. It is not a bridge, so $G - uv$ has a path from $v$ to $u$. Follow it to its first vertex $w$ in $H$. With $uv$ in front, this is an ear if $w \ne u$, and a closed ear if $w = u$. This contradicts the choice of $H$.
:::

::: solution exr:kcon-robbins
Let $uv$ be a bridge, oriented from $u$ to $v$, and let $C$ be the component of $G - uv$ that contains $v$. The only arc between $C$ and the rest enters $C$, so no directed path leaves $C$.

Conversely, take a closed-ear decomposition by @thm:kcon-closed-ears. Orient $P_0$ around the cycle, and each later ear or closed ear as a directed path from one end to the other. If $H$ is strong and $P$ is an ear from $a$ to $b$, each inner vertex of $P$ is reached from $a$ and reaches $b$ along $P$. So $H \cup P$ is strong.
:::

::: solution exr:kcon-halin-two
Take an ear decomposition $P_0, \dots, P_k$. If $k = 0$, then $G$ is a cycle. If $k \ge 1$ and $P_k$ is an edge $e$, then $P_0, \dots, P_{k-1}$ is an ear decomposition of $G - e$, which is then 2-connected. So $P_k$ has an inner vertex, and it has degree 2.
:::

::: solution exr:kcon-edge-mader
The chosen $H$ has $n_H \ge 2$, since $K_1$ fails the condition. Suppose an edge cut $[X, \overline{X}]$ of $H$ has at most $k - 1$ edges. The subgraphs induced by $X$ and by $\overline{X}$ have fewer vertices than $H$, so they fail the condition. Then
$$ m_H \le (k - 1)(\lvert X \rvert - 1) + (k - 1)(\lvert \overline{X} \rvert - 1) + (k - 1) = (k - 1)(n_H - 1) , $$
a contradiction. Average degree at least $2k - 2$ gives $m \ge (k - 1)n > (k - 1)(n - 1)$. This is about half of the $4k$ of @thm:kcon-mader.
:::

::: solution exr:kcon-whitney-sharp
Let $H_1$ and $H_2$ be copies of $K_{c+1}$. Choose vertices $x_1, \dots, x_b$ of $H_1$ and $u_1, \dots, u_a$ of $H_2$. Add the edges $x_iu_i$ for $i \le a$ and $x_iu_a$ for $a < i \le b$. Since $b \le c$, some vertex of $H_1$ keeps degree $c$, so $\delta = c$. The set $\{u_1, \dots, u_a\}$ separates, and the $b$ new edges form an edge cut, so $\kappa \le a$ and $\kappa' \le b$. A set of fewer than $a$ vertices, or of fewer than $b \le c$ edges, leaves both copies connected and misses one of the edges $x_iu_i$ with $i \le a$, or one new edge. So $\kappa = a$ and $\kappa' = b$.
:::

::: solution exr:kcon-fewer-pairs
The local number of every pair that is not adjacent is at least $k$. Let $S$ be a separating set with $k$ vertices, and $i$ the least index with $v_i \notin S$, so $i \le k + 1$. A vertex $w$ in another component of $G - S$ has an index larger than $i$, is not adjacent to $v_i$, and has $\kappa(v_i, w) \le k$.

In `Kappa`, the variable `best` never falls below $k$. Change the outer loop to `for s := 0; s < n && s <= best; s++`, where `s` stands for $v_{s+1}$. The loop reaches $s = i - 1$, and then `best` becomes $k$, so it stops after $s = k$. It runs `Local` at most $(k + 1)n$ times.
:::

::: solution exr:kcon-konig-menger
In a bipartite graph with the sides $A$ and $B$, the $A$-$B$ paths are the edges. Disjoint $A$-$B$ paths form a matching, and a set that separates $A$ from $B$ is a vertex cover. So the first part of @thm:kcon-menger is König's theorem.

For Hall's theorem, let $C$ be a vertex cover and $S = A \setminus C$. Then $N(S) \subseteq C \cap B$, so $\lvert C \rvert \ge \lvert A \rvert - \lvert S \rvert + \lvert N(S) \rvert \ge \lvert A \rvert$ under Hall's condition. König's theorem gives a matching with $\lvert A \rvert$ edges.
:::

::: solution exr:kcon-goring-directed
The lift from $D/e$ to $D$ fails. A directed path may enter $v_e$ by an arc into $y$ and leave by an arc out of $x$. In $D$ it then needs an arc from $y$ to $x$, and there may be none.

Build $D'$: split each vertex $v$ into $v^{-}$ and $v^{+}$ with the arc $v^{-}v^{+}$, and turn each arc $uv$ into $u^{+}v^{-}$. Add $s$ with the arcs $sa^{-}$ for $a \in A$, and $t$ with the arcs $b^{+}t$ for $b \in B$. Only the arc $v^{-}v^{+}$ leaves $v^{-}$ or enters $v^{+}$. So arc-disjoint paths from $s$ to $t$ pass through disjoint sets of vertices, and give disjoint directed $A$-$B$ paths in $D$.

By @thm:kcon-menger-directed, a set $F$ with as many arcs as the largest number of these paths meets every path from $s$ to $t$. Replace $v^{-}v^{+}$ by $v$, $u^{+}v^{-}$ by $u$, $sa^{-}$ by $a$ and $b^{+}t$ by $b$. A directed $A$-$B$ path of $D$ gives a path of $D'$ from $s$ to $t$. It uses an arc of $F$, so it passes through the vertex that replaces this arc. So the new set separates $A$ from $B$.
:::
