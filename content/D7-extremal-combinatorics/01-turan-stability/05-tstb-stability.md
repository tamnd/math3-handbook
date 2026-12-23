---
title: Stability
---

After the deletions of @sec:tstb-furedi the graph is $r$-partite, and it still has almost $t_r(n)$ edges. So the parts must have almost equal sizes, and almost all edges between the parts must be present. In this section we turn this into a statement on the distance to $T_r(n)$.

## The distance between two graphs

::: definition def:tstb-edit-distance (Edit distance)
Let $G$ and $H$ be graphs on the same vertex set $V$. The **edit distance of graphs** $G$ and $H$ is
$$ \lvert E(G) \mathbin{\triangle} E(H) \rvert , $$
the number of pairs of vertices that are an edge in exactly one of the two graphs. For a graph $G$ on $n$ vertices, the distance from $G$ to $T_r(n)$ is the smallest edit distance of $G$ and a graph on $V$ that is isomorphic to $T_r(n)$.
:::

So the edit distance counts the edges that we must add or delete to get from one graph to the other. It satisfies the triangle inequality, because a pair that differs between $G$ and $H$ differs between $G$ and $F$ or between $F$ and $H$. It is at most $\binom{n}{2}$, and we compare it with $n^2$.

::: example ex:tstb-edit ($K_{4,6}$ and $K_{5,5}$)
Both graphs have 10 vertices. Let $K_{4,6}$ have the sides $A$ with 4 and $B$ with 6 vertices. If we move one vertex $b$ from $B$ to $A$, we get a copy of $K_{5,5}$. For this we delete the 4 edges at $b$ and add the 5 edges from $b$ to the rest of $B$. The edit distance of these two graphs is 9. No copy of $K_{5,5}$ is closer. Let a copy have on one side $a$ vertices of $A$ and $5 - a$ vertices of $B$. Its common edges with $K_{4,6}$ number $a(a + 1) + (4 - a)(5 - a) = 2a^2 - 8a + 20 \le 20$ for $0 \le a \le 4$. So the distance is at least $24 + 25 - 2 \cdot 20 = 9$.
:::

So a graph with only one edge less than $T_2(n)$ can have a distance of about $n$. The number of edges is only a coarse measure of the distance, and the next theorem says how coarse.

## The stability theorem

::: theorem thm:tstb-stability (Stability, Erdős and Simonovits)
Let $r \ge 1$. For each $\varepsilon > 0$ there is a $\delta > 0$ that depends only on $r$ and $\varepsilon$ with the following property. For all $n \ge 1$, every graph on $n$ vertices with no $K_{r+1}$ and with at least $t_r(n) - \delta n^2$ edges has distance at most $\varepsilon n^2$ from $T_r(n)$. One can take $\delta = \min\left( \frac{\varepsilon}{6}, \frac{\varepsilon^2}{2r} \right)$.
:::

This is the **stability theorem** for complete graphs. @fig:tstb-stability shows what it says for $r = 3$.

::: figure fig:tstb-stability {fig=d7-tstb-stability width=0.6}
A graph near $T_3(12)$, with 12 vertices, 42 edges and no $K_4$; the Turán graph has 48 edges. The three parts are shaded and have 5, 4 and 3 vertices. The two thick edges lie inside a part, and the seven dashed lines are pairs in different parts that are not edges. The other edges are drawn thin.
:::

::: proof
Plan: the theorem of Füredi gives an $r$-partite graph near $G$. We count the few pairs in which $G$ differs from the complete $r$-partite graph $H$ on the same parts. Then we show that the sizes of the parts are almost equal, so that we get a copy of $T_r(n)$ from $H$ when we move few vertices to other parts.

Let $G$ have $n$ vertices, no $K_{r+1}$ and $t_r(n) - t$ edges with $0 \le t \le \delta n^2$. Take the parts of @eq:tstb-parts, add empty parts until there are $r$ of them, and let $H$ be the complete $r$-partite graph with these parts. Let $e(H) = t_r(n) - s$, and let $i$ be the number of edges of $G$ inside the parts. By @prop:tur-edge-count $s \ge 0$, and @eq:tstb-inner says that $e(G) + i \le e(H)$. This is
$$ i + s \le t . $$ {#eq:tstb-i-plus-s}

*Step 1: from $G$ to $H$.* We delete the $i$ edges inside the parts. The graph that is left is a subgraph of $H$ with $e(G) - i$ edges, so $e(H) - e(G) + i = t - s + i$ edges are missing. So the edit distance of $G$ and $H$ is $i + (t - s + i) \le t + 2i \le 3t$.

*Step 2: the sizes of the parts.* Let $a_1 \ge a_2 \ge \dots \ge a_r$ be the sizes of the parts of $H$, and let $b_1 \ge \dots \ge b_r$ be the sizes for $T_r(n)$. With $n = qr + p$ and $0 \le p < r$ we have $b_j = q + 1$ for $j \le p$ and $b_j = q$ for $j > p$. Let $d_j = a_j - b_j$, so $\sum_j d_j = 0$. A complete $r$-partite graph with part sizes $a_j$ has $\frac{1}{2}(n^2 - \sum_j a_j^2)$ edges. Therefore
$$ 2s = \sum_j a_j^2 - \sum_j b_j^2 = \sum_j d_j^2 + 2 \sum_j b_j d_j = \sum_j d_j^2 + 2 \sum_{j \le p} d_j , $$
where the last step uses $\sum_j q\, d_j = 0$. The last sum is not negative. If $a_1 + \dots + a_p < p(q + 1)$, then $a_p \le q$, so all later sizes are at most $q$, and the sum of all sizes is less than $p(q + 1) + (r - p) q = n$, a contradiction. So $\sum_j d_j^2 \le 2s$.

*Step 3: from $H$ to $T_r(n)$.* We move vertices from the parts with $d_j > 0$ to the parts with $d_j < 0$ until all sizes are right. The number of moved vertices is
$$ M = \frac{1}{2} \sum_j \lvert d_j \rvert \le \frac{1}{2} \sqrt{r \sum_j d_j^2} \le \sqrt{\frac{rs}{2}} , $$
by the inequality of Cauchy and Schwarz. A pair of vertices can change its status only if one of the two vertices is moved. So at most $M(n - 1)$ pairs change, and the edit distance of $H$ and the new copy of $T_r(n)$ is less than $Mn$, or it is 0.

*The end.* As $s \le t \le \delta n^2$, the distance from $G$ to $T_r(n)$ is at most
$$ 3t + n \sqrt{\frac{rs}{2}} \le \left( 3 \delta + \sqrt{\frac{r \delta}{2}} \right) n^2 . $$ {#eq:tstb-explicit}
With $\delta \le \frac{\varepsilon}{6}$ the first term is at most $\frac{\varepsilon}{2}$, and with $\delta \le \frac{\varepsilon^2}{2r}$ the second is at most $\frac{\varepsilon}{2}$.
:::

The square of $\varepsilon$ in $\delta$ is necessary for $r \geq 2$: in $K_{k + c,\, k - c}$ with $n = 2k$ only $c^2$ edges are missing, but the distance to $K_{k,k}$ is about $cn$. @exr:tstb-stability-k4 treats this for three parts.

Erdős and Simonovits proved the theorem for each forbidden graph $F$, with $r + 1$ as its chromatic number, and for $o(n^2)$ in the place of $\varepsilon n^2$ [@simonovits1968]. Chapter 5 deduces the general case from @thm:tstb-stability.

## Triangle-free graphs that are not bipartite

For triangles we can be exact. The following bound says when a graph with no triangle must be bipartite.

::: proposition prop:tstb-nonbipartite (The best graph that is not bipartite)
Let $G$ be a graph with $n$ vertices and no triangle that is not bipartite. Then $n \ge 5$, and $G$ has at most $\left\lfloor \frac{(n-1)^2}{4} \right\rfloor + 1$ edges.
:::

::: proof
Plan: a shortest odd cycle $C$ meets every vertex outside $C$ in at most two edges, and the rest of the graph satisfies the bound of Mantel.

By @thm:bipartite-odd-cycle there is an odd cycle. Let $C$ be a shortest one, of length $\ell$. As $G$ has no triangle, $n \ge \ell \ge 5$. The cycle $C$ has no chord, and each vertex outside $C$ has at most two neighbors on $C$; both facts are shown in the proof of @thm:tur-andrasfai. Let $p = n - \ell$. The $p$ vertices outside $C$ span at most $p^2/4$ edges by @thm:tur-mantel. So
$$ e(G) \le \ell + 2p + \frac{p^2}{4} = \frac{(p + 4)^2}{4} + \ell - 4 = \frac{(n - \ell + 4)^2}{4} + \ell - 4 . $$
Let $f(\ell)$ be the right side. For $5 \le \ell \le n - 1$
$$ f(\ell) - f(\ell + 1) = \frac{2(n - \ell + 4) - 1}{4} - 1 \ge \frac{9}{4} - 1 > 0 , $$
so $f(\ell) \le f(5) = \frac{(n-1)^2}{4} + 1$. The number of edges is a whole number, and this gives the floor.
:::

The graph with 21 edges in @sec:tstb-opening shows that the bound is reached for $n = 10$. @exr:tstb-best-nonbipartite does this for each $n \ge 5$. Since $\lfloor \frac{n^2}{4} \rfloor - \lfloor \frac{(n-1)^2}{4} \rfloor = \lfloor \frac{n}{2} \rfloor$, a triangle-free graph is bipartite if it misses the maximum by at most $\lfloor \frac{n}{2} \rfloor - 2$ edges.

Brouwer found the same number for all $r$. We state his theorem without a proof [@brouwer1981; @kangpikhurko2005]. Let $r \ge 2$ and $n \ge 2r + 1$. A graph on $n$ vertices with no $K_{r+1}$ that is not $r$-partite has at most $t_r(n) - \lfloor \frac{n}{r} \rfloor + 1$ edges, and this bound is reached. For $r = 2$ it is @prop:tstb-nonbipartite.

## Triangles in a graph that is far from bipartite

The next lemma works in the other direction. If a graph needs many deletions, then it has many triangles, also when its number of edges is a bit below $n^2/4$. The proof deletes edges at each vertex in the same way as the construction of @sec:tstb-majorization does. Chapter 12 uses the lemma to show that almost all triangle-free graphs are close to bipartite.

::: lemma lem:tstb-far (Far from bipartite gives triangles)
Let $G$ be a graph with $n \ge 1$ vertices and $m$ edges, and let $D \ge 0$ be a number such that at least $D$ edges must be deleted to make $G$ bipartite. Let $t(v)$ be the number of triangles that contain the vertex $v$. Then for each vertex $v$
$$ 2 t(v) \ge D - m + \sum_{u \in N(v)} d(u) , $$ {#eq:tstb-far-vertex}
and $G$ has at least $\dfrac{n}{6} \left( m + D - \dfrac{n^2}{4} \right)$ triangles.
:::

::: proof
Plan: for each vertex $v$ we split the vertex set into $N(v)$ and the rest. The edges inside the two sides are at least $D$ in number, and most of them are inside the rest unless $v$ is in many triangles. Then we take the sum over all $v$.

Fix $v$ and let $R = V \setminus N(v)$. If we delete all edges inside $N(v)$ and all edges inside $R$, a bipartite graph is left. So $D \le e(N(v)) + e(R)$. An edge inside $N(v)$ forms a triangle with $v$, so $e(N(v)) = t(v)$. In the sum $\sum_{u \in N(v)} d(u)$ each edge between $N(v)$ and $R$ is counted once, and each edge inside $N(v)$ two times. So the number of edges with an end in $N(v)$ is $\sum_{u \in N(v)} d(u) - t(v)$, and
$$ e(R) = m - \sum_{u \in N(v)} d(u) + t(v) . $$ {#eq:tstb-rest}
The two values give $D \le 2t(v) + m - \sum_{u \in N(v)} d(u)$, which is @eq:tstb-far-vertex.

Now let $T$ be the number of triangles, so $\sum_v t(v) = 3T$. In the double sum $\sum_v \sum_{u \in N(v)} d(u)$ the term $d(u)$ occurs once for each neighbor $v$ of $u$, so the sum is $\sum_u d(u)^2$. By the inequality of Cauchy and Schwarz and @thm:handshake it is at least $(2m)^2/n$. We add @eq:tstb-far-vertex over all $v$:
$$ 6T \ge n(D - m) + \frac{4m^2}{n} . $$
From $\left( \frac{2m}{n} - \frac{n}{2} \right)^2 \ge 0$ we get $\frac{4m^2}{n^2} \ge 2m - \frac{n^2}{4}$. So $6T \ge n \left( D - m + 2m - \frac{n^2}{4} \right) = n \left( m + D - \frac{n^2}{4} \right)$.
:::

::: example ex:tstb-far (Two graphs with 10 vertices)
For $K_{5,5}$ with one more edge, $m = 26$ and $D = 1$. The lemma gives at least $\frac{10}{6}(26 + 1 - 25) = 3.33\ldots$ triangles, so at least 4, and the truth is 5. For the blow-up of the pentagon $m = 20$ and $D = 4$. The bound is $\frac{10}{6}(24 - 25) < 0$, as it must be for a graph with no triangle.
:::

In a graph with no triangle the lemma says $D \le \frac{n^2}{4} - m$. As $D$ and $m$ are whole numbers, $D \le \lfloor \frac{n^2}{4} \rfloor - m$. This is the theorem of Füredi for $r = 2$.

::: check chk:tstb-stability
1. Find the distance from $K_{1,3}$ to $T_2(4)$.
2. Let $r = 2$ and $\varepsilon = 0.02$. Which $\delta$ does @thm:tstb-stability give? How many edges may be missing for $n = 1000$?
3. A graph has 100 vertices and 2450 edges, and 100 deletions do not make it bipartite. Show that it has at least 850 triangles.
:::
