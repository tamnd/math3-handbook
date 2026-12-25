---
title: The fundamental group of a CW complex
---

Chapter 3 found the group of a graph (@thm:svk-graph-free), the effect of attaching discs (@thm:svk-attach-cell), and the fact that cells of dimension $3$ or more change nothing (@prop:svk-higher-cells). For a CW complex these three results fit together. The group depends only on the $2$-skeleton, and the cells give a presentation: one generator for each edge outside a maximal tree, and one relation for each $2$-cell.

## Connected complexes

::: lemma lem:cw-connected (Connected complexes) {lean="none: this library has not stated it yet"}
For a nonempty CW complex $X$, the following are equivalent.

1. $X$ is connected.
2. $X$ is path-connected.
3. The $1$-skeleton $X^1$ is a connected graph.
:::

::: proof
A path-connected space is connected, so 2 implies 1.

Assume 3. We show that each point $x$ of $X$ is joined by a path to a $0$-cell, by induction on the dimension $n$ of the open cell that contains $x$. For $n = 0$ there is nothing to show. For $n \ge 1$, write $x = \Phi_\alpha(y)$. A segment in $D^n$ joins $y$ to a point $z$ of $S^{n-1}$, so $\Phi_\alpha$ maps it to a path from $x$ to $\varphi_\alpha(z)$. The point $\varphi_\alpha(z)$ lies in a cell of lower dimension. Since $X^1$ is connected, two $0$-cells are joined by a path in $X^1$. So 3 implies 2.

Assume 1. The graph $X^1$ is the disjoint union of its components, which are open and closed subgraphs (@sec:svk-graphs). For each component $c$ we build open and closed sets $X^n_c \subseteq X^n$, disjoint for different $c$, with union $X^n$ and with $X^n_c \cap X^{n-1} = X^{n-1}_c$. Let $X^1_c = c$. For $n \ge 2$, the sphere $S^{n-1}$ is connected, so the image of each attaching map $\varphi_\alpha$ lies in one of the open and closed sets $X^{n-1}_c$. Let $X^n_c$ be $X^{n-1}_c$ together with the open $n$-cells attached in it. Its preimage in $X^{n-1}$ is $X^{n-1}_c$, and its preimage in each ball $D^n_\alpha$ is the whole ball or empty. So by part 3 of @lem:cw-attach, $X^n_c$ is closed, and so is its complement, the union of the other sets $X^n_{c'}$. Let $X_c$ be the union of the sets $X^n_c$. By condition 3 of @def:cw-complex, $X_c$ and its complement are closed in $X$. Since $X$ is connected, there is only one component $c$, which is 3.
:::

## The 2-skeleton

::: theorem thm:cw-two-skeleton (The group lives on the 2-skeleton) {lean="none: the proof needs the theorem of Seifert and van Kampen, which Mathlib does not have"}
Let $X$ be a connected CW complex, and let $x_0$ be a $0$-cell. The inclusion $X^2 \to X$ induces an isomorphism $\pi_1(X^2, x_0) \to \pi_1(X, x_0)$.
:::

::: proof
For $n \ge 2$, the skeleton $X^n$ is a CW complex with the same $1$-skeleton as $X$, so it is path-connected by @lem:cw-connected. For $n \ge 3$, the space $X^n$ comes from $X^{n-1}$ by attaching cells of dimension $n$. By @prop:svk-higher-cells for a family of cells, the inclusion induces an isomorphism $\pi_1(X^{n-1}, x_0) \to \pi_1(X^n, x_0)$. By induction, the inclusion $X^2 \to X^n$ induces an isomorphism for each $n \ge 2$.

Each $X^n$ is a subspace of $X$ by part 1 of @lem:cw-topology. So a map into $X$ whose image lies in $X^n$ is a continuous map into $X^n$. Let $\gamma$ be a loop in $X$ at $x_0$. Its image is compact, so it lies in some $X^n$ by @thm:cw-compact-finite. Its class in $\pi_1(X^n)$ comes from $\pi_1(X^2)$, so the map of the theorem is onto. Let $\gamma$ be a loop in $X^2$, and let $H \colon I \times I \to X$ be a homotopy with fixed ends from $\gamma$ to the constant loop. The image of $H$ is compact, so it lies in some $X^n$. Then $[\gamma] = 1$ in $\pi_1(X^n)$, and so $[\gamma] = 1$ in $\pi_1(X^2)$. Hence the map is injective.
:::

The compactness of loops and homotopies is the main point. For a complex of finite dimension $N$, the induction ends at $X^N = X$, and the argument with compact sets is not needed.

## A presentation from the cells

Let $X$ be a connected CW complex, and let $T$ be a maximal tree of the graph $X^1$ (@lem:svk-maximal-tree). Fix a $0$-cell $x_0$. For a vertex $v$, let $p_v$ be a path in $T$ from $x_0$ to $v$. For an edge $e$ from $v$ to $w$, the loop $\gamma_e = p_v \cdot e \cdot \bar{p}_w$ is the loop of @thm:svk-graph-free. For a $2$-cell $\beta$, choose a path $h_\beta$ in $X^1$ from $x_0$ to $\varphi_\beta(1)$. The class of $h_\beta \cdot \varphi_\beta \cdot \bar{h}_\beta$ in $\pi_1(X^1, x_0)$ is a word $r_\beta$ in the classes $[\gamma_e]$, for the edges $e$ outside $T$.

::: proposition prop:cw-presentation (A presentation from the cells) {lean="none: the proof needs the theorem of Seifert and van Kampen, which Mathlib does not have"}
With this notation, $\pi_1(X, x_0)$ has the presentation with one generator for each edge $e$ outside $T$ and one relation $r_\beta$ for each $2$-cell $\beta$.
:::

::: proof
By @thm:cw-two-skeleton we may replace $X$ by $X^2$. The group $\pi_1(X^1, x_0)$ is free on the classes $[\gamma_e]$ (@thm:svk-graph-free). The space $X^2$ comes from $X^1$ by attaching the $2$-cells. By @thm:svk-attach-cell for many discs, $\pi_1(X^2, x_0)$ is the quotient of this free group by the normal closure of the words $r_\beta$.
:::

The words $r_\beta$ can be read off when the attaching map runs along edges. Suppose that $\varphi_\beta$ runs once along the edges $e_1^{\epsilon_1}, \ldots, e_k^{\epsilon_k}$ in this order, where $\epsilon_i = \pm 1$ gives the direction. Let $v_0, v_1, \ldots, v_k = v_0$ be the vertices that it passes, with $v_0 = \varphi_\beta(1)$, and choose $h_\beta = p_{v_0}$. Then the loop is homotopic to the product of the loops $p_{v_{i-1}} \cdot e_i^{\epsilon_i} \cdot \bar{p}_{v_i}$, since each $\bar{p}_{v_i} \cdot p_{v_i}$ in the middle cancels. For an edge $e_i$ in $T$ the factor is a loop in the tree, which is contractible, so the factor is $1$. For an edge outside $T$ the factor is $[\gamma_{e_i}]^{\epsilon_i}$. So the relation $r_\beta$ is the word of the edges along the boundary of $\beta$, with the edges of $T$ deleted.

::: example ex:cw-presentations (Projective spaces)
For $n \ge 2$, the space $\mathbb{R}P^n$ has one cell in each dimension (@prop:cw-projective). Its $1$-skeleton is a circle, with one vertex and one edge $a$, and the tree is the vertex. The $2$-cell is attached along $a a$. So $\pi_1(\mathbb{R}P^n) \cong \langle a \mid a^2 \rangle \cong \mathbb{Z}/2$, as in @ex:svk-cyclic. The same holds for $\mathbb{R}P^\infty$. The $1$-skeleton of $\mathbb{C}P^n$ is a point, so $\mathbb{C}P^n$ is simply connected. A finite connected CW complex has a finite presentation of its group. By @thm:svk-every-group each group is the group of a CW complex of dimension at most $2$.
:::

The presentation depends on the structure, but the group does not. The torus shows this with the finer structure of @fig:cw-skeleta.

::: example ex:cw-torus-presentation (The torus from four squares)
Index the vertices of @fig:cw-skeleta by $v_{ij}$ for $i, j \in \{ 0, 1 \}$, read modulo $2$. Let $h_{ij}$ be the edge from $v_{ij}$ to $v_{i+1, j}$, and let $u_{ij}$ be the edge from $v_{ij}$ to $v_{i, j+1}$. The square $s_{ij}$ with the corner $v_{ij}$ is attached along $h_{ij} u_{i+1, j} h_{i, j+1}^{-1} u_{ij}^{-1}$. Take the tree $T$ with the edges $h_{00}$, $u_{00}$ and $u_{10}$. The five generators are $h_{10}$, $h_{01}$, $h_{11}$, $u_{01}$ and $u_{11}$. Delete the edges of $T$ from the four words:
$$ s_{00} \colon h_{01}^{-1} , \qquad s_{10} \colon h_{10} h_{11}^{-1} , \qquad s_{01} \colon h_{01} u_{11} u_{01}^{-1} , \qquad s_{11} \colon h_{11} u_{01} h_{10}^{-1} u_{11}^{-1} . $$
The first three relations give $h_{01} = 1$, $h_{11} = h_{10}$ and $u_{11} = u_{01}$. With $a = h_{10}$ and $b = u_{01}$, the last relation becomes $a b a^{-1} b^{-1}$. So the group is $\langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z}^2$, as in @prop:svk-surfaces.
:::

## Graphs as bouquets

A CW complex of dimension at most $1$ is a graph. The homotopy extension property of @thm:cw-hep now covers infinite graphs as well. The next proposition also uses the solved @exr:svk-tree-contractible of Chapter 3: each tree is contractible.

::: proposition prop:cw-graph-bouquet (A graph is a bouquet up to homotopy) {lean="none: Mathlib has no bouquet of circles"}
Let $X$ be a connected CW complex of dimension at most $1$, and let $T$ be a maximal tree. Then $X$ has the homotopy type of the bouquet of circles indexed by the edges outside $T$ (@def:svk-bouquet).
:::

::: proof
The tree $T$ is a subgraph, so it is a subcomplex. It is contractible by @exr:svk-tree-contractible, and by @lem:htpy-tree when it is finite. By @prop:cw-quotient-contractible, the quotient map $X \to X/T$ is a homotopy equivalence. The tree contains all vertices, so $X/T$ has one vertex, and each edge outside $T$ becomes a circle through it (@prop:spq-circle).
:::

This is the remark after @def:svk-bouquet, now with a proof of the homotopy extension property for all edges at once. For a finite graph with $V$ vertices and $E$ edges the bouquet has $E - V + 1$ circles, as in @cor:svk-graph-rank. The Cayley graph of $F_2$ is a tree, so it is contractible, and the bouquet is a point.

::: check chk:cw-fundamental-group
1. A CW complex $X$ has one $0$-cell, three $1$-cells $a$, $b$, $c$ and two $2$-cells attached along $a b c$ and $a c b$. Write a presentation of $\pi_1(X)$. Is the group abelian?
2. Why is $S^n$ simply connected for $n \ge 2$, by @thm:cw-two-skeleton and the structure of @ex:cw-sphere-one-cell?
3. In @ex:cw-torus-presentation, take the tree with the edges $h_{00}$, $h_{01}$ and $u_{00}$ instead. Which edges are the generators now?
:::
