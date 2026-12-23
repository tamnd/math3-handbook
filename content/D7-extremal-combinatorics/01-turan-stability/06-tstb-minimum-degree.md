---
title: Large smallest degree
---

A condition on the number of edges allows a few bad edges: a graph near $T_r(n)$ can have one vertex with a strange neighborhood. If every vertex has a large degree, no such vertex exists, and then no deletion is needed at all. For $r = 2$ this is @thm:tur-andrasfai: a triangle-free graph with $\delta(G) > \frac{2n}{5}$ is bipartite. Here $\delta(G)$ is the smallest degree of $G$. This section treats all $r$.

## The graphs that show the bound

The blow-up of the pentagon has degree $\frac{2n}{5}$ and is not bipartite. For larger $r$ we join it to independent sets. The join of two graphs with disjoint vertex sets has the edges of both and all edges between the two.

::: example ex:tstb-join (The join of the pentagon and independent sets)
Let $r \ge 2$ and $a \ge 1$. Take the blow-up of the pentagon with parts of size $a$ and $r - 2$ independent sets of size $3a$. Join any two of these $r - 1$ graphs. The result $G$ has $n = 5a + 3a(r - 2) = (3r - 1)a$ vertices.

A vertex of the blow-up has the degree $2a + 3a(r - 2) = (3r - 4)a$. A vertex of an independent set has the degree $5a + 3a(r - 3) = (3r - 4)a$. So $\delta(G) = \frac{3r - 4}{3r - 1}\, n$.

A complete subgraph has at most 2 vertices in the blow-up and at most one in each independent set, so there is no $K_{r+1}$. In a coloring the independent sets and the blow-up use disjoint sets of colors, and the blow-up needs 3 colors. So $G$ needs $r + 1$ colors and is not $r$-partite. For $r = 3$ and $a = 1$ this is the graph with 8 vertices and all degrees $5 = \frac{5 \cdot 8}{8}$ in @fig:tstb-minimum-degree.
:::

::: figure fig:tstb-minimum-degree {fig=d7-tstb-minimum-degree width=0.9}
The graph of @ex:tstb-join for $r = 3$. (a) With $a = 1$: the pentagon on the vertices $c_1, \dots, c_5$, drawn dark, and three vertices $z_1, z_2, z_3$ that are adjacent to all five. Each vertex has degree 5. (b) The sizes for all $a$: five sets of size $a$ in a cycle and one independent set of size $3a$. A line stands for all edges between two sets.
:::

The independent sets have the size $3a$, since then both kinds of vertices have the same degree. With sets of another size one of the two degrees becomes smaller compared with $n$.

::: theorem thm:tstb-aes (The Andrásfai-Erdős-Sós theorem)
Let $r \ge 2$, and let $G$ be a graph with $n \ge 1$ vertices, with no $K_{r+1}$ and with
$$ \delta(G) > \frac{3r - 4}{3r - 1}\, n . $$
Then $G$ is $r$-partite.
:::

The name **Andrásfai-Erdős-Sós theorem** is used for this statement for all $r \ge 2$ [@andrasfai1974]. By @ex:tstb-join the number $\frac{3r - 4}{3r - 1}$ is the best one for each $r$. For $r = 2, 3, 4$ it is $\frac{2}{5}, \frac{5}{8}, \frac{8}{11}$.

## The proof of Brandt

The proof for $r = 2$ in D3 counts the edges at a shortest odd cycle. Brandt found a structure that does the same work for all $r$ [@brandt2003]: two complete subgraphs on $r - 1$ vertices that are tied together by a pentagon-like set of three vertices.

::: proof
Plan: we add edges until $G$ is maximal without $K_{r+1}$. If $G$ is not complete multipartite, it contains three vertices $v, w_1, w_2$ and two complete graphs $S$ and $T$ in a special position. We take the position in which $S \cap T$ is as large as possible. Then each vertex of $G$ misses many vertices of this configuration, and this limits the smallest degree.

*Step 1: a maximal graph.* If we can add an edge to $G$ without a $K_{r+1}$, we do it. The smallest degree does not fall, and if the new graph is $r$-partite, so is $G$. So we may assume that every new edge creates a $K_{r+1}$. This means that any two vertices that are not adjacent have a complete subgraph on $r - 1$ vertices in their common neighborhood.

If the relation "equal or not adjacent" is transitive, then it is an equivalence relation. Its classes are independent sets, and vertices in different classes are adjacent. So $G$ is complete multipartite. It has at most $r$ parts, since it has no $K_{r+1}$, and we are done.

*Step 2: the configuration.* Suppose now that the relation is not transitive. Then there are vertices $v, w_1, w_2$ such that $w_1 w_2$ is an edge and $v$ is adjacent to neither $w_1$ nor $w_2$. By Step 1 there are complete subgraphs $S$ and $T$ on $r - 1$ vertices such that $S$ lies in $N(v) \cap N(w_1)$ and $T$ lies in $N(v) \cap N(w_2)$. So the four sets
$$ S \cup \{v\}, \quad S \cup \{w_1\}, \quad T \cup \{v\}, \quad T \cup \{w_2\} $$ {#eq:tstb-four-cliques}
span complete subgraphs on $r$ vertices. For $r = 2$ this is a 5-cycle $v, s, w_1, w_2, t$. Among all choices of $(v, w_1, w_2, S, T)$ with these properties we take one in which $k = \lvert S \cap T \rvert$ is as large as possible. If $S = T$, then $S \cup \{w_1, w_2\}$ would span a $K_{r+1}$. So $k \le r - 2$.

Let $W = \{v, w_1, w_2\} \cup S \cup T$. The vertices $v, w_1, w_2$ are not in $S \cup T$: for example $w_1 \notin T$ because $w_1$ is not adjacent to $v$. So $\lvert W \rvert = 3 + 2(r - 1) - k = 2r + 1 - k$.

*Step 3: a vertex adjacent to all of $S \cap T$.* Let $x$ be any vertex of $G$ that is adjacent to every vertex of $S \cap T$. We claim that at least 3 vertices of $W$ are not adjacent to $x$. Here $x$ counts as not adjacent to itself, if it lies in $W$.

Suppose that at most 2 vertices of $W$ are not adjacent to $x$. As $G$ has no $K_{r+1}$, each of the sets @eq:tstb-four-cliques contains a vertex that is not adjacent to $x$, and this vertex is not in $S \cap T$. The sets $(S \setminus T) \cup \{w_1\}$ and $(T \setminus S) \cup \{w_2\}$ are disjoint. So each of them contains exactly one vertex that is not adjacent to $x$, say $y$ and $z$, and $x$ is adjacent to all other vertices of $W$. In particular $x$ is adjacent to $v$. The sets $S \cup \{v\}$ and $T \cup \{v\}$ need a vertex that is not adjacent to $x$ too, so $y \in S \setminus T$ and $z \in T \setminus S$. Therefore $x$ is adjacent to $v$, to $w_1$ and to $w_2$.

Let $S' = (S \setminus \{y\}) \cup \{x\}$ and $T' = (T \setminus \{z\}) \cup \{x\}$. Both span complete subgraphs on $r - 1$ vertices, also if $x = y$ or $x = z$. All vertices of $S'$ are adjacent to $v$ and $w_1$, and all vertices of $T'$ are adjacent to $v$ and $w_2$. So $(v, w_1, w_2, S', T')$ is a choice as in Step 2. But $S' \cap T'$ contains $S \cap T$ and $x$, and $x \notin S \cap T$ because $x$ is adjacent to every vertex of $S \cap T$. This contradicts the choice of $k$, and the claim is proved.

*Step 4: the count.* Let $X$ be the set of the vertices that are adjacent to all of $S \cap T$. Each vertex of $S \cap T$ is not adjacent to at most $n - \delta(G)$ vertices, so at most $k(n - \delta(G))$ vertices lie outside $X$. A vertex in $X$ has at most $\lvert W \rvert - 3$ neighbors in $W$. A vertex outside $X$ has at most $\lvert W \rvert - 1$. We count the pairs of a vertex of $W$ and a neighbor of it, and write $\delta$ for $\delta(G)$:
$$ \lvert W \rvert\, \delta \le \sum_{y \in W} d(y) \le (\lvert W \rvert - 3)\, n + 2 k (n - \delta) . $$
With $\lvert W \rvert = 2r + 1 - k$ this is
$$ (2r + 1 + k)\, \delta \le (2r - 2 + k)\, n , \qquad \text{so} \qquad \delta \le \left( 1 - \frac{3}{2r + 1 + k} \right) n . $$ {#eq:tstb-brandt}
The right side grows with $k$, and $k \le r - 2$. So $\delta \le \left( 1 - \frac{3}{3r - 1} \right) n = \frac{3r - 4}{3r - 1}\, n$. This contradicts the condition on $\delta(G)$.
:::

For the graph of @ex:tstb-join with $r = 3$ and $a = 1$ the configuration of the proof is the whole graph without two vertices: $v = c_1$, $w_1 = c_3$, $w_2 = c_4$, $S = \{c_2, z_1\}$ and $T = \{c_5, z_1\}$. Here $k = 1 = r - 2$ and $\lvert W \rvert = 6$. The bound @eq:tstb-brandt is $\delta \le \frac{5}{8} \cdot 8 = 5$, with equality.

::: pitfall pit:tstb-mean-degree (The mean degree is not enough)
The condition is on the smallest degree and not on the mean. Let $n \ge 5$, and take $K_{p,q}$ with $p = \lfloor \frac{n-1}{2} \rfloor$ and $q = \lceil \frac{n-1}{2} \rceil$. Delete one edge $xy$, and join a new vertex $w$ to $x$ and $y$, as in @sec:tstb-opening. This graph has no triangle and $\lfloor \frac{(n-1)^2}{4} \rfloor + 1$ edges, so its mean degree is close to $\frac{n}{2}$ for large $n$. But it has a 5-cycle, so it is not bipartite. The vertex $w$ of degree 2 is responsible.
:::

## The theorem and stability

The theorem gives a second way to stability. Let $G$ have no $K_{r+1}$ and $t_r(n) - \delta n^2$ edges with a small $\delta$. We delete vertices of small degree one after the other. It is possible to show that few vertices are deleted, and that the rest satisfies the condition of @thm:tstb-aes, so the rest is exactly $r$-partite. We do not write out this step. To clean up a graph first and to use an exact theorem then is a common pattern in extremal graph theory.

::: check chk:tstb-minimum-degree
1. A graph with 20 vertices has no $K_5$, and all its degrees are at least 15. Show that it is 4-partite.
2. What is the configuration $(v, w_1, w_2, S, T)$ in the pentagon, and what does @eq:tstb-brandt say?
3. Why does the theorem need $r \ge 2$ in the proof? Is the statement true for $r = 1$?
:::
