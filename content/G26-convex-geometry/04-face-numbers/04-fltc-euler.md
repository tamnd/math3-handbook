---
title: Euler's relation
---

## The alternating count

Let $P$ be a polytope, and let $U$ be a union of faces of $P$. Put
$$ \chi(U) = \sum_{H} (-1)^{\dim H}, $$
where the sum runs over the nonempty faces $H$ of $P$ with $H \subseteq U$. We call $\chi(U)$ the *alternating count* of $U$. If $G$ is a face of dimension $e$, then the faces of $P$ in $G$ are the faces of $G$ (@lem:fltc-faces-of-face), so $\chi(G) = f_0(G) - f_1(G) + \dots + (-1)^e f_e(G)$. For the same reason $\chi(U)$ does not change if we count the faces of a face $G \supseteq U$ in place of the faces of $P$.

Count along the line shelling $z_+, x_+, y_+, x_-, y_-, z_-$ of the cube from @sec:fltc-shelling. After $j$ facets the union holds these numbers of faces:

| $j$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| vertices | $4$ | $6$ | $7$ | $8$ | $8$ | $8$ |
| edges | $4$ | $7$ | $9$ | $11$ | $12$ | $12$ |
| squares | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| $\chi$ | $1$ | $1$ | $1$ | $1$ | $1$ | $2$ |

The count stays $1$ until the last facet closes the surface, and then it jumps to $2$. The reason is the rule of inclusion and exclusion.

::: lemma lem:fltc-chi-additive (The alternating count is additive) {lean="none: Mathlib has no faces of polytopes"}
Let $U$ and $V$ be unions of faces of a polytope $P$. Then $U \cap V$ is a union of faces, and $\chi(U \cup V) = \chi(U) + \chi(V) - \chi(U \cap V)$.
:::

::: proof
A nonempty face $H \subseteq U \cup V$ lies in one of the faces $K$ that make up $U$ or $V$. A point of $\operatorname{relint} H$ lies in some $K$, and then $H \cap K$ is a face of $H$ that meets $\operatorname{relint} H$, so $H \cap K = H$ by @prop:pltp-faces, part 3. So the faces in $U \cup V$ are the faces in $U$ together with the faces in $V$, and the faces in both are the faces in $U \cap V$. Also $U \cap V$ is the union of the faces $K \cap K'$ with $K$ in $U$ and $K'$ in $V$. Now count with signs.
:::

For a polytope $G$ of dimension $e \ge 1$, let $\partial G$ be the union of its facets. By @thm:pltp-facets, part 3, each proper nonempty face of $G$ lies in a facet, and $G$ itself does not, by the first step of the last proof. So $\chi(\partial G) = f_0(G) - f_1(G) + \dots + (-1)^{e-1} f_{e-1}(G)$.

## Euler's relation in all dimensions

::: theorem thm:fltc-euler (Euler's relation) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope of dimension $d \ge 1$. Then **Euler's relation** holds:
$$ f_0 - f_1 + f_2 - \dots + (-1)^{d-1} f_{d-1} = 1 - (-1)^d. $$
With $f_{-1} = f_d = 1$ this reads $\sum_{i=-1}^{d} (-1)^i f_i = 0$.
:::

For $d = 3$ the relation is $V - E + F = 2$, and for $d = 4$ it is $f_0 - f_1 + f_2 - f_3 = 0$, as in @sec:fltc-opening. For a polygon it says $f_0 = f_1$.

::: proof
We prove by induction on $d \ge 0$ that each polytope $P$ of dimension $d$ has these properties.

(a) $\chi(P) = 1$.

(b) If $d \ge 1$, $F_1, \dots, F_m$ is a line shelling of $P$ and $1 \le j < m$, then $\chi(F_1 \cup \dots \cup F_j) = 1$.

(c) If $d \ge 1$, then $\chi(\partial P) = 1 - (-1)^d$.

A point has $\chi = 1$. A segment has $\chi = 2 - 1 = 1$, its facets are two points, $\chi(F_1) = 1$ and $\chi(\partial P) = 2$. So the claims hold for $d = 0$ and $d = 1$. Let $d \ge 2$, and assume them for $d - 1$. Take a line shelling $F_1, \dots, F_m$ of $P$, which exists by @sec:fltc-shelling, and let $V_j = F_1 \cup \dots \cup F_j$ and $U_j = F_j \cap V_{j-1}$.

By (a) for $F_1$, $\chi(V_1) = 1$. Let $1 < j < m$. By @thm:fltc-line-shelling, parts 3 and 4, $U_j$ is the union of the first $r_j$ facets of a line shelling of $F_j$, with $1 \le r_j$ and with $r_j$ less than the number of facets of $F_j$. So $\chi(U_j) = 1$ by (b) for $F_j$. By @lem:fltc-chi-additive and (a) for $F_j$,
$$ \chi(V_j) = \chi(V_{j-1}) + \chi(F_j) - \chi(U_j) = 1 + 1 - 1 = 1. $$
This proves (b). For $j = m$, the set $U_m$ is $\partial F_m$, so $\chi(U_m) = 1 - (-1)^{d-1}$ by (c) for $F_m$, and
$$ \chi(\partial P) = \chi(V_m) = 1 + 1 - (1 - (-1)^{d-1}) = 1 - (-1)^d. $$
This proves (c). The nonempty faces of $P$ are the faces in $\partial P$ and $P$ itself, so $\chi(P) = \chi(\partial P) + (-1)^d = 1$. This proves (a). Euler's relation is (c), written with the face numbers.
:::

## The graph of facets

A *graph* is a finite set of nodes together with a set of pairs of nodes, the *links*. It is *connected* if any two nodes are joined by a chain of links. The *facet graph* of a polytope $P$ of dimension $d \ge 2$ has the facets of $P$ as nodes, and it links two facets if their intersection is a ridge, a face of dimension $d - 2$.

::: corollary cor:fltc-facet-graph (The facet graph is connected) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope of dimension $d \ge 2$. Then the facet graph of $P$ is connected. More precisely, in each line shelling $F_1, \dots, F_m$, each facet $F_j$ with $j \ge 2$ meets some earlier facet in a ridge.
:::

::: proof
Translate $P$ so that $0 \in \operatorname{int} P$. By @lem:fltc-general-point and @thm:fltc-line-shelling, $P$ has a line shelling $F_1, \dots, F_m$. Let $j \ge 2$. By @thm:fltc-line-shelling, part 4, the set $U_j = F_j \cap (F_1 \cup \dots \cup F_{j-1})$ contains a facet $G$ of $F_j$. A point $y \in \operatorname{relint} G$ lies in some $F_i$ with $i < j$. Then $G \cap F_i$ is a face of $G$ that meets $\operatorname{relint} G$, so $G \subseteq F_i$ by @prop:pltp-faces, part 3. The face $F_j \cap F_i$ contains the ridge $G$ and is not $F_j$, so it is $G$ by @thm:fltc-lattice, part 2. So $F_j$ is linked to $F_i$. By induction on $j$, each $F_j$ is joined to $F_1$ by a chain of links.
:::

For a polygon the facet graph is the cycle of its edges, and two edges are linked if they share a vertex. For the cube it is the graph of the octahedron.

## No other linear relation

Euler's relation is one linear equation for the f-vector. We now show that the f-vectors of $d$-polytopes satisfy no other affine equation. For $d = 3$ the tetrahedron, the square pyramid and the prism over a triangle have the f-vectors $(4, 6, 4)$, $(5, 8, 5)$ and $(6, 9, 5)$. The differences $(1, 2, 1)$ and $(2, 3, 1)$ are independent, so the three points span a plane in $\mathbb{R}^3$, and this plane is $V - E + F = 2$. In general we compare a pyramid and a prism over the same base.

For a polytope $Q \subseteq \mathbb{R}^{e}$ of dimension $e \ge 0$, the *pyramid* over $Q$ is $\operatorname{pyr} Q = \operatorname{conv}(Q \times \{0\} \cup \{(0, 1)\}) \subseteq \mathbb{R}^{e+1}$, and the *prism* over $Q$ is $Q \times [0, 1]$. Both have dimension $e + 1$.

::: lemma lem:fltc-pyramid-prism (Faces of pyramids and prisms) {lean="none: Mathlib has no faces of polytopes"}
Let $Q \subseteq \mathbb{R}^e$ be a polytope of dimension $e \ge 0$, and put $f_{-1}(Q) = f_e(Q) = 1$.

1. The nonempty faces of $\operatorname{pyr} Q$ are the sets $F \times \{0\}$ for nonempty faces $F$ of $Q$, the apex $\{(0, 1)\}$, and $\operatorname{conv}(F \times \{0\} \cup \{(0, 1)\})$ for nonempty faces $F$, of dimension $\dim F + 1$. So $f_k(\operatorname{pyr} Q) = f_k(Q) + f_{k-1}(Q)$ for $0 \le k \le e$.
2. The nonempty faces of $Q \times [0, 1]$ are the sets $F \times \{0\}$, $F \times \{1\}$ and $F \times [0, 1]$ for nonempty faces $F$ of $Q$. So $f_0(Q \times [0, 1]) = 2 f_0(Q)$ and $f_k(Q \times [0, 1]) = 2 f_k(Q) + f_{k-1}(Q)$ for $1 \le k \le e$.
:::

::: proof
Let $w = (u, \lambda)$ with $u \in \mathbb{R}^e$ and $\lambda \in \mathbb{R}$. The points of $\operatorname{pyr} Q$ are $(1 - \theta)(q, 0) + \theta (0, 1)$ with $q \in Q$ and $0 \le \theta \le 1$ (@prop:cvxh-combinations), and $w$ takes the value $(1 - \theta) \langle u, q \rangle + \theta \lambda$ there. So $h(w) = \max(h_Q(u), \lambda)$. If $h_Q(u) > \lambda$, then $F(\operatorname{pyr} Q, w) = F(Q, u) \times \{0\}$. If $h_Q(u) < \lambda$, it is the apex. If they are equal, it is the hull of $F(Q, u) \times \{0\}$ and the apex. Each nonempty face $F$ of $Q$ is some $F(Q, u)$, and $\lambda$ can be chosen in each of the three cases, so all these sets occur. They are different, and the hull of $F \times \{0\}$ and the apex has dimension $\dim F + 1$, since the apex is not in $\operatorname{aff}(F \times \{0\})$. Count by dimension.

For the prism, $\langle w, (q, s) \rangle = \langle u, q \rangle + \lambda s$, and the two terms are free of each other. So $F(Q \times [0, 1], w) = F(Q, u) \times F([0, 1], \lambda)$, and the faces of $[0, 1]$ are $\{0\}$, $\{1\}$ and $[0, 1]$. Count by dimension.
:::

::: proposition prop:fltc-only-relation (Euler's relation is the only one) {lean="none: Mathlib has no faces of polytopes"}
Let $d \ge 1$. The affine hull of the f-vectors of all polytopes of dimension $d$ is the hyperplane of $\mathbb{R}^d$ given by Euler's relation. So it has dimension $d - 1$, and each affine equation that holds for all these f-vectors is a multiple of Euler's relation.
:::

::: proof
Let $W_d$ be this affine hull and $L_d$ the linear space of the differences of its points. By @thm:fltc-euler, $W_d$ lies in the hyperplane, so $\dim W_d \le d - 1$. We show $\dim L_d \ge d - 1$ by induction on $d$. For $d = 1$ there is nothing to show. Let $d \ge 2$ and let $Q \subseteq \mathbb{R}^{d-1}$ be a polytope of dimension $d - 1$. By @lem:fltc-pyramid-prism,
$$ D(Q) = f(Q \times [0, 1]) - f(\operatorname{pyr} Q) = (f_0(Q) - 1, f_1(Q), \dots, f_{d-2}(Q), 1). $$
Each $D(Q)$ lies in $L_d$. For two such polytopes, $D(Q) - D(Q') = (f(Q) - f(Q'), 0)$, and by induction these vectors span a space of dimension at least $d - 2$, with last entry $0$. The vector $D(Q)$ has the last entry $1$, so it is not in this space. So $\dim L_d \ge d - 1$. An affine equation that holds on $W_d$ holds on the hyperplane, so it is a multiple of Euler's relation.
:::

For the square $Q = [0, 1]^2$ we get the cube and the square pyramid, and $D(Q) = (8, 12, 6) - (5, 8, 5) = (3, 4, 1)$, as the formula says.

::: check chk:fltc-euler

1. A polytope of dimension $3$ has $10$ vertices and $15$ edges. How many facets has it?
2. Find $f(\operatorname{pyr} Q)$ and $f(Q \times [0, 1])$ for the cube $Q = [0, 1]^3$, and check Euler's relation for both.
3. Draw the facet graph of the square pyramid. Is it connected?
:::
