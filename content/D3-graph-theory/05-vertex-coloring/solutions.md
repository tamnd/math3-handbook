---
title: Solutions
---

## Check yourself

::: answer chk:vcol-degeneracy
1. $K_n$ is $(n - 1)$-regular, so its degeneracy is $n - 1$ and $\operatorname{col}(K_n) = n$. The wheel $W_n$ has $\delta = 3$, and every induced subgraph has a rim vertex of degree at most 3, so its degeneracy is 3 and $\operatorname{col} = 4$. The Petersen graph is 3-regular: degeneracy 3 and $\operatorname{col} = 4$, while $\chi = 3$.
2. In a smallest last order each vertex has at most $d$ earlier neighbours, and each edge is counted once, at its later end.
3. Three: the point $3.5$ lies in three intervals, no point lies in four, and @prop:vcol-interval applies.
:::

::: answer chk:vcol-brooks
1. Only nonadjacent $y$ and $z$ can share a color, and this saves a color at $x$. Each vertex other than $x$ needs a later neighbour, on a path to $x$ that avoids $y$ and $z$.
2. With the sides $\{a_1, a_2, a_3\}$ and $\{b_1, b_2, b_3\}$, take $x = a_1$, $y = b_1$, $z = b_2$. The order $b_1, b_2, a_2, a_3, b_3, a_1$ gets the colors $1, 1, 2, 2, 1, 2$.
3. Odd cycles are excluded in the case $\Delta \le 2$. Complete graphs are excluded in the lemma, which needs a vertex with two nonadjacent neighbours.
:::

::: answer chk:vcol-mycielski
1. The graph $M(K_2)$ has the edges $v_1 v_2$, $u_1 v_2$, $u_2 v_1$, $u_1 w$ and $u_2 w$. They form the cycle $v_1 v_2 u_1 w u_2 v_1$.
2. The graph $M(K_1)$ has the vertices $v_1$, $u_1$ and $w$ and the one edge $u_1 w$. Its clique number is 2, while $\omega(K_1) = 1$. The proof of the clique claim bounds a clique through $w$ by $2 \le \omega(G)$, and this needs an edge in $G$.
3. The graph $M(C_5)$ has 11 vertices and 20 edges, so $M(M(C_5))$ has $2 \cdot 11 + 1 = 23$ vertices and $3 \cdot 20 + 11 = 71$ edges.
:::

::: answer chk:vcol-erdos-girth
1. In the bound $\mathbb{P}(X \ge n/2) \le 2g \, n^{\theta g - 1}$. It tends to 0 only if $\theta g < 1$.
2. An independent set of $G - F$ for a set $F$ of edges need not be independent in $G$. So removing edges can make $\alpha$ large, and the bound on $\chi$ is lost. Removing vertices keeps every independent set of $G'$ independent in $G$.
3. The proof needs one graph that avoids both bad events. The probability that one of them happens is at most the sum of the two probabilities, so this sum must be less than 1.
:::

::: answer chk:vcol-critical
1. The graph needs three colors because of $C_5$, and three colors suffice: the new vertex avoids the two colors of its neighbours. Its proper subgraph $C_5$ also has $\chi = 3$, so the graph is not 3-critical.
2. None. The 3-critical graphs are the odd cycles, which are 2-regular.
3. It is the Hajós join of two copies of $K_4$, so $\chi \ge 4$ by @prop:vcol-hajos-join. It has $\Delta = 4$ and is not complete, so $\chi \le 4$ by Brooks's theorem.
:::

::: answer chk:vcol-chromatic-polynomial
1. $P(K_{1,3}, k) = k (k - 1)^3$, as for every tree. In $K_4 - e$, the two vertices of degree 3 take $k (k - 1)$ colorings and the others $k - 2$ each, so $P = k (k - 1)(k - 2)^2$.
2. No. It has $n = 4$, $m = 3$ and $c_1 = 0$, so by @exr:vcol-components the graph has at least two components. Then it is a triangle and a vertex, with the polynomial $k^4 - 3k^3 + 2k^2$.
3. $P(C_4, -1) = 14$: all 16 orientations except the two directed cycles.
:::

::: answer chk:vcol-perfect
1. The rim of $W_5$ is an induced $C_5$, so $W_5$ is not perfect. $W_6$ is perfect: an induced subgraph without the hub is bipartite, and one with the hub is the hub joined to a bipartite graph $H'$, with $\chi = \omega(H') + 1 = \omega$.
2. The leaves, since two neighbours of a vertex are never adjacent. The reverse of a breadth first search order is a perfect elimination order.
3. If $uv$ and $vw$ are edges and $v$ is simplicial, then $uw$ is an edge. So no two vertices of a component are at distance 2, and each component is complete.
:::

## Exercises

::: solution exr:vcol-degeneracy-small
The octahedron is 4-regular: degeneracy 4, $\operatorname{col} = 5$, and $\chi = 3$ with the opposite pairs as color classes. In a subgraph of the grid, the top vertex of the leftmost column has at most two neighbours, and the grid has a 4-cycle: degeneracy 2, $\operatorname{col} = 3$, $\chi = 2$. By @ex:vcol-degeneracy-values, $K_{3,5}$ has degeneracy 3, $\operatorname{col} = 4$ and $\chi = 2$.
:::

::: solution exr:vcol-mycielski-path
The graph $M(P_3)$ has $2 \cdot 3 + 1 = 7$ vertices and $3 \cdot 2 + 3 = 9$ edges: $v_1 v_2$, $v_2 v_3$, $u_1 v_2$, $u_2 v_1$, $u_2 v_3$, $u_3 v_2$ and $u_1 w$, $u_2 w$, $u_3 w$. By @thm:vcol-mycielski, $\chi = 3$ and $\omega = 2$. The cycle $w u_1 v_2 v_1 u_2 w$ has length 5.
:::

::: solution exr:vcol-poly-small
In $K_4 - e$, let $f$ join the two vertices of degree 3. Then $(K_4 - e) - f = C_4$ and $(K_4 - e)/f$ is a path with 3 vertices, so
$$ P(K_4 - e, k) = k (k - 1)(k^2 - 3k + 3) - k (k - 1)^2 = k (k - 1)(k - 2)^2 . $$
In the bowtie, let $f$ be an edge that misses the common vertex. Then $P = k (k - 1)^3 (k - 2) - k (k - 1)^2 (k - 2) = k (k - 1)^2 (k - 2)^2$.
:::

::: solution exr:vcol-petersen-girth
1. Three pairwise disjoint pairs need 6 elements. In a 4-cycle $A B C D$, the pairs $B \ne D$ both avoid $A \cup C$, which has at least 3 elements, so they lie in a set of 2 elements, a contradiction. The cycle $\{1,2\}, \{3,4\}, \{5,1\}, \{2,3\}, \{4,5\}$ has length 5.
2. A vertex, its 3 neighbours and their 6 further neighbours are pairwise different, since a coincidence would close a cycle of length at most 4.
:::

::: solution exr:vcol-edges-bound
Let $d = \max_H \delta(H)$, and let $H$ attain it. Then $H$ has at least $d + 1$ vertices of degree at least $d$, so $m \ge d (d + 1)/2$. With $x = d + 1 \ge \chi(G)$, this reads $x (x - 1)/2 \le m$, which gives $x \le \frac{1}{2} + \sqrt{2m + \frac{1}{4}}$. For $K_n$ the right side is $\frac{1}{2} + (n - \frac{1}{2}) = n = \chi$. Equality needs $\chi = d + 1$ and $m = d(d + 1)/2$, so $G$ is $K_{d+1}$ together with isolated vertices.
:::

::: solution exr:vcol-critical-connected
1. The chromatic number of a disjoint union is the largest over its parts, so a part would be a proper subgraph with $\chi = k$.
2. Both are proper subgraphs, so $\chi \le k - 1$. A new color for $v$, or for one end of $e$, extends a coloring to $G$, so $\chi \ge k - 1$.
3. The graph is connected, and it is not an odd cycle, since its degree is $k - 1 \ge 3$. If it were not complete, Brooks's theorem would give $\chi \le k - 1$. So it is $K_k$.
:::

::: solution exr:vcol-wheel-polynomial
The hub takes one of $k$ colors. The rim must avoid it and is a cycle colored from $k - 1$ colors, so by @eq:vcol-cycle-polynomial it has $(k - 2)^n + (-1)^n (k - 2)$ colorings. At $k = 3$, the value is $3 (1 + (-1)^n)$. So $\chi(W_n) = 3$ for even $n$ and $\chi(W_n) = 4$ for odd $n$. For example, $P(W_5, 4) = 120$ and $P(W_6, 3) = 6$.
:::

::: solution exr:vcol-components
1. The parts are colored independently.
2. For a tree, $c_1 = (-1)^{n-1}$. Otherwise take $e$ on a cycle. Then $G - e$ and $G/e$ are connected, with $n$ and $n - 1$ vertices, and $(-1)^{n-1} c_1(G) = (-1)^{n-1} c_1(G - e) + (-1)^{n-2} c_1(G/e) > 0$ by induction.
3. The lowest term of a product is the product of the lowest terms, and each component contributes $c_1 k$.
:::

::: solution exr:vcol-critical-small
1. The program reports $\chi = 4$ for both graphs, and $\chi = 3$ after each edge removal. $W_5$ has 10 edges and the spindle has 11.
2. Neither graph has an isolated vertex. A proper subgraph that contains all edges contains all vertices, so it is the whole graph. Every other proper subgraph lies in $G - e$ for some edge $e$, and $\chi(G - e) = 3$.
3. By @exr:vcol-wheel-polynomial, a wheel with an even rim has $\chi = 3$.
:::

::: solution exr:vcol-zykov
A new vertex has its neighbours in different graphs $H_i$, so they are pairwise nonadjacent. With the triangle-free $H_i$, this shows that $G$ has no triangle. Color $H_i$ with $1, \dots, i$ and the new vertices with $k + 1$.

Suppose that $c$ colors $G$ with $k$ colors. The graph $H_i$ uses at least $i$ colors, so given $x_1, \dots, x_{i-1}$ with different colors, some $x_i \in H_i$ has a color that they do not have. Then $x_1, \dots, x_k$ use all $k$ colors, and their common new neighbour has no color left.
:::

::: solution exr:vcol-hajos-critical
By @prop:vcol-hajos-join, $\chi(G) \ge k$. A coloring of $G_i - x_i y_i$ with $k - 1$ colors gives $x_i$ and $y_i$ the same color. Make the colors agree at $x$ and give $y_2$ a new color: so $\chi(G) = k$.

Let $f$ be an edge. If $f = y_1 y_2$, the two colorings with $k - 1$ colors fit together. If $f$ comes from $G_1$, color $G_1 - f$ with $k - 1$ colors, so that $x$ and $y_1$ differ, and $G_2 - x_2 y_2$ so that $x$ and $y_2$ agree. So $\chi(G - f) \le k - 1$. No vertex of $G$ is isolated, since $\delta(G_i) \ge 2$, so the edges suffice as in @exr:vcol-critical-small.
:::

::: solution exr:vcol-chordal-polynomial
1. Color $v_n, \dots, v_1$ in turn. The colored neighbours of $v_i$ are its $d_i$ later neighbours, which form a clique and so have $d_i$ different colors. So $v_i$ has $k - d_i$ choices.
2. The values $d_i$ are $0, 1, 1, 2, 2, 2, 2, 3$, so $P(G, k) = k (k - 1)^2 (k - 2)^4 (k - 3)$, as the program confirms.
3. $P(C_4, k) = k (k - 1)(k^2 - 3k + 3)$ has non-real roots.
:::

::: solution exr:vcol-interval-chordal
1. If $J = [a', b']$ meets $I = [a, b]$ and $b \le b'$, then $J$ contains $b$. So the neighbours of $I$ form a clique. Induced subgraphs of interval graphs are interval graphs, so this gives a perfect elimination order.
2. A tree is chordal. Let $c$ be the center, $m_1, m_2, m_3$ the middle vertices and $\ell_2$ the leaf at $m_2$. The intervals of the $m_i$ are disjoint; let $m_2$ lie between the others. The interval of $c$ meets those of $m_1$ and $m_3$, so it contains that of $m_2$. Then $\ell_2$ meets $c$, which is false.
:::

::: solution exr:vcol-brooks-paper
Let $H$ be a component of $G$. If $\Delta(H) < \Delta$, greedy colors $H$ with at most $\Delta$ colors. If $\Delta(H) = \Delta \ge 3$, then $H$ is not an odd cycle, and it is not complete, since a complete graph of degree $\Delta$ is $K_{\Delta+1}$. By @thm:vcol-brooks, $\chi(H) \le \Delta$. The components can share the colors. For $\Delta = 2$, the cycle $C_5$ contains no $K_3$ and has $\chi = 3$.
:::

::: solution exr:vcol-lovasz-paper
1. Each vertex $v \ne x$ of $G - y - z$ has its parent as a later neighbour, so at most $\Delta - 1$ neighbours are colored before it. The root $x$ comes last, and $y, z$ share a color.
2. Search from any vertex $r$. A vertex $z$ at distance 2, through $x$, gives $y = r$. Otherwise $r$ is adjacent to all vertices, and a vertex $y$ of degree less than $n - 1$ has a non-neighbour $z$; take $x = r$. A second search builds $T$.
:::

::: solution exr:vcol-mycielski-critical
By @thm:vcol-mycielski, $\chi(M(G)) = k + 1$. Since $M(G)$ has no isolated vertex, it suffices to color $M(G) - f$ with $k$ colors for each edge $f$. In each case below, $c$ colors a subgraph of $G$ with $1, \dots, k - 1$.

*The edge $u_i w$.* Let $c$ color $G - v_i$. Give $v_j$ and $u_j$ the color $c(v_j)$ for $j \ne i$, and give $v_i$, $u_i$ and $w$ the color $k$. These three are pairwise nonadjacent in $M(G) - f$.

*The edge $v_i v_j$.* Let $c$ color $G - f$, so $c(v_i) = c(v_j) = a$. Give $v_l$ the color $c(v_l)$. Give $u_l$ the color $k$ if $c(v_l) = a$, and $c(v_l)$ otherwise, and give $w$ the color $a$.

*The edge $u_i v_j$.* Let $c$ color $G - v_i v_j$. Give $v_i$ the color $k$, the other $v_l$ the color $c(v_l)$, each $u_l$ the color $c(v_l)$, and $w$ the color $k$. An edge $u_l v_m$ of $M(G) - f$ has $m = i$, or comes from an edge $v_l v_m$ of $G - v_i v_j$.

The program confirms that the Grötzsch graph has $\chi = 3$ after the removal of any of its 20 edges.
:::

::: solution exr:vcol-erdos-independence
Fix $\theta < 1/3$ with $1 - \theta < 2/3 + \varepsilon$. Apply the proof with $g = 3$ and $n = 2N$. For large $N$ it gives a triangle-free graph $G'$ with more than $N$ vertices and
$$ \alpha(G') < a \le 3 (2N)^{1 - \theta} \ln (2N) + 1 . $$
Take $N$ of its vertices. The induced subgraph is triangle-free, and its independence number is at most $\alpha(G')$. Since $1 - \theta < 2/3 + \varepsilon$, the bound is less than $N^{2/3 + \varepsilon}$ for large $N$.
:::

::: solution exr:vcol-dirac-small
If $\chi(G) = n - 1$, then $\overline{G}$ has an edge. Two disjoint edges $ab, cd$ of $\overline{G}$ would give the color classes $\{a, b\}$ and $\{c, d\}$, and a triangle would give one class of size 3. Either way $\chi \le n - 2$. So the edges of $\overline{G}$ pairwise meet and form no triangle: they form a star with a center $x$.

Let $G$ be $k$-critical with $k + 1$ vertices. Then $\overline{G} - x$ has no edges, so $G - x = K_k$ is a proper subgraph with $\chi = k$, a contradiction. The wheel $W_5$ is 4-critical with 6 vertices.
:::
