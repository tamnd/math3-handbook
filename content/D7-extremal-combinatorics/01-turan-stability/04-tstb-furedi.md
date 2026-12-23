---
title: Few deletions
---

Let $G$ be a graph with no $K_{r+1}$ and with $t_r(n) - t$ edges. We run the construction of @sec:tstb-majorization. If we delete the edges of $G$ that lie inside the parts $V_i$, the rest is $r$-partite. How many edges are these? @fig:tstb-furedi shows them for a graph on 10 vertices with two parts. Füredi noticed in 2015 that a second look at the inequality @eq:tstb-greedy answers the question [@furedi2015].

::: figure fig:tstb-furedi {fig=d7-tstb-furedi width=0.8}
The blow-up of the pentagon with parts of size 2 and the two parts that the construction finds. Here $x_1$ has degree 4, so $\lvert V_1 \rvert = 6$ and $\lvert V_2 \rvert = 4$. The four thick edges lie inside $V_1$, and no edge lies inside $V_2$. The 16 thin edges between the parts form a bipartite graph.
:::

::: theorem thm:tstb-furedi (Füredi's theorem on deletions)
Let $r \ge 1$ and $t \ge 0$ be whole numbers, and let $G$ be a graph with $n$ vertices, with no $K_{r+1}$ and with $t_r(n) - t$ edges. Then $G$ becomes $r$-partite after the deletion of at most $t$ edges.
:::

::: proof
Plan: we add the inequality @eq:tstb-greedy over all vertices of a part and then over all parts. On the left side the edges inside the parts are counted two times and all other edges once.

Take the parts $V_1, \dots, V_k$ and the sets $U_0 \supseteq U_1 \supseteq \dots \supseteq U_k = \emptyset$ of @eq:tstb-parts, where $k \le r$. Let $e(V_i)$ be the number of edges of $G$ inside $V_i$, and let $e(V_i, U_i)$ be the number of edges between $V_i$ and $U_i$. Since $U_{i-1} = V_i \cup U_i$, the sum of $\lvert N(v) \cap U_{i-1} \rvert$ over $v \in V_i$ is $2 e(V_i) + e(V_i, U_i)$. So @eq:tstb-greedy gives
$$ 2 e(V_i) + e(V_i, U_i) \le \lvert V_i \rvert \, \lvert U_i \rvert . $$ {#eq:tstb-part-sum}
Now add this for $i = 1, \dots, k$. An edge of $G$ lies inside a part $V_i$, or it joins $V_i$ to a later part, which is a subset of $U_i$. So $\sum_i (e(V_i) + e(V_i, U_i)) = e(G)$. On the right side $\sum_i \lvert V_i \rvert \, \lvert U_i \rvert = e(H)$, the number of edges of the complete multipartite graph $H$ with the parts $V_i$. We get
$$ e(G) + \sum_i e(V_i) \le e(H) \le t_r(n) , $$ {#eq:tstb-inner}
where the last step is @prop:tur-edge-count. So there are at most $t_r(n) - e(G) = t$ edges inside the parts. We delete them.
:::

For $t = 0$ the theorem says that $G$ is $r$-partite with $t_r(n)$ edges, and so $G = T_r(n)$. For $t < 0$ there is no such graph, by the theorem of Turán.

::: example ex:tstb-furedi-pentagon (The blow-up of the pentagon)
Let $G$ be the blow-up of the pentagon with parts of size 2, so $n = 10$, $r = 2$ and $e(G) = 20 = t_2(10) - 5$. The theorem says that 5 deletions are enough. The construction gives $\lvert V_1 \rvert = 6$ and $\lvert V_2 \rvert = 4$, and @eq:tstb-inner is $20 + 4 \le 24 \le 25$. It finds 4 edges inside the parts. This is the exact number of necessary deletions, by @ex:tstb-pentagon.
:::

The theorem holds for every $n$, and there is no unknown constant in it. But is the bound $t$ of the right size? Let us compare with the examples of @sec:tstb-opening. A triangle-free graph with $\frac{n^2}{5}$ edges and $5 \mid n$ gives, for even $n$, the bound $t = \frac{n^2}{4} - \frac{n^2}{5} = \frac{n^2}{20}$. The blow-up of the pentagon needs $\frac{n^2}{25}$ deletions. So for this number of edges the bound is at most $\frac{5}{4}$ times the truth. Near the maximum the bound is weaker: for small $t$ much fewer than $t$ deletions are enough. In the range $0 \le t \le \lfloor n/2 \rfloor - 2$ and $r = 2$ no deletion is needed, as the next section shows.

::: check chk:tstb-furedi
1. A graph with 12 vertices has no $K_4$ and 45 edges. How many deletions make it 3-partite for sure?
2. Where does the proof use that $G$ has no $K_{r+1}$?
3. Let $G$ be a graph with $n$ vertices, no triangle and largest degree $\Delta$. Show that $\Delta(n - \Delta) - e(G)$ deletions are enough to make it bipartite.
:::
