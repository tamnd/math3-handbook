---
title: The Dehn invariant
---

In space, volume does not decide scissors congruence. Dehn found a second quantity that adds up over the pieces of a cut. It combines the lengths of the edges with the angles between the faces, read modulo rational multiples of $\pi$.

## Angles at edges

In this section a polyhedron is a polytope in $\mathbb{R}^3$ with interior points. Each edge $e$ of a polyhedron $P$ has a length $\ell(e)$ and an angle $\theta(e) \in (0, \pi)$, the angle inside $P$ between the two facets at $e$. We view $\mathbb{R}$ as a vector space over the field $\mathbb{Q}$, as in @sec:other-fields.

Let $V \subseteq \mathbb{R}$ be a $\mathbb{Q}$-subspace of finite dimension with $\pi \in V$, and let $f: V \to \mathbb{Q}$ be $\mathbb{Q}$-linear with $f(\pi) = 0$. For a polyhedron $P$ with all angles in $V$, the **Dehn invariant** is
$$ D_f(P) = \sum_{e} \ell(e) \, f(\theta(e)) , $$ {#eq:vltn-dehn}
the sum over the edges of $P$. Rigid motions, also those that reverse the orientation, keep lengths and angles, so $D_f(gP) = D_f(P)$.

To compare $P$ with the pieces of a cut, we measure the angle of $P$ around a line at each point. Let $d$ be a unit vector, $D$ the unit disc in $d^\perp$, and $Z = D + [-1, 1] d$, a cylinder of volume $2\pi$. For a point $x$ put
$$ \alpha_P(x) = r^{-3} \operatorname{vol}\big( P \cap (x + rZ) \big) \quad \text{for small } r > 0 . $$
If $x \notin P$, then $P$ misses a ball around $x$, and $\alpha_P(x) = 0$. Let $x \in P$. By @thm:pltp-facets, the inequalities of the facets that miss $x$ are strict at $x$. So near $x$ the set $P$ agrees with $x + T$, where $T$ is the cone of the inequalities of the facets through $x$. Since $T$ is a cone, the right side does not depend on $r$ once $r$ is small.

::: proposition prop:vltn-dehn-invariant (The Dehn invariant adds up) {lean="none: Mathlib has no Dehn invariant"}
Let $P_1, \dots, P_m$ be a cut of a polyhedron $P$, and let $V$ contain the angles of $P$ and of all $P_i$. Then $D_f(P) = D_f(P_1) + \dots + D_f(P_m)$.
:::

::: proof
The boundaries of the pieces have volume $0$, so $\alpha_P(x) = \sum_i \alpha_{P_i}(x)$ for each $x$ and each direction $d$.

Fix a line $L$ with direction $d$, and a polyhedron $Q$. Mark on $L$ the endpoints of the sets $L \cap F$ for all faces $F$ of $Q$; there are finitely many. Let $s$ be an open segment of $L$ between two neighbouring marked points. If $s$ lies in $Q$, then $s$ lies in a face $F$ or misses it, for each $F$, so the facets through $x$ and the cone $T$ are the same for all $x \in s$. Thus $\alpha_Q$ is constant on $s$, with a value $\alpha_Q(s)$. Let $F$ be the least face that contains $s$. If $F$ is $Q$, then $\alpha_Q(s) = 2\pi$. If $F$ is a facet, then $T$ is a half-space, and $\alpha_Q(s) = \pi$. If $F$ is an edge, then $F \subseteq L$, $T$ is a wedge of angle $\theta(F)$ around $L$, and $\alpha_Q(s) = \theta(F)$, since the wedge meets $Z$ in a sector of the disc times $[-1, 1]$. If $s$ misses $Q$, then $\alpha_Q(s) = 0$.

Now $f(0) = f(\pi) = f(2\pi) = 0$. So the sum of $\ell(e) f(\theta(e))$ over the edges of $Q$ on $L$ equals $\sum_s |s| \, f(\alpha_Q(s))$, and this stays true when we mark more points. Mark on $L$ these endpoints for $P$ and for all $P_i$. Since $f$ is $\mathbb{Q}$-linear,
$$ \sum_s |s| \, f(\alpha_P(s)) = \sum_s |s| \, f\Big( \sum_i \alpha_{P_i}(s) \Big) = \sum_i \sum_s |s| \, f(\alpha_{P_i}(s)) . $$
Sum over the finitely many lines that carry an edge of $P$ or of some $P_i$. Each edge lies on one of these lines, and the claim follows.
:::

A polyhedral set $A$ with a cut $A_1, \dots, A_m$ gets the value $D_f(A) = \sum_i D_f(A_i)$. Two cuts of $A$ have a common refinement, as in the proof of @lem:vltn-transitive, and by @prop:vltn-dehn-invariant both sums equal the sum over the refinement. So $D_f(A)$ is well defined, and $A \sim B$ gives $D_f(A) = D_f(B)$, if $V$ contains all the angles that occur.

## The theorem of Dehn

For a right prism over a convex polygon with $k$ corners and the height $h$, the angles at the vertical edges are the angles of the polygon, with the sum $(k - 2)\pi$. The other angles are $\pi/2$. So $D_f = h \, f((k - 2)\pi) + 2p \, f(\pi/2) = 0$, where $p$ is the perimeter of the polygon, since $f(\pi/2) = f(\pi)/2 = 0$. In particular $D_f = 0$ for each box.

::: lemma lem:vltn-arccos (An irrational angle) {lean="none: the proof is a short computation with integers"}
The number $\arccos(1/3)/\pi$ is irrational.
:::

::: proof
Let $\theta = \arccos(1/3)$ and $a_k = 3^k \cos(k\theta)$. Then $a_0 = a_1 = 1$, and $\cos((k + 1)\theta) + \cos((k - 1)\theta) = 2 \cos\theta \cos(k\theta)$ gives $a_{k+1} = 2a_k - 9a_{k-1}$. So all $a_k$ are integers and $a_k \equiv 2a_{k-1} \pmod 3$ for $k \ge 2$, so $a_k \equiv 2^{k-1} \not\equiv 0 \pmod 3$ for $k \ge 1$. If $\theta = p\pi/q$ with integers $p$ and $q \ge 1$, then $\cos(q\theta) = \pm 1$ and $a_q = \pm 3^q \equiv 0 \pmod 3$, a contradiction.
:::

Numerically $\arccos(1/3)/\pi = 0.39183 \dots$. The two faces of a regular tetrahedron at an edge have outer normals with the inner product $-1/3$, so the angle at each edge is $\arccos(1/3)$.

::: theorem thm:vltn-dehn (Dehn's theorem) {lean="none: Mathlib has no Dehn invariant"}
A regular tetrahedron and a cube of the same volume are not scissors congruent.
:::

::: proof
Suppose that they are, with given cuts. Let $\theta = \arccos(1/3)$ and let $V$ be the $\mathbb{Q}$-span of $\pi$, $\theta$ and all angles of all pieces. By @lem:vltn-arccos, $\pi$ and $\theta$ are linearly independent over $\mathbb{Q}$. By @thm:basis-exists we extend them to a basis of $V$, and we define $f$ by $f(\pi) = 0$, $f(\theta) = 1$ and $f = 0$ on the other vectors of the basis. A regular tetrahedron with edges of length $\ell$ has $D_f = 6\ell \ne 0$, and the cube has $D_f = 0$. This contradicts the remark after @prop:vltn-dehn-invariant.
:::

The octahedron has the angle $\pi - \theta$ at each of its $12$ edges, so $D_f = -12\ell f(\theta)$ for it. A regular tetrahedron and a regular octahedron with the same edge fit together: the angles at a common edge add up to $\pi$.

::: example ex:vltn-hilbert-pair (Two tetrahedra for Hilbert)
Let $T = \operatorname{conv}\{0, e_1, e_2, e_3\}$ and $O = \{x : 1 \ge x_1 \ge x_2 \ge x_3 \ge 0\} = \operatorname{conv}\{0, e_1, e_1 + e_2, e_1 + e_2 + e_3\}$, shown in @fig:vltn-tetrahedron. Both have a right isosceles triangle with legs $1$ as base and the height $1$ over it, so they have equal bases and equal heights. The three edges of $T$ at $0$ have the angle $\pi/2$. The other three have the length $\sqrt{2}$ and the angle $\varphi = \arccos(1/\sqrt{3})$. Since $\cos 2\varphi = -1/3$, we have $2\varphi = \pi - \theta$ and $f(\varphi) = -f(\theta)/2$. So $D_f(T) = -\frac{3\sqrt{2}}{2} f(\theta)$. The six angles of $O$ are $\pi/4$, $\pi/2$, $\pi/2$, $\pi/3$, $\pi/2$, $\pi/4$, rational multiples of $\pi$, so $D_f(O) = 0$. The part `dehn` of the program finds the same edges and angles.

With $f(\theta) = 1$ as in the proof of @thm:vltn-dehn, $T$ and $O$ are not scissors congruent. Hilbert asked for more. Suppose that we add to $T$ some tetrahedra $R_1, \dots, R_k$, and to $O$ congruent copies $R'_1, \dots, R'_k$, such that the two unions are polyhedral sets with cuts into these pieces and are scissors congruent. Then $D_f(T) + \sum D_f(R_i) = D_f(O) + \sum D_f(R'_i)$, and $D_f(R_i) = D_f(R'_i)$, so $D_f(T) = D_f(O)$, which is false.
:::

::: figure fig:vltn-tetrahedron {fig=g26-vltn-tetrahedron width=0.9}
(a) The tetrahedron $T$, with the angle $\pi/2$ at the edges through $0$ and $\arccos(1/\sqrt{3})$ at the other edges. (b) The tetrahedron $O$ of the points with $1 \ge x_1 \ge x_2 \ge x_3 \ge 0$, with its angles $\pi/4$, $\pi/3$ and $\pi/2$. Both have the same base area $1/2$ and the height $1$.
:::

Sydler proved in 1965 that two polyhedra with the same volume and the same Dehn invariants, for all $f$, are scissors congruent [@sydler1965]. Jessen gave an account of this theorem through an algebra of polyhedra [@jessen1968]. We do not prove this here; @exr:vltn-sydler proves a first step.

::: check chk:vltn-dehn

1. Compute $D_f$ of the box $[0, 1] \times [0, 2] \times [0, 3]$ from @eq:vltn-dehn.
2. Why must $f(\pi) = 0$ hold for @prop:vltn-dehn-invariant? Think of a cut of a cube by a plane through two opposite edges.
3. Show that $\arccos(-1/3) = \pi - \arccos(1/3)$, and find $D_f$ of a regular octahedron with edges of length $2$.
:::
