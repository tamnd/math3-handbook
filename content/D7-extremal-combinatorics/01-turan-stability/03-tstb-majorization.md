---
title: Larger degrees with r parts
---

Zykov symmetrization proves the theorem of Turán by changing a graph step by step (@sec:tur-more-proofs). There is a second way to pass from a graph with no $K_{r+1}$ to an $r$-partite graph. Erdős found it, and it takes one pass over the vertices. It keeps the vertex set, and no degree becomes smaller. All results of this chapter below the number of Turán come from it or from a relative of it.

Let $G$ and $H$ be graphs on the same vertex set $V$. We say that $H$ majorizes $G$ in degree, and we speak of **degree majorization**, if $d_H(v) \ge d_G(v)$ for each $v \in V$. The condition compares the degree of each vertex in the two graphs. It says nothing on whether an edge of $G$ is an edge of $H$.

## The construction

Let $G$ be a graph with no $K_{r+1}$. We choose a vertex $x_1$ of largest degree. The vertices that are not adjacent to $x_1$, together with $x_1$, form the first part $V_1$. Then we go on in the same way inside the neighborhood $N(x_1)$, where only the edges inside $N(x_1)$ count. @fig:tstb-majorization shows three steps.

::: figure fig:tstb-majorization {fig=d7-tstb-majorization width=1}
The construction on a graph with 9 vertices, 22 edges and no $K_4$. The large dot in each step is the vertex $x_i$ of largest degree in the graph that is left. The shaded set is the new part $V_i$: the vertex $x_i$ and all its non-neighbors in this graph. (a) $x_1$ has degree 6, so $V_1$ has 3 vertices. (b) In $N(x_1)$ the vertex $x_2$ has degree 3. (c) The rest has no edge and is the last part. In $V_1$ and in $V_2$ there is one edge each, drawn dark.
:::

In formulas, let $U_0 = V$. If $U_{i-1}$ is not empty, let $x_i$ be a vertex with the largest degree in the induced subgraph $G[U_{i-1}]$, and let
$$ U_i = U_{i-1} \cap N(x_i) , \qquad V_i = U_{i-1} \setminus U_i . $$ {#eq:tstb-parts}
We stop when $U_i$ is empty. The vertex $x_i$ lies in $V_i$, so the process ends. Each $x_j$ with $j > i$ lies in $U_i \subseteq N(x_i)$, so $x_1, x_2, \dots$ are pairwise adjacent. As $G$ has no $K_{r+1}$, there are at most $r$ parts.

Every vertex $v \in V_i$ has at most $\lvert U_i \rvert$ neighbors in $U_{i-1}$, because $x_i$ has exactly $\lvert U_i \rvert$ of them and has the largest degree there:
$$ \lvert N(v) \cap U_{i-1} \rvert \le \lvert U_i \rvert \qquad (v \in V_i) . $$ {#eq:tstb-greedy}
This inequality is all that we need in the next proofs.

::: theorem thm:tstb-degree-majorization (Majorization of the degrees, Erdős)
Let $r \ge 1$, and let $G$ be a graph on a finite vertex set $V$ with no $K_{r+1}$. Let $H$ be the complete multipartite graph with the parts $V_1, V_2, \dots$ of @eq:tstb-parts. Then $H$ is $r$-partite, and $d_H(v) \ge d_G(v)$ for each $v \in V$. If $d_H(v) = d_G(v)$ for all $v \in V$, then $H = G$.
:::

::: proof
There are at most $r$ parts, so $H$ is $r$-partite. Let $v \in V_i$ and $n = \lvert V \rvert$. The neighbors of $v$ in $G$ lie in $U_{i-1}$ or outside $U_{i-1}$. With @eq:tstb-greedy
$$ d_G(v) \le \lvert U_i \rvert + (n - \lvert U_{i-1} \rvert) = n - \lvert V_i \rvert = d_H(v) . $$ {#eq:tstb-majorize}
Suppose that there is equality for all $v$. Then each $v \in V_i$ is adjacent in $G$ to every vertex outside $U_{i-1}$, that is, to every vertex of $V_1, \dots, V_{i-1}$. This holds for each $i$, so any two vertices in different parts are adjacent in $G$. So $H$ is a subgraph of $G$. The degrees are the same, and therefore $H = G$.
:::

## Turán's theorem again

The number of edges is half of the sum of the degrees. So the theorem gives a new proof of @thm:tur-turan and @thm:tur-turan-unique at the same time. Let $G$ have $n$ vertices and no $K_{r+1}$, and let $H$ be the graph of the theorem. By the handshake lemma (@thm:handshake)
$$ e(G) = \frac{1}{2} \sum_v d_G(v) \le \frac{1}{2} \sum_v d_H(v) = e(H) \le t_r(n) . $$ {#eq:tstb-turan-again}
The last step is part 3 of @prop:tur-edge-count: the Turán graph has the most edges among the complete $r$-partite graphs on $n$ vertices, with empty parts allowed. If $e(G) = t_r(n)$, then both inequalities are equalities. The first one gives $d_G(v) = d_H(v)$ for all $v$, so $G = H$. The second one gives $H \cong T_r(n)$, because every other complete $r$-partite graph has fewer edges.

::: example ex:tstb-majorize-pentagon (The pentagon)
Let $G$ be the 5-cycle $1, 2, 3, 4, 5$ and $r = 2$. All degrees are 2. With $x_1 = 1$ we get $U_1 = \{2, 5\}$ and $V_1 = \{1, 3, 4\}$. The graph on $\{2, 5\}$ has no edge, so $V_2 = \{2, 5\}$. The graph $H$ is $K_{3,2}$ with degrees $2, 3, 2, 2, 3$ at the vertices $1, \dots, 5$. It has 6 edges, one more than $G$. The edge $34$ of $G$ is not an edge of $H$, and $H$ has the new edges $24$ and $35$.
:::

::: pitfall pit:tstb-not-subgraph (Larger degrees, but not more edges at the same places)
The theorem does not say that $G$ is a subgraph of $H$. In @ex:tstb-majorize-pentagon this is impossible, since $H$ is bipartite and $G$ is not. The edges of $G$ inside the parts are missing in $H$. The next section counts them.
:::

::: check chk:tstb-majorization
1. Run the construction with $r = 2$ on the path with the vertices $a, b, c, d$ in this order and $x_1 = b$. What is $H$?
2. What does @thm:tstb-degree-majorization say for $r = 1$?
3. Let $G$ have no $K_{r+1}$ and largest degree $\Delta$. Which number of vertices does $V_1$ have? Conclude that a triangle-free graph with $n$ vertices has at most $\Delta(n - \Delta)$ edges.
:::
