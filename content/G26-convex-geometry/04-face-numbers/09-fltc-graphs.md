---
title: Graphs of polytopes
---

## The graph and edges that go up

The cube $[0, 1]^3$ has $8$ vertices and $12$ edges, and each vertex lies in $3$ edges. The square pyramid has $5$ vertices and $8$ edges, and its apex lies in $4$ edges. Graphs, links and connected graphs are as in Section 4.4. The *degree* of a node is the number of links at it, and a *path* is a list of nodes in which each two neighbours are joined by a link.

::: definition def:fltc-graph (Graph of a polytope) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope. The **graph of a polytope** $P$ is the graph $G(P)$ whose nodes are the vertices of $P$, where a link joins two vertices if they are the two ends of an edge of $P$.
:::

For a set $H$ of vertices, the subgraph *induced* by $H$ has the nodes in $H$ and the links of $G(P)$ between them. It is *$k$-regular* if each of its nodes has degree $k$. If $P$ is simple of dimension $d$, then $G(P)$ is $d$-regular by @lem:fltc-simple-vertex, part 3. For $d = 3$ the converse holds, by @exr:fltc-vertex-figure.

Let $F$ be a face of $P$. The vertices and edges of $F$ are vertices and edges of $P$, by @lem:fltc-faces-of-face. Conversely, let $E$ be an edge of $P$ with both ends in $F$. Then $E \cap F$ is a face of $P$ by @prop:pltp-faces, part 5, and it is a convex set that holds both ends of the segment $E$. So $E \subseteq F$, and $E$ is an edge of $F$. Hence the subgraph induced by the vertices of $F$ is $G(F)$.

::: lemma lem:fltc-up-edge (An edge that goes up) {lean="none: Mathlib has no faces of polytopes"}
Let $R \subseteq \mathbb{R}^n$ be a nonempty polytope and $\ell$ a linear function.

1. If $v$ is a vertex of $R$ with $\ell(v) < \max_R \ell$, then $v$ is an end of an edge $[v, u]$ of $R$ with $\ell(u) > \ell(v)$.
2. The graph $G(R)$ is connected.
:::

::: proof
By @thm:pltp-main, $R = \{ x : \langle a_i, x \rangle \le b_i, \ i = 1, \dots, m \}$ for some rows. By @prop:pltp-faces, part 4, $R = \operatorname{conv} \operatorname{vert} R$, so $\max_R \ell$ is the largest value of $\ell$ at a vertex.

1. Let $u_0$ be a vertex with $\ell(u_0) = \max_R \ell$, so $u_0 \ne v$. Since $v$ is a vertex, $\{v\} = F(R, c)$ for some $c$. Each other vertex $w$ has $\langle c, w \rangle < \langle c, v \rangle$. Choose $\gamma < \langle c, v \rangle$ larger than $\langle c, w \rangle$ for each vertex $w \ne v$. The set $Q = \{ x \in R : \langle c, x \rangle = \gamma \}$ is bounded, and it is cut out by the rows of $R$ and the two rows $\pm \langle c, x \rangle \le \pm \gamma$. So $Q$ is a polytope by @thm:pltp-main. On the segment $[v, u_0]$ the value of $\langle c, x \rangle$ goes from above $\gamma$ to below $\gamma$. So the segment meets $Q$ at a point $y = (1 - t) v + t u_0$ with $0 < t < 1$, and $\ell(y) = (1 - t) \ell(v) + t \ell(u_0) > \ell(v)$. Since $Q = \operatorname{conv} \operatorname{vert} Q$, some vertex $q$ of $Q$ has $\ell(q) \ge \ell(y) > \ell(v)$. By the rank test of @prop:pltp-faces, part 4, the rows active at $q$ for $Q$ span $\mathbb{R}^n$. These are the rows in $I(q)$ and the two rows with $c$, so the rows $a_i$ with $i \in I(q)$ have rank at least $n - 1$. The face $E = R_{I(q)}$ has $I(E) \supseteq I(q)$, so it has dimension at most $1$ by @prop:pltp-faces, part 2. It contains $q$, and $q$ is not a vertex of $R$, since $\langle c, w \rangle \ne \gamma$ at each vertex $w$. So $E$ is an edge. Its ends are vertices of $R$, by @lem:fltc-faces-of-face, and $q$ lies strictly between them. The function $\langle c, x \rangle$ is affine on $E$ and equals $\gamma$ at $q$, so the two ends cannot both have $\langle c, x \rangle < \gamma$. Hence one end is $v$, and $E = [v, u]$. Write $q = (1 - s) v + s u$ with $0 < s < 1$. Then $\ell(q) > \ell(v)$ gives $\ell(u) > \ell(v)$.
2. By @lem:fltc-low-face with $F = R$, some linear function $\ell$ takes different values at any two vertices. Then exactly one vertex $w^{*}$ has $\ell(w^{*}) = \max_R \ell$. From any vertex, move along edges that go up, by part 1, as long as possible. The values of $\ell$ increase, so no vertex occurs twice, and the walk stops at $w^{*}$. So a path joins each vertex to $w^{*}$.
:::

## Balinski's theorem

Part 2 of @lem:fltc-up-edge says that a graph of a polytope is connected. A stronger statement is true: it stays connected after we remove a few vertices and their links. In the cube remove $S = \{ (1, 0, 0), (0, 1, 0) \}$. The plane $x_1 + x_2 + x_3 = 1$ holds $S$ and the vertex $v_0 = (0, 0, 1)$. From each remaining vertex above the plane, edges that go up lead to $(1, 1, 1)$, and from $v_0$ an edge goes down to $(0, 0, 0)$. @fig:fltc-graph shows these paths. The rest of the graph is connected, since $v_0$ joins the two parts.

::: figure fig:fltc-graph {fig=g26-fltc-graph width=0.6}
The graph of the cube $[0, 1]^3$ with the two vertices $(1, 0, 0)$ and $(0, 1, 0)$ removed, drawn as crosses. The shaded triangle is the part of the plane $x_1 + x_2 + x_3 = 1$ in the cube. Thick arrows go up to $(1, 1, 1)$ from the vertices on or above the plane, and one arrow goes down from $(0, 0, 1)$ to $(0, 0, 0)$.
:::

::: theorem thm:fltc-balinski (Balinski's theorem) {lean="none: Mathlib has no faces of polytopes"}
Let $P \subseteq \mathbb{R}^d$ be a polytope of dimension $d \ge 1$, and let $S$ be a set of at most $d - 1$ vertices of $P$. Then the graph that remains when we remove from $G(P)$ the vertices in $S$ and their links is connected.
:::

This is **Balinski's theorem**. The number $d - 1$ is the best possible in general: the $3$ neighbours of $0$ in the cube separate $0$ from $(1, 1, 1)$.

::: proof
By @prop:pltp-faces, part 4, $P$ is the convex hull of its vertices. It has dimension $d$, so it has at least $d + 1$ vertices. Choose a vertex $v_0 \notin S$. The at most $d - 1$ differences $s - v_0$ with $s \in S$ span a subspace of dimension at most $d - 1$, so some $g \ne 0$ is orthogonal to all of them. Let $\ell(x) = \langle g, x \rangle$ and $\alpha = \ell(v_0)$, so $\ell = \alpha$ on $S \cup \{v_0\}$. Since $\dim P = d$, the function $\ell$ is not constant on $P$. Let $\alpha_{+} = \max_P \ell$ and $\alpha_{-} = \min_P \ell$, so $\alpha_{-} \le \alpha \le \alpha_{+}$ and $\alpha_{-} < \alpha_{+}$. Let $F_{+} = F(P, g)$ and $F_{-} = F(P, -g)$.

The graphs $G(F_{+})$ and $G(F_{-})$ are connected by @lem:fltc-up-edge, part 2, and they are subgraphs of $G(P)$, as shown after @def:fltc-graph. If $\alpha < \alpha_{+}$, then $F_{+}$ has no vertex in $S$, since $\ell = \alpha_{+}$ on $F_{+}$. In the same way $F_{-}$ has no vertex in $S$ if $\alpha > \alpha_{-}$.

Let $w \notin S$ be a vertex with $\ell(w) \ge \alpha$. By @lem:fltc-up-edge, part 1, we can move from $w$ along edges that go up until we reach a vertex where $\ell = \alpha_{+}$, that is, a vertex of $F_{+}$. The walk stops, since $\ell$ increases at each step. After the first step $\ell > \alpha$, so the path avoids $S$. In the same way, with $-\ell$ in place of $\ell$, a vertex $w \notin S$ with $\ell(w) \le \alpha$ is joined to a vertex of $F_{-}$ by a path that avoids $S$.

If $\alpha_{-} < \alpha < \alpha_{+}$, then each vertex outside $S$ is joined to $G(F_{+})$ or to $G(F_{-})$, and $v_0$ is joined to both. If $\alpha = \alpha_{-}$, then each vertex outside $S$ has $\ell \ge \alpha$, and it is joined to $G(F_{+})$. If $\alpha = \alpha_{+}$, then each vertex outside $S$ is joined to $G(F_{-})$. In each case the remaining graph is connected.
:::

## The graph of a simple polytope

In this subsection $P \subseteq \mathbb{R}^d$ is a simple polytope of dimension $d \ge 1$. An *orientation* $O$ of $G(P)$ chooses a direction $u \to v$ for each link. It is *acyclic* if no directed path returns to its start. For a vertex $v$ let $\operatorname{in}(v)$ be the number of links directed into $v$. A *sink* of a set $H$ of vertices is a vertex $v \in H$ such that each link between $v$ and another vertex of $H$ is directed into $v$. The set $H$ is *initial* if each link between a vertex $v \in H$ and a vertex $u \notin H$ is directed $v \to u$. Put
$$ f^{O} = \sum_{v} 2^{\operatorname{in}(v)}, $$
and let $N$ be the number of nonempty faces of $P$.

For the cube take $\ell(x) = x_1 + 2 x_2 + 5 x_3$ of Section 4.5, and direct each edge to its higher end. Then $\operatorname{in}(v)$ is the number of edges that go down at $v$, so $f^{O} = 1 + 3 \cdot 2 + 3 \cdot 4 + 1 \cdot 8 = 27$ by $h = (1, 3, 3, 1)$. This equals $N = 8 + 12 + 6 + 1$. Our program runs through all $2^{12}$ orientations of the cube. The acyclic ones have $f^{O} \ge 27$, and $728$ of them have $f^{O} = 27$. For one of these $728$ orientations, the sets $H$ of part 3 of the next theorem are only some of the faces. Over all $728$ together, they are exactly the vertex sets of the $27$ nonempty faces.

::: theorem thm:fltc-kalai (Faces from the graph) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a simple polytope of dimension $d \ge 1$.

1. For each acyclic orientation $O$ of $G(P)$, $f^{O} \ge N$, with equality if and only if each nonempty face of $P$ has exactly one sink. Such an orientation is *good*.
2. Good orientations exist.
3. Let $H$ be a nonempty set of vertices and $k \ge 0$. Then $H$ is the vertex set of a face of dimension $k$ if and only if the subgraph induced by $H$ is connected and $k$-regular, and $H$ is initial for some good orientation.
:::

::: proof
Plan:

1. Count the pairs of a face and a sink of it; this gives part 1.
2. Direct the edges up for a general function that puts a face at the bottom; this gives part 2 and one half of part 3.
3. For the other half, the edges in $H$ at a sink $v$ of $H$ span a face $F$ at $v$.
4. Goodness puts the vertices of $F$ in $H$, and the connected graph on $H$ puts $H$ in $F$.

By the remark after @lem:fltc-simple-vertex, each set of $k$ edges at a vertex $v$ lies in exactly one face of dimension $k$, and each face $F \ni v$ arises from the set of its edges at $v$. By part 2 of that lemma, $F = P_J$ with $|J| = d - \dim F$, and by part 4 it holds exactly $\dim F$ edges at $v$. The links between $v$ and the other vertices of $F$ are the edges of $F$ at $v$, as shown after @def:fltc-graph.

1. A nonempty set $H$ has a sink when $O$ is acyclic: start in $H$, and follow links out of the current vertex into $H$. No vertex can occur twice, so the walk stops, and it stops at a sink. Now fix $v$. By the facts above, $v$ is a sink of a face $F \ni v$ if and only if all the edges of $F$ at $v$ are directed into $v$. So $v$ is a sink of exactly $2^{\operatorname{in}(v)}$ faces, one for each set of links into $v$. Hence $f^{O}$ is the sum, over the nonempty faces, of their numbers of sinks. Each number is at least $1$, and part 1 follows.
2. Let $F$ be a nonempty face. Take $\ell$ from @lem:fltc-low-face, and let $O_\ell$ direct each link to its end with the larger value of $\ell$. It is acyclic, since $\ell$ increases along each directed path. Let $F'$ be a nonempty face, and let $w'$ be its vertex with the largest value of $\ell$. By @lem:fltc-up-edge, part 1, for $F'$, each other vertex of $F'$ is the lower end of an edge of $F'$, so it is not a sink of $F'$. Each link from $w'$ to another vertex of $F'$ is directed into $w'$. So $F'$ has exactly one sink. Hence $O_\ell$ is good. A link from a vertex of $F$ to a vertex outside $F$ goes up, so $F$ is initial.
3. Let $F$ be a face of dimension $k$ with the vertex set $H$. The subgraph induced by $H$ is $G(F)$, which is connected by @lem:fltc-up-edge, part 2. It is $k$-regular by the facts above. By step 2, $H$ is initial for the good orientation $O_\ell$.
4. Conversely, let $H$ satisfy the conditions for $k$ and a good $O$. By step 1, $H$ has a sink $v$. Its $k$ links in $H$ are directed into $v$, and they lie in a face $F$ of dimension $k$, whose edges at $v$ are these links. So $v$ is a sink of $F$. Suppose that some vertices of $F$ lie outside $H$. They have a sink $u$ among themselves. A link from $u$ to a vertex of $F$ in $H$ is directed into $u$, since $H$ is initial. So $u \ne v$ is a second sink of $F$, which is false for a good $O$. Hence each vertex of $F$ lies in $H$. Each such vertex $w$ has $k$ edges of $F$, which are links in $H$, and $w$ has degree $k$ in $H$. So no link in $H$ leaves the vertex set of $F$. Since $H$ is connected, $H$ is the vertex set of $F$.
:::

Let $P'$ be a second simple polytope, and let $\varphi$ be an isomorphism of $G(P)$ onto $G(P')$. Then $\varphi$ carries acyclic orientations to acyclic orientations and keeps $f^{O}$. By parts 1 and 2 the good orientations are the acyclic ones with the least $f^{O}$, so $\varphi$ carries good orientations to good ones. By part 3 it carries the vertex sets of the nonempty faces of $P$ onto those of $P'$. A face is the convex hull of its vertices (@prop:pltp-faces, part 4), so the order of faces by inclusion is the order of these sets. Hence the face lattices of $P$ and $P'$ are isomorphic: the graph of a simple polytope determines its face lattice.

## Paths and the Hirsch conjecture

The *distance* of two vertices is the least number of links on a path that joins them, and the *diameter* of $G(P)$ is the largest distance. The cube $[0, 1]^d$ has $2d$ facets and diameter $d$ (@exr:fltc-zero-one).

In 1957 Hirsch stated, in the context of the simplex method of linear programming, that the graph of a polytope of dimension $d$ with $n$ facets has diameter at most $n - d$ [@santos2012]. The cube shows that this bound would be the best possible. Santos found a polytope of dimension $43$ with $86$ facets whose graph has diameter at least $44$ [@santos2012, Corollary 1.7]. So the conjecture is false. The same source states a smaller example of Matschke, Santos and Weibel, of dimension $20$ with $40$ facets and $36442$ vertices and with diameter $21$ [@santos2012, Theorem 1.12]. Neither result is proved here. For polytopes whose vertices have only the coordinates $0$ and $1$, the diameter is at most $d$ (@exr:fltc-zero-one). The Handbook gives this result to Naddef [@kalai2017, Theorem 19.3.10]. It is open whether the diameter has an upper bound that is a polynomial in $n$ and $d$ [@kalai2017, Problem 19.3.7].

::: check chk:fltc-graphs

1. The prism over a pentagon has $h = (1, 4, 4, 1)$ by Section 4.5. Find $f^{O_\ell}$ and compare it with the number of nonempty faces.
2. Find $3$ vertices of the cube whose removal leaves a graph that is not connected.
3. Which subsets of the vertices of the cube give a $1$-regular connected subgraph?
:::
