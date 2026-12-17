---
title: Vertex colorings and the chromatic number
---

A school holds six exams in one week: mathematics, physics, chemistry, biology, history and art. Two exams that share a student cannot take place at the same time. Mathematics shares a student with each of the other five. Around the other five there is a ring of conflicts: physics with chemistry, chemistry with biology, biology with history, history with art, and art with physics. How many time slots does the school need?

Make a graph with a vertex for each exam and an edge for each conflict. A plan of the week gives each vertex a slot, and the two ends of each edge must get different slots. This is a coloring of the graph, with the slots as colors. We answer the question in @ex:col-wheel.

## Colorings

::: definition def:coloring (Coloring)
Let $G$ be a graph with the vertex set $V$, and let $k \ge 1$ be an integer. A **coloring** of $G$ with $k$ colors, or a $k$-coloring, is a function $c \colon V \to \{1, \dots, k\}$ such that $c(u) \ne c(v)$ for each edge $uv$ of $G$. The graph $G$ is $k$-colorable if it has a $k$-coloring. For each color $i$, the set $c^{-1}(i)$ of the vertices of color $i$ is a color class.
:::

Some books call a coloring in our sense a proper coloring, and allow any function $V \to \{1, \dots, k\}$ as a coloring. In this chapter every coloring is proper. A $k$-coloring need not use all $k$ colors, so a $k$-colorable graph is also $(k+1)$-colorable.

A graph with $n$ vertices is $n$-colorable, since we can give each vertex a color of its own. So the least $k$ in the next definition exists.

::: definition def:chromatic-number (Chromatic number)
The **chromatic number** $\chi(G)$ of a graph $G$ with at least one vertex is the least $k$ such that $G$ is $k$-colorable.
:::

To prove that $\chi(G) = k$ you must do two things. You give a coloring with $k$ colors, which shows $\chi(G) \le k$. Then you prove that no coloring with $k - 1$ colors exists, which shows $\chi(G) \ge k$. The first half is a single example. The second half is a statement about all colorings, and it needs an argument.

::: example ex:col-first-values (First chromatic numbers)
1. The complete graph $K_n$ has $\chi(K_n) = n$. Any two vertices are joined by an edge, so they need different colors, and $n$ colors are enough.
2. A graph with at least one vertex and no edges has chromatic number 1: one color serves for all vertices.
3. A graph with at least one edge has chromatic number at least 2, since the two ends of the edge differ.
4. The map of @fig:map-coloring has chromatic number 4. The figure gives a coloring with four colors, and the caption names an obstacle to three colors, which we explain in @ex:col-wheel.
:::

::: example ex:col-not-coloring (A function that is not a coloring)
Number the vertices of the cycle $C_4$ as $1, 2, 3, 4$ around it, and give them the colors $1, 1, 2, 2$. This is a function from the vertices to $\{1, 2\}$, but it is not a coloring: the edge from vertex 1 to vertex 2 has both ends of color 1. The colors $1, 2, 1, 2$ give a 2-coloring, so $\chi(C_4) = 2$.
:::

## Cliques and independent sets

The two kinds of vertex sets below give the first lower bounds on the chromatic number.

::: definition def:col-clique-independent (Cliques and independent sets)
Let $G$ be a graph. A set $S$ of vertices is a **clique** if any two vertices of $S$ are joined by an edge. It is an **independent set** if no two vertices of $S$ are joined by an edge. The **clique number** $\omega(G)$ is the largest size of a clique, and the **independence number** $\alpha(G)$ is the largest size of an independent set.
:::

Each color class of a coloring is an independent set, since an edge inside a class would have two ends of one color. So a coloring with $k$ colors is the same thing as a partition of the vertices into $k$ independent sets, where we allow empty parts.

::: proposition prop:col-lower-bounds (Two lower bounds)
Let $G$ be a graph with $n \ge 1$ vertices. Then
$$ \chi(G) \ge \omega(G) \qquad \text{and} \qquad \chi(G) \ge \frac{n}{\alpha(G)} . $$ {#eq:col-lower-bounds}
:::

::: proof
Let $c$ be a coloring with $k = \chi(G)$ colors. The vertices of a clique $S$ have pairwise different colors, so $c$ is injective on $S$ and $\lvert S \rvert \le k$. This holds for a largest clique, so $\omega(G) \le k$. For the second bound, the $k$ color classes are independent sets, so each has at most $\alpha(G)$ vertices. They partition the vertex set, so $n \le k \, \alpha(G)$.
:::

::: lean prop:col-lower-bounds
:::

::: example ex:col-wheel (The exams of the school)
The graph of the exams is the wheel $W_5$: a hub, mathematics, joined to the five vertices of a cycle $C_5$. A triangle is a clique, and $W_5$ has no clique of size 4. So $\omega(W_5) = 3$, and the first bound gives $\chi(W_5) \ge 3$.

We can do better. In $C_5$ an independent set has at most 2 vertices, since three vertices of a 5-cycle always include two neighbours. So $\alpha(C_5) = 2$ and by @eq:col-lower-bounds the cycle $C_5$ needs at least $5/2$, that is 3, colors. The hub is joined to all five vertices of the cycle, so it needs a color that the cycle does not use. Hence $\chi(W_5) \ge 4$. Four colors are enough: color the cycle $1, 2, 1, 2, 3$ and the hub 4. The school needs four slots.
:::

The country with color 4 in @fig:map-coloring is the hub of a wheel $W_5$ in the same way. Its five neighbours form a 5-cycle, and so the map needs four colors.

A graph $H$ that is a subgraph of $G$ needs no more colors than $G$: a coloring of $G$, restricted to the vertices of $H$, is a coloring of $H$. So $\chi(H) \le \chi(G)$. This is how we used the cycle inside the wheel. In Lean with Mathlib, `SimpleGraph.Colorable.mono` says this for colorability.

::: pitfall pit:col-clique-not-enough (A large chromatic number needs no large clique)
It is tempting to think that a graph needs many colors only because it has a large clique. The wheel $W_5$ shows that this is false: $\omega(W_5) = 3$ but $\chi(W_5) = 4$. The gap can be as large as you like. In @exr:col-mycielski you build graphs with no triangle at all, so with $\omega = 2$, and with any chromatic number you wish.
:::

::: check chk:col-colorings
1. Find $\chi(C_6)$, with a coloring and an argument for the lower bound.
2. Find $\omega$ and $\alpha$ of the complete bipartite graph $K_{3,4}$.
3. A graph has 10 vertices and independence number 3. What does @prop:col-lower-bounds say about its chromatic number?
:::
