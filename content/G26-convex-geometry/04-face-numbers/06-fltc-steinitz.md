---
title: Polytopes in space
---

## Three inequalities

The prism over a triangle has $V = 6$ vertices, $E = 9$ edges and $F = 5$ facets. Euler's relation for $d = 3$ says $V - E + F = 2$, and here $6 - 9 + 5 = 2$. Each facet has at least $3$ edges and each edge lies in $2$ facets, so $2E \ge 3F$. Each vertex lies in at least $3$ edges, so $2E \ge 3V$, and here $18 \ge 18$. No polytope of dimension $3$ has $E = 7$. Indeed $V + F = 9$, but $3V \le 14$ and $3F \le 14$ give $V, F \le 4$. This section shows that these three conditions are the only ones. @fig:fltc-region shows the region that they give.

From $V - E + F = 2$ the inequality $2E \ge 3F$ is the same as $F \le 2V - 4$, and $2E \ge 3V$ is the same as $V \le 2F - 4$. Together they give $V \le 2(2V - 4) - 4$, so $V \ge 4$, and in the same way $F \ge 4$.

## Putting a pyramid on a facet

In this subsection $P \subseteq \mathbb{R}^d$ is a polytope of dimension $d \ge 2$ with $0 \in \operatorname{int} P$, written as $P = \{ x : \langle a_i, x \rangle \le 1, \ i = 1, \dots, m \}$ with one row for each facet $F_i$, as in Section 4.3. Let $T = F_1$ and $y \in \operatorname{relint} T$. Then $I(y) = I(T) = \{1\}$ by @prop:pltp-faces, part 2, so $\langle a_i, y \rangle < 1$ for $i \ne 1$. Hence there is an $\varepsilon > 0$ with $(1 + \varepsilon) \langle a_i, y \rangle < 1$ for all $i \ne 1$. Put $p = (1 + \varepsilon) y$ and $P' = \operatorname{conv}(P \cup \{p\})$.

::: lemma lem:fltc-stacking (A pyramid on a facet) {lean="none: Mathlib has no faces of polytopes"}
Let $P$, $T$, $y$, $\varepsilon$ and $p$ be as above. The faces of $P'$ are the faces of $P$ other than $T$ and $P$, the point $\{p\}$, the sets $\operatorname{conv}(H \cup \{p\})$ for the nonempty proper faces $H$ of $T$, and $P'$. The face $\operatorname{conv}(H \cup \{p\})$ has dimension $\dim H + 1$.
:::

::: proof
Plan:

1. Write each point of $P'$ as $(1 - \lambda) x + \lambda p$ with $x \in P$.
2. Compare $h_P(w)$ with $\langle p, w \rangle$ to find $F(P', w)$.
3. Find which faces of $P$ occur in each case.

By @prop:cvxh-combinations a point of $P'$ is a convex combination of $p$ and points of $P$. The points of $P$ combine to one point $x \in P$, since $P$ is convex. So each point of $P'$ is $x' = (1 - \lambda) x + \lambda p$ with $x \in P$ and $0 \le \lambda \le 1$. Then $\langle w, x' \rangle \le \max(h_P(w), \langle p, w \rangle)$. For $w = 0$ we get $F(P', 0) = P'$. For $w \ne 0$ the face $F(P, w)$ is not $P$, since $0 \in \operatorname{int} P$, and there are three cases.

1. If $h_P(w) > \langle p, w \rangle$, then equality holds only for $\lambda = 0$ and $x \in F(P, w)$. So $F(P', w) = F(P, w)$.
2. If $h_P(w) < \langle p, w \rangle$, then $F(P', w) = \{p\}$. This happens for $w = a_1$, since $h_P(a_1) = 1 < 1 + \varepsilon$.
3. If $h_P(w) = \langle p, w \rangle$, then $F(P', w) = \operatorname{conv}(H \cup \{p\})$ with $H = F(P, w)$.

The face $T$ does not occur in case 1. Indeed $y$ lies in the open segment from $0$ to $p$, and $0 \in \operatorname{int} P$. If $\langle w, \cdot \rangle$ takes its maximum on $P'$ at $y$, then it is constant on this segment, so $p$ lies in the face too.

Let $G$ be a nonempty proper face of $P$ other than $T$, and $w = \sum_{i \in I(G)} \mu_i a_i$ with all $\mu_i > 0$. For $x \in P$ we have $\langle w, x \rangle \le \sum_i \mu_i$, with equality exactly if $x \in P_{I(G)} = G$. So $F(P, w) = G$ and $h_P(w) = \sum_i \mu_i$. Also
$$ h_P(w) - \langle p, w \rangle = \sum_{i \in I(G), \, i \ne 1} \mu_i \bigl(1 - (1 + \varepsilon) \langle a_i, y \rangle\bigr) - [1 \in I(G)] \, \varepsilon \mu_1 . $$
Here $[1 \in I(G)]$ is $1$ if $1 \in I(G)$ and $0$ otherwise. Each term of the sum is positive. If $1 \notin I(G)$, then $G$ occurs in case 1. If $1 \in I(G)$, then $G \subsetneq T$, and $I(G)$ has an element other than $1$. A small $\mu_1$ gives case 1, and the value of $\mu_1$ that makes the difference $0$ gives case 3 with $H = G$.

It remains to show that each $H$ in case 3 is a nonempty proper face of $T$. Let $c = h_P(w) = \langle p, w \rangle$. Then $c > 0$, since $0 \in \operatorname{int} P$ and $w \ne 0$, so $\langle w, y \rangle = c/(1 + \varepsilon) < c$ and $y \notin H$. Suppose that $x \in H$ has $\langle a_1, x \rangle < 1$. Since $\langle a_1, p \rangle > 1$, the open segment from $x$ to $p$ has a point $q$ with $\langle a_1, q \rangle = 1$, and $\langle a_i, q \rangle < 1$ for $i \ne 1$. So $q \in P$, $I(q) = \{1\} = I(T)$, and $\langle w, q \rangle = c$, so $q \in H$. By @prop:pltp-faces, part 2, $I(H) \subseteq I(q) = \{1\}$ and $H = P_{I(H)} \supseteq T \ni y$, which is false. So $H \subseteq T$, and $H \ne T$ since $y \notin H$. By @lem:fltc-faces-of-face, $H$ is a face of $T$.

Finally $\langle a_1, p \rangle \ne 1$, so $p \notin \operatorname{aff} T \supseteq \operatorname{aff} H$, and $\dim \operatorname{conv}(H \cup \{p\}) = \dim H + 1$.
:::

For $d = 3$ and a triangle $T$, the step removes $T$ and adds the vertex $p$, the $3$ edges from $p$ to the corners of $T$, and $3$ triangles. So $(V, E, F)$ becomes $(V + 1, E + 3, F + 2)$, and the new polytope again has a triangle.

## All triples

::: theorem thm:fltc-three-vectors (Face numbers in dimension 3) {lean="none: Mathlib has no faces of polytopes"}
Integers $V, E, F$ are the numbers of vertices, edges and facets of a polytope of dimension $3$ if and only if
$$ V - E + F = 2, \qquad 2E \ge 3F, \qquad 2E \ge 3V. $$
:::

::: proof
Let $P$ be a polytope of dimension $3$. By @thm:fltc-euler, $V - E + F = 1 - (-1)^3 = 2$. Each facet is a polygon. A polygon has at least $3$ vertices, since its vertices span a plane, and it has as many edges as vertices by @thm:fltc-euler for $d = 2$. Each edge is a ridge, so it lies in exactly two facets by @prop:pltp-ridge. Count the pairs (edge, facet) with the edge in the facet: there are $2E$ of them and at least $3F$. Now translate $P$ so that $0 \in \operatorname{int} P$. By @prop:pltp-polar-faces the polar $P^\circ$ has $F$ vertices, $E$ edges and $V$ facets, so the same count gives $2E \ge 3V$.

Conversely, let the integers $V, E, F$ satisfy the three conditions. First let $V \le F$, and put $m = 2V - F - 1$. Then $m \ge 3$, since $F \le 2V - 4$. By @lem:fltc-pyramid-prism the pyramid over a polygon with $m$ corners has $m + 1$ vertices, $2m$ edges and $m + 1$ facets, and $m$ of its facets are triangles. Put a pyramid on a triangle $F - V$ times by @lem:fltc-stacking, with a translation before each step. The result has
$$ m + 1 + (F - V) = V \text{ vertices}, \qquad m + 1 + 2(F - V) = F \text{ facets}, $$
and $E$ edges by Euler's relation. If $V > F$, the triple $(F, E, V)$ satisfies the conditions with $F < V$. Take a polytope with this triple and with $0$ in its interior. By @prop:pltp-polar-faces its polar has the triple $(V, E, F)$.
:::

The square pyramid is the case $V = F = 5$, with $m = 4$ and no step. For $(5, 9, 6)$ we get $m = 3$: a pyramid on a facet of the tetrahedron gives the bipyramid over a triangle. Its polar is the prism over a triangle, with $(6, 9, 5)$. Our program builds the triples with $V, F \le 40$ by this route, finds all $685$ triples of the region, and finds no triple with $E = 7$.

A polytope of dimension $3$ has *regular type* $(p, q)$ if each facet has $p$ edges and each vertex lies in $q$ edges. Then $pF = 2E = qV$, and Euler's relation gives $2E/q - E + 2E/p = 2$, that is,
$$ \frac{1}{p} + \frac{1}{q} = \frac{1}{2} + \frac{1}{E} > \frac{1}{2}. $$
Here $p, q \ge 3$. If $p, q \ge 4$, the left side is at most $1/2$, so one of them is $3$ and the other is at most $5$. The solutions are $(3, 3)$, $(3, 4)$, $(4, 3)$, $(3, 5)$ and $(5, 3)$, with $E = 6, 12, 12, 30, 30$. These are the types of the tetrahedron, the octahedron, the cube, the icosahedron and the dodecahedron of Section 4.1. So there are at most five regular types.

## Steinitz' theorem

The vertices and edges of a polytope $P$ form a graph: its nodes are the vertices, and two nodes are linked if they are the two ends of an edge. Section 4.9 studies this graph. A graph is *planar* if it can be drawn in the plane with no two links crossing. It is *$3$-connected* if it has at least $4$ nodes and stays connected after any two nodes and their links are taken away.

::: theorem thm:fltc-steinitz (Steinitz' theorem) {lean="none: the theorem is stated here and not proved"}
A graph is the graph of a polytope of dimension $3$ if and only if it is planar and $3$-connected.
:::

We do not prove this theorem here. It is Theorem 15.1.3 of [@henkrichtergebertziegler2017], which cites Satz 43 on page 77 of the 1922 article of Steinitz, and Theorem 19.1.2 of [@kalai2017]. Section 4.9 proves one part: the graph of each polytope of dimension $d$ stays connected after any $d - 1$ vertices are taken away.

::: check chk:fltc-steinitz

1. Which of the triples $(7, 12, 7)$ and $(5, 7, 4)$ belong to polytopes of dimension $3$?
2. Which polytope does the proof of @thm:fltc-three-vectors give for $(6, 10, 6)$?
3. A polytope of dimension $3$ has $8$ vertices and $6$ facets. How many edges has it, and is its type regular if each facet has $4$ edges?
:::
