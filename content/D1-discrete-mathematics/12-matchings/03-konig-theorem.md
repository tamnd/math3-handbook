---
title: Kőnig's theorem
---

## Matchings and covers in bipartite graphs

In @sec:matchings-covers we saw that $\nu(G) \le \beta(G)$ for every graph, and that the two numbers differ for odd cycles. For bipartite graphs they agree. Kőnig proved this in 1931 [@konig1931], and Egerváry gave a form with weights in the same year [@egervary1931].

::: theorem thm:konig (Kőnig's theorem)
In a bipartite graph $G$ the largest size of a matching equals the smallest size of a vertex cover: $\nu(G) = \beta(G)$.
:::

::: lean thm:konig
:::

@fig:konig-cover shows both objects for the graph of @fig:matching. The proof below derives the theorem from @thm:hall. Let $X$ and $Y$ be the sides of $G$, and let
$$ d = \max_{S \subseteq X} \bigl( \lvert S \rvert - \lvert N(S) \rvert \bigr) , $$
the largest [deficiency]{.idx} of a set. The empty set gives $0$, so $d \ge 0$, and Hall's condition says exactly that $d = 0$.

::: figure fig:konig-cover {fig=d1-konig-cover width=0.75}
Left: a matching with four edges in the graph of @fig:matching. Right: the vertex cover $\{x_1, x_3, y_1, y_3\}$, with four vertices. By @prop:match-weak-duality each proves that the other is optimal.
:::

::: proof
First we find a vertex cover with $\lvert X \rvert - d$ vertices. Let $S_0 \subseteq X$ be a set with $\lvert S_0 \rvert - \lvert N(S_0) \rvert = d$, and let $C = (X \setminus S_0) \cup N(S_0)$. An edge $xy$ with $x \in S_0$ has $y \in N(S_0)$, and an edge with $x \notin S_0$ has $x \in C$. So $C$ is a vertex cover, and $\lvert C \rvert = \lvert X \rvert - \lvert S_0 \rvert + \lvert N(S_0) \rvert = \lvert X \rvert - d$.

Next we find a matching with $\lvert X \rvert - d$ edges. Add $d$ new vertices to $Y$, each adjacent to all vertices of $X$, and call the new graph $G'$. A nonempty set $S \subseteq X$ has $\lvert N(S) \rvert + d \ge \lvert S \rvert$ neighbours in $G'$, by the choice of $d$. So by @thm:hall, $G'$ has a matching that covers $X$. At most $d$ of its edges end at new vertices. The other edges, at least $\lvert X \rvert - d$ of them, form a matching of $G$.

So $\beta(G) \le \lvert X \rvert - d \le \nu(G)$. Together with $\nu(G) \le \beta(G)$ from @prop:match-weak-duality, all three numbers are equal.
:::

The proof gives a formula for the size of a maximum matching, the [defect form]{.idx} of Hall's theorem:
$$ \nu(G) = \lvert X \rvert - \max_{S \subseteq X} \bigl( \lvert S \rvert - \lvert N(S) \rvert \bigr) . $$ {#eq:match-defect}
In @fig:hall-violator the set $S = \{x_2, x_4, x_5\}$ has the deficiency $3 - 2 = 1$, so $\nu(G) = 5 - 1 = 4$, and the cover of the proof is $(X \setminus S) \cup N(S) = \{x_1, x_3, y_1, y_3\}$, the cover of @fig:konig-cover.

## Lines in a table

Kőnig stated the theorem for tables of zeros and ones. Write a bipartite graph as a table with a row for each vertex of $X$ and a column for each vertex of $Y$, with 1 in the cell $(x, y)$ when $xy$ is an edge. A matching is a set of ones with no two in a row or a column. A vertex cover is a set of rows and columns, called lines, that together contain all the ones.

::: example ex:match-lines (Ones and lines)
The graph of @fig:matching gives the table
$$ \begin{bmatrix} 1 & 1 & 0 & 0 & 0 \\ 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & 1 & 1 \\ 1 & 0 & 0 & 0 & 0 \\ 1 & 0 & 1 & 0 & 0 \end{bmatrix} . $$
The ones in the cells $(1, 2)$, $(2, 3)$, $(3, 4)$ and $(4, 1)$ lie in different rows and columns. The rows 1 and 3 and the columns 1 and 3 contain all ones. By @thm:konig no five ones lie in different rows and columns, since four lines suffice.
:::

The theorem says: the largest number of ones with no two in a line equals the smallest number of lines that contain all ones. It is the first of many theorems in which a largest packing equals a smallest covering. Another is the theorem on flows and cuts in networks, in a later volume.

::: pitfall pit:match-konig-bipartite (Kőnig needs a bipartite graph)
In the triangle $K_3$ a matching has one edge, but a vertex cover needs two vertices. The proof above fails because the triangle has no sides $X$ and $Y$. For graphs that are not bipartite, @sec:tutte-theorem gives a different condition.
:::

::: check chk:match-konig
1. Find $\nu(K_{m,n})$ and a vertex cover of the same size.
2. Find a maximum matching and a minimum vertex cover of the path $P_6$.
3. The cube graph $Q_3$ is bipartite and 3-regular. Find $\nu(Q_3)$ and $\beta(Q_3)$.
:::
