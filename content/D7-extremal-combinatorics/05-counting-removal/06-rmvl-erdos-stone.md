---
title: Erdős and Stone again
---

The regularity lemma turns a question about blow-ups into a question about small graphs. If the parts of a cleaned graph contain a clique, then the graph contains a large blow-up of this clique. This gives another proof of the theorem of Erdős and Stone (@thm:esst-erdos-stone). We recall it: for $r \ge 1$, $t \ge 1$ and $\varepsilon > 0$, every graph on $n \ge n_0$ vertices with at least $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ edges contains $K_{r+1}(t)$. The proof in @sec:esst-blowup counted many cliques. Here one clique is enough.

::: proof (Second proof of @thm:esst-erdos-stone)
We may assume that $\varepsilon \le 1$, since no graph has $\frac{n^2}{2}$ edges. The graph $H = K_{r+1}(t)$ has $h = (r + 1)t$ vertices, and each degree is $\Delta = rt$. Let
$$ \rho = \frac{\varepsilon}{2} , \qquad \eta = \frac{1}{2 \Delta} \left( \frac{\varepsilon}{4} \right)^{\Delta} \le \frac{\varepsilon}{8} . $$
Then $\rho - \eta \ge \frac{\varepsilon}{4}$, so $(\rho - \eta)^{\Delta} \ge 2 \Delta \eta$. This is the condition @eq:rmvl-embedding-condition with $d = \rho$ and with $\eta$ for $\varepsilon$.

Let $M$ be the number of @lem:rmvl-cleaning for $\eta$, and let $n \ge n_0 = \lceil 2 M h / (\Delta \eta) \rceil$. Take the partition and the graph $G'$ of this lemma for $\eta$ and $\rho$. The number of deleted edges is at most
$$ \left( \eta + \frac{\rho}{2} \right) n^2 \le \left( \frac{\varepsilon}{8} + \frac{\varepsilon}{4} \right) n^2 = \frac{3 \varepsilon}{8} \, n^2 . $$
So $G'$ still has at least $\left( 1 - \frac{1}{r} \right) \frac{n^2}{2} + \frac{\varepsilon}{8} n^2 > t_r(n)$ edges. By Turán's theorem (@thm:tur-turan) $G'$ contains a $K_{r+1}$. Its vertices are in $r + 1$ different parts $U_1, \dots, U_{r+1}$, and all pairs of these parts are $\eta$-regular in $G$ with a density of at least $\rho$. Each part has at least $\frac{n}{2M} \ge \frac{h}{\Delta \eta}$ vertices.

Now apply @lem:rmvl-embedding. The $t$ vertices of the class $i$ of $K_{r+1}(t)$ all get the set $U_i$. The lemma gives different vertices that form $K_{r+1}(t)$ in $G$.
:::

The two proofs use the density in different ways. The first one finds a positive part of all possible cliques and then a pattern among them. The second one finds the places where cliques must be frequent. The first gives far better numbers $n_0$. The second also works for other sparse patterns, for example for a graph $H$ whose number of vertices grows in proportion to $n$ while its degrees stay bounded.

## Stability for each graph

We know from @thm:tstb-stability that a graph without $K_{r+1}$ and with nearly $t_r(n)$ edges is near the Turán graph. The same is true for every forbidden graph with the chromatic number $r + 1$. The removal lemma makes the step from cliques to general graphs.

::: theorem thm:rmvl-stability (Stability for a forbidden graph, Erdős and Simonovits)
Let $H$ be a graph with $\chi(H) = r + 1 \ge 2$. For each $\varepsilon > 0$ there are $\delta > 0$ and $n_0$, which depend on $H$ and $\varepsilon$, with the following property. Every $H$-free graph on $n \ge n_0$ vertices with at least $t_r(n) - \delta n^2$ edges has distance at most $\varepsilon n^2$ from $T_r(n)$.
:::

@fig:rmvl-stability shows the plan on a small graph. An $H$-free graph has few copies of $K_{r+1}$. So we can destroy them all with few deletions, and then the known theorem applies.

::: figure fig:rmvl-stability {fig=d7-rmvl-stability width=1}
The three steps for $H = C_5$ and $r = 2$, on a graph with 10 vertices. (a) A graph without $C_5$ with 19 edges and one triangle, drawn thick. (b) The deletion of one edge destroys the triangle. The new graph is bipartite with 18 edges. (c) The addition of the 7 dashed edges gives $T_2(10) = K_{5,5}$. So the first graph has distance at most 8 from $T_2(10)$.
:::

::: proof
Let $h = v(H)$, and let $\delta_1$ be the number of @thm:tstb-stability for $r$ and $\frac{\varepsilon}{2}$. We set $\delta = \frac{\delta_1}{2}$ and $\varepsilon_1 = \min\left( \frac{\varepsilon}{2}, \frac{\delta_1}{2} \right)$. Let $\gamma$ be the number of the graph removal lemma (@thm:rmvl-graph-removal) for $K_{r+1}$ and $\varepsilon_1$. Let $G$ be an $H$-free graph on $n$ vertices with at least $t_r(n) - \delta n^2$ edges.

*Few cliques.* Consider the $(r+1)$-uniform hypergraph on the vertices of $G$ whose edges are the vertex sets of the copies of $K_{r+1}$ in $G$. Suppose that it has at least $\gamma n^{r+1}$ edges. For large $n$ it then contains the complete $(r+1)$-partite hypergraph with $h$ vertices in each class, by @cor:esst-partite-zero. Two vertices of different classes are in a common edge, so they are adjacent in $G$. So $G$ contains $K_{r+1}(h)$. A coloring of $H$ with $r + 1$ colors puts $H$ into $K_{r+1}(h)$, a contradiction. So $G$ has fewer than $\gamma n^{r+1}$ copies of $K_{r+1}$.

*Removal.* By @thm:rmvl-graph-removal the deletion of at most $\varepsilon_1 n^2$ edges makes $G$ a graph $G_1$ without $K_{r+1}$. It has at least $t_r(n) - (\delta + \varepsilon_1) n^2 \ge t_r(n) - \delta_1 n^2$ edges.

*Stability for cliques.* By @thm:tstb-stability the graph $G_1$ has distance at most $\frac{\varepsilon}{2} n^2$ from $T_r(n)$. So $G$ has distance at most $\left( \varepsilon_1 + \frac{\varepsilon}{2} \right) n^2 \le \varepsilon n^2$ from $T_r(n)$.
:::

::: example ex:rmvl-octahedron (Near the Turán graph and still above it)
Let $H$ be the octahedron $K_{2,2,2}$, with $\chi(H) = 3$ and $r = 2$. By @thm:esst-octahedron there are $H$-free graphs with $\frac{n^2}{4} + c n^{3/2}$ edges for a constant $c > 0$. By @thm:rmvl-stability each of them has distance $o(n^2)$ from $T_2(n)$. So an extremal graph for the octahedron consists of two nearly equal parts with nearly all edges between them. The extra edges inside the parts number $o(n^2)$. The theorem finds the coarse form of the graph, but it does not see the term $n^{3/2}$.
:::

::: pitfall pit:rmvl-nearly (Nearly extremal is not extremal)
The theorem says that extremal graphs for $H$ are near $T_r(n)$. It does not say that $T_r(n)$ is extremal. For the octahedron it is not. The next section shows for which $H$ it is.
:::

::: check chk:rmvl-erdos-stone
1. Where does the second proof of the theorem of Erdős and Stone use that $G'$ has more than $t_r(n)$ edges, and not only more than $\frac{n^2}{4}$?
2. What does @thm:rmvl-stability say for a bipartite graph $H$?
3. Why does the graph (a) of @fig:rmvl-stability contain no $C_5$?
:::
