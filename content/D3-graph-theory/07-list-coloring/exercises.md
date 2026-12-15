---
title: Exercises
---

::: exercise exr:lcol-small {level=1 compute=true}
Find the choice numbers of the path $P_4$, the star $K_{1,4}$, the cycles $C_4$ and $C_5$, the complete graph $K_4$ and the wheel $W_4$ with four rim vertices. Check your values with `Choosable` in `examples/D3/listcolor`, with lists from the colors $1, \dots, 5$.
:::

::: exercise exr:lcol-c4-lists {level=1}
Let the 4-cycle $v_1 v_2 v_3 v_4$ have the lists $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, $\{4, 1\}$. Find all $L$-colorings.
:::

::: exercise exr:lcol-kernel-small {level=1}
The directed graph $D$ has the vertices $1, \dots, 5$ and the arcs $12$, $23$, $34$, $45$, $51$ and $13$. Find all kernels of $D$. Does the directed 5-cycle without the arc $13$ have a kernel?
:::

::: exercise exr:lcol-k33 {level=2}
Show that $\operatorname{ch}(K_{3,3}) = 3$. Let the sides be $A$ and $B$, with lists of size 3. Consider first the case in which two lists on $A$ share a color.
:::

::: exercise exr:lcol-k24 {level=2 compute=true}
Show that $\operatorname{ch}(K_{2,4}) = 3$. Use the lists of @sec:lcol-two-choosable for the lower bound and the coloring number for the upper bound. Then check with `BadLists` that $K_{2,3}$ has no bad lists of size 2.
:::

::: exercise exr:lcol-trees {level=2}
Show that every tree with at least one edge has choice number 2. Which forests are 1-choosable?
:::

::: exercise exr:lcol-planar-bipartite {level=2}
Complete the proof of @cor:lcol-planar-bipartite.

1. Let $G$ be a graph in which every set $S$ of edges meets at least $|S|/2$ vertices. Build a bipartite graph with the edges of $G$ on one side and two copies of each vertex on the other side. Use @thm:hall to show that $G$ has an orientation with all out-degrees at most 2.
2. Show that every Eulerian subgraph of an orientation of a bipartite graph has an even number of arcs.
:::

::: exercise exr:lcol-acyclic-kernel {level=2}
Let $D$ be a directed graph without directed cycles.

1. Show that $D$ has a vertex with out-degree 0.
2. Show that $D$ has a kernel. Start with the vertices of out-degree 0, and remove them and the vertices with an arc into them.
3. Deduce that $D$ is kernel-perfect, and that @thm:lcol-kernel-coloring contains the greedy bound $\operatorname{ch}(G) \le \operatorname{col}(G)$.
:::

::: exercise exr:lcol-even-cycle-kernel {level=3}
Orient an even cycle $C_{2n}$ around the cycle. Show that this orientation is kernel-perfect, and deduce from @thm:lcol-kernel-coloring a second proof that even cycles are 2-choosable. Why does the argument fail for odd cycles?
:::

::: exercise exr:lcol-precolor {level=3}
Let $G$ be a planar graph with lists of size 5, and let $v$ be a vertex. Use @thm:lcol-thomassen to show that every color of $L(v)$ extends to an $L$-coloring of $G$. Then let $uv$ be an edge, and show that any two different colors from $L(u)$ and $L(v)$ extend.
:::

::: exercise exr:lcol-many-sides {level=3}
Let $k \ge 2$. Show that $K_{k, k^k}$ is not $k$-choosable. Give the $k$ vertices of the small side disjoint lists $A_1, \dots, A_k$ of size $k$, and give each vertex of the large side one of the $k^k$ sets that meet every $A_i$ in one color.
:::

::: exercise exr:lcol-thomassen-paper {level=4}
Read Thomassen's paper [@thomassen1994]. It is short. Compare its proof with the proof of @thm:lcol-thomassen, and explain how it reduces a general plane graph to a near-triangulation.
:::

::: exercise exr:lcol-voigt-paper {level=4}
Read Voigt's paper [@voigt1993]. Describe her graph, count its vertices, and compare it with the graph $H$ of @sec:lcol-voigt.
:::

::: exercise exr:lcol-galvin-paper {level=4}
Read Galvin's paper [@galvin1995]. Explain how its proof uses stable matchings, and how it covers bipartite multigraphs.
:::

::: exercise exr:lcol-alon-tarsi-paper {level=4}
Read Alon and Tarsi [@alon1992]. State the result on polynomials that their proof uses, and explain why it gives @thm:lcol-alon-tarsi.
:::
