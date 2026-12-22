---
title: The Tutte-Berge formula
---

The bound of @prop:gmat-deficiency-parity is exact. Tutte's theorem, applied to a larger graph, gives a formula for $\nu(G)$, and the sets that attain it prove that a matching is maximum.

## The formula

::: theorem thm:gmat-tutte-berge (The Tutte-Berge formula) {lean="none: Mathlib has Tutte's theorem only for perfect matchings; the form with the deficiency is a long proof"}
For every graph $G$ with $n$ vertices,
$$ \nu(G) = \frac{n - \operatorname{def}(G)}{2} = \min_{S \subseteq V(G)} \frac{n + \lvert S \rvert - \operatorname{odd}(G - S)}{2} . $$ {#eq:gmat-tutte-berge}
:::

::: proof
The two right sides are equal by the definition of $\operatorname{def}(G)$, and @prop:gmat-deficiency-parity gives $\nu(G) \le (n - \operatorname{def}(G))/2$. For the converse let $d = \operatorname{def}(G)$. Let $G'$ be $G$ with $d$ new vertices added, each adjacent to all other vertices, old and new. Then $G'$ satisfies the condition of @thm:gmat-tutte (@exr:gmat-tutte-berge-from-tutte), so it has a perfect matching $M'$. The edges of $M'$ at the new vertices are at most $d$. The other edges form a matching of $G$ with at least $(n + d)/2 - d = (n - d)/2$ edges.
:::

The **Tutte-Berge formula** @eq:gmat-tutte-berge contains Tutte's theorem: $G$ has a perfect matching exactly when $\nu(G) = n/2$, that is, when $\operatorname{def}(G) = 0$. Its other use is as a certificate. A matching and a set $S$ with equal values in the formula prove each other optimal.

## Barriers

::: definition def:gmat-barrier (Barrier)
A **barrier** of a graph $G$ is a set $S$ of vertices with $\operatorname{odd}(G - S) - \lvert S \rvert = \operatorname{def}(G)$.
:::

::: lean def:gmat-barrier
:::

A graph can have many barriers. If $G$ has a perfect matching, the empty set is a barrier. For an odd cycle the empty set is a barrier too, since it leaves one odd component and $\nu = (n - 1)/2$. @fig:gmat-barrier shows a barrier with three vertices.

::: figure fig:gmat-barrier {fig=d3-gmat-barrier width=0.75}
The hollow set $S = \{s_1, s_2, s_3\}$ is a barrier. The graph $G - S$ has the odd components $u_1$, $u_2$, $u_3$, $abc$ and $def$ and the even component $gh$, so $\operatorname{def}(G) = 5 - 3 = 2$ and $\nu(G) = (14 - 2)/2 = 6$.
:::

::: corollary cor:gmat-barrier-maximum (Barriers and maximum matchings) {lean="none: rests on the Tutte-Berge formula"}
1. Let $M$ be a matching of $G$ and $S$ a set of vertices with $2\lvert M \rvert = n - \operatorname{odd}(G - S) + \lvert S \rvert$. Then $M$ is a maximum matching and $S$ is a barrier.
2. Let $S$ be a barrier and $M$ a maximum matching. Then $M$ matches each vertex of $S$ to a vertex of an odd component of $G - S$, with different components for different vertices of $S$. In each odd component $K$ of $G - S$, exactly one vertex is not matched to a vertex of $K$. Each even component of $G - S$ is covered by edges of $M$ inside it.
:::

::: proof
For the first part, @prop:gmat-deficiency-parity gives $2\lvert M' \rvert \le n - \operatorname{def}_G(S) = 2\lvert M \rvert$ for every matching $M'$, so $M$ is maximum. Then $\operatorname{def}(G) = n - 2\lvert M \rvert = \operatorname{def}_G(S)$ by @thm:gmat-tutte-berge.

For the second part, follow the proof of @prop:gmat-deficiency-parity. Let $k$ be the number of vertices of $S$ that $M$ matches into odd components, with different components. Each other odd component contains a free vertex, so $M$ leaves at least $\operatorname{odd}(G - S) - k$ vertices free. It leaves exactly $\operatorname{def}(G) = \operatorname{odd}(G - S) - \lvert S \rvert$ vertices free, so $k = \lvert S \rvert$. Then the free vertices are exactly one in each odd component without a partner in $S$. So in each odd component one vertex is free or matched into $S$, and the others are matched inside it. All of $S$ is used, so the vertices of the even components are matched inside them.
:::

::: example
In @fig:gmat-barrier the matching $\{s_1 u_1, s_2 u_2, s_3 u_3, bc, de, gh\}$ has six edges and leaves $a$ and $f$ free. With $S$ it satisfies the first part of the corollary, so it is maximum. As the second part says, $S$ goes into three different odd components, the triangles each keep one vertex outside the matching inside them, and $gh$ is matched inside.
:::

@prop:gmat-hall-from-tutte derived Hall's theorem from Tutte's. For a bipartite graph, the barrier of @sec:gmat-gallai-edmonds also gives Kőnig's theorem (@thm:konig), with a vertex cover read from it (@exr:gmat-dulmage-mendelsohn).

::: check chk:gmat-tutte-berge
1. Find $\nu$ and a barrier of the star $K_{1,k}$ for $k \ge 2$.
2. Find a maximum matching of the graph of @fig:gmat-barrier in which $u_1$ is free.
3. Let $S$ be a barrier of $G$ and $M$ a maximum matching. Show that $M$ covers every vertex of $S$.
:::
