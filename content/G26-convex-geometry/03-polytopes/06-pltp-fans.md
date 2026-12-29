---
title: Normal fans and sums
---

## The normal fan

Take the triangle $T = \operatorname{conv}\{(1, 0), (0, 1), (-1, -1)\}$. Its edges have the outer normals $(1, 1)$, $(-2, 1)$ and $(1, -2)$. A vector $u$ selects the vertex $(1, 0)$ when $\langle (1, 0), u \rangle$ is the largest of the three values, and this happens exactly on the cone $\operatorname{pos}\{(1, 1), (1, -2)\}$ of the normals of the two edges at $(1, 0)$. The three cones of the vertices, the three rays of the edges and $\{0\}$ cover the plane. @fig:pltp-fan shows them.

::: figure fig:pltp-fan {fig=g26-pltp-fan}
(a) The triangle $T$ with the normal cone of each vertex drawn at that vertex. (b) The same cones drawn at $0$: the three rays of $(1, 1)$, $(-2, 1)$ and $(1, -2)$ cut the plane into the three cones of the vertices.
:::

Let $P \subseteq \mathbb{R}^n$ be a nonempty polytope with a list of rows as in @sec:pltp-faces. For a nonempty face $F$ of $P$ let
$$ N(P, F) = \{ u \in \mathbb{R}^n : F \subseteq F(P, u) \} . $$ {#eq:pltp-normal-cone-face}
For $F = \{x\}$ this is the normal cone $N(P, x)$ of @def:cbod-normal-cone. If $w_1, \dots, w_k \in N(P, x)$ and $\mu_1, \dots, \mu_k > 0$, then for $y \in P$ we have $\langle y, \sum_i \mu_i w_i \rangle \le \sum_i \mu_i h_P(w_i)$, with equality at $x$. So
$$ F\Big(P, \sum_i \mu_i w_i\Big) = F(P, w_1) \cap \dots \cap F(P, w_k) . $$ {#eq:pltp-face-meet}

::: proposition prop:pltp-fan (Normal cones of faces) {lean="none: Mathlib has no normal fan"}

1. For a nonempty face $F$ and $x \in \operatorname{relint} F$, $N(P, F) = N(P, x) = \operatorname{pos}\{ a_i : i \in I(F) \}$. So $N(P, F)$ is a polyhedral cone.
2. A vector $u$ lies in $N(P, F)$ if and only if $N(P, F(P, u)) \subseteq N(P, F)$. So $N(P, F(P, u))$ is the least of the cones $N(P, F)$ that contains $u$, and these cones cover $\mathbb{R}^n$. Also $N(P, G) \subseteq N(P, F)$ if and only if $F \subseteq G$.
3. $\dim N(P, F) = n - \dim F$.
:::

::: proof

1. If $F \subseteq F(P, u)$, then $x \in F(P, u)$. Conversely, let $x \in F(P, u)$. The set $F \cap F(P, u) = F(F, u)$ is a face of $F$ that contains a point of $\operatorname{relint} F$, so it is $F$ by @prop:pltp-faces, part 3. So $N(P, F) = N(P, x)$. By @lem:pltp-normal-cone and @prop:pltp-faces, part 2, $N(P, x) = \operatorname{pos}\{ a_i : i \in I(F) \}$.
2. If $F \subseteq G$, then $N(P, G) \subseteq N(P, F)$ by the definition. If $N(P, G) \subseteq N(P, F)$, write $G = F(P, w)$. Then $w \in N(P, G)$, so $F \subseteq F(P, w) = G$. The first claim follows with $G = F(P, u)$, since $u \in N(P, F)$ means $F \subseteq F(P, u)$.
3. The span of a set $W$ is the affine hull of $\operatorname{pos} W$, since that hull contains $0$ and $W$. So by part 1 and @prop:pltp-faces, part 2, $\dim N(P, F) = \operatorname{rank}\{ a_i : i \in I(F) \} = n - \dim F$.
:::

::: definition def:pltp-normal-fan (Normal fan) {lean="none: Mathlib has no normal fan"}
The **normal fan** of a nonempty polytope $P$ is the set $\mathcal{N}(P) = \{ N(P, F) : F \text{ a nonempty face of } P \}$. If $\dim P = n$, the fan is *simplicial* when each cone $N(P, v)$, $v$ a vertex, is $\operatorname{pos}\{w_1, \dots, w_n\}$ for linearly independent $w_1, \dots, w_n$.
:::

By part 2 the fan knows the faces: $F(P, u) = F(P, w)$ if and only if $u$ and $w$ have the same least cone. For $\dim P = n$ and a facet $F$ with outer normal $u_F$, part 1 with the facet rows of @thm:pltp-facets gives the ray $N(P, F) = \operatorname{pos}\{u_F\}$.

::: lemma lem:pltp-simple-fan (Simple polytopes have simplicial fans) {lean="none: Mathlib has no normal fan"}
Let $P \subseteq \mathbb{R}^n$ be a polytope with interior points. Then $P$ is simple if and only if its normal fan is simplicial.
:::

::: proof
Use the facet rows. At a vertex $v$ let $F_1, \dots, F_k$ be the facets through $v$, with normals $u_1, \dots, u_k$. By @prop:pltp-fan, $N(P, v) = \operatorname{pos}\{u_1, \dots, u_k\}$, and it has dimension $n$. If $k = n$, the $u_j$ span $\mathbb{R}^n$, so they are independent.

Conversely, let $N(P, v) = \operatorname{pos}\{w_1, \dots, w_n\}$ with independent $w_i$. Write $u_j = \sum_i \mu_i w_i$ with $\mu_i \ge 0$. If $\mu_1, \mu_2 > 0$, then by @eq:pltp-face-meet $F_j \subseteq F(P, w_1) \cap F(P, w_2)$. Each $F(P, w_i)$ is a proper face, so it has dimension at most $n - 1$, and it contains the facet $F_j = F(P, u_j)$, so $F_j = F(F(P, w_i), u_j)$. This face of $F(P, w_i)$ has the same dimension, so the two are equal by @prop:pltp-faces, part 3. Then $w_1, w_2 \in N(P, F_j) = \operatorname{pos}\{u_j\}$, and they are not independent. So each $u_j$ is a positive multiple of one $w_i$. Two facets with parallel outer normals are equal, so $k \le n$, and $k \ge n$ by the rank test.
:::

## Sums

::: proposition prop:pltp-sum (Faces and fan of a sum) {lean="none: Mathlib has no normal fan"}
Let $P$ and $Q$ be nonempty polytopes in $\mathbb{R}^n$, and let $u, w \in \mathbb{R}^n$.

1. $F(P + Q, u) = F(P, u) + F(Q, u)$, and $P + Q$ is a polytope.
2. $F(P + Q, u) \subseteq F(P + Q, w)$ if and only if $F(P, u) \subseteq F(P, w)$ and $F(Q, u) \subseteq F(Q, w)$.
3. $N(P + Q, F(P + Q, u)) = N(P, F(P, u)) \cap N(Q, F(Q, u))$. So the least cone of $\mathcal{N}(P + Q)$ that contains $u$ is the meet of the least cones of $\mathcal{N}(P)$ and $\mathcal{N}(Q)$ that contain $u$.
4. For nonempty faces $F$ of $P$ and $G$ of $Q$, the meet $N(P, F) \cap N(Q, G)$ is a cone of $\mathcal{N}(P + Q)$.
:::

::: proof

1. For $u \ne 0$ this is @cor:cbod-face-sum, and for $u = 0$ both sides are $P + Q$. The sum is a polytope by @cor:pltp-operations.
2. One direction follows from part 1. For the other, let $x \in F(P, u)$ and $y \in F(Q, u)$. Then $x + y \in F(P + Q, w)$, so $\langle x, w \rangle + \langle y, w \rangle = h_P(w) + h_Q(w)$ by @prop:cbod-support-rules. Since $\langle x, w \rangle \le h_P(w)$ and $\langle y, w \rangle \le h_Q(w)$, both are equalities, and $x \in F(P, w)$, $y \in F(Q, w)$.
3. By part 2 and @eq:pltp-normal-cone-face, $w$ lies on the left if and only if it lies in both cones on the right. The last claim follows by @prop:pltp-fan, part 2.
4. Let $C = N(P, F)$ and $D = N(Q, G)$. Choose $u$ in the relative interior of the cone $C \cap D$, which contains $0$ (@prop:cvxh-relative-interior). Then $N(P, F(P, u)) \subseteq C$ and $N(Q, F(Q, u)) \subseteq D$ by @prop:pltp-fan, part 2. Let $w \in C \cap D$. For a small $\varepsilon > 0$ the point $u' = u - \varepsilon (w - u)$ lies in $C \cap D$, and $(1 + \varepsilon) u = u' + \varepsilon w$. For $x \in F$ we have $u', w \in N(P, x)$, so $F(P, u) = F(P, u') \cap F(P, w)$ by @eq:pltp-face-meet, and $w \in N(P, F(P, u))$. In the same way $w \in N(Q, F(Q, u))$. So $C \cap D = N(P, F(P, u)) \cap N(Q, F(Q, u))$, which is a cone of $\mathcal{N}(P + Q)$ by part 3.
:::

By parts 3 and 4 the cones of $\mathcal{N}(P + Q)$ are the meets of a cone of each fan. So this fan depends only on the two fans, and we call it their *common refinement*. For $\lambda > 0$ the polytope $\lambda P$ has the same fan as $P$, since $F(\lambda P, u) = \lambda F(P, u)$.

In @fig:pltp-sum the square $C = [-1, 1]^2$ has the rays of $\pm e_1$ and $\pm e_2$, and the triangle $T$ has the rays of $(1, 1)$, $(-2, 1)$ and $(1, -2)$. No two of these seven rays agree. So $\mathcal{N}(T + C)$ has seven rays and $T + C$ has seven edges. Its vertices are $(2, 1)$, $(1, 2)$, $(-1, 2)$, $(-2, 0)$, $(-2, -2)$, $(0, -2)$ and $(2, -1)$, and our program finds the same seven.

::: figure fig:pltp-sum {fig=g26-pltp-sum}
(a) The heptagon $T + C$ for the triangle $T$ and the square $C = [-1, 1]^2$. Each edge is a translate of an edge of $T$ or of $C$. (b) The common refinement of the two fans: the four solid rays of $C$ and the three dashed rays of $T$.
:::

## Strong isomorphism

::: definition def:pltp-strongly-isomorphic (Strongly isomorphic polytopes) {lean="none: Mathlib has no faces of polytopes"}
Nonempty polytopes $P$ and $Q$ in $\mathbb{R}^n$ are **strongly isomorphic polytopes** if $\dim F(P, u) = \dim F(Q, u)$ for all $u \in \mathbb{R}^n$.
:::

The case $u = 0$ gives $\dim P = \dim Q$. A square and a rectangle with parallel sides, such as $[0, 1]^2$ and $[0, 2] \times [0, 1]$, are strongly isomorphic, and a square and a triangle are not.

::: proposition prop:pltp-strong-fan (Strong isomorphism and fans) {lean="none: Mathlib has no normal fan"}
Nonempty polytopes $P$ and $Q$ are strongly isomorphic if and only if $\mathcal{N}(P) = \mathcal{N}(Q)$.
:::

::: proof
Let $\mathcal{N}(P) = \mathcal{N}(Q)$. By @prop:pltp-fan, part 2, the least cones that contain $u$ agree, so $N(P, F(P, u)) = N(Q, F(Q, u))$, and part 3 gives $\dim F(P, u) = \dim F(Q, u)$.

For the converse we first show this. For each $z_0$ there is a neighbourhood $U$ of $z_0$ with $F(Q, z) \subseteq F(Q, z_0)$ for $z \in U$. Indeed, take a vertex $v_0 \in F(Q, z_0)$. Each vertex $v$ outside $F(Q, z_0)$ has $\langle v_0 - v, z_0 \rangle > 0$, so $\langle v_0 - v, z \rangle > 0$ for $z$ near $z_0$, and then $v \notin F(Q, z)$. Since $F(Q, z)$ is the hull of its vertices, $F(Q, z) \subseteq F(Q, z_0)$.

Now let $P$ and $Q$ be strongly isomorphic, and let $F(P, u) \subseteq F(P, w)$. Put $z_\lambda = (1 - \lambda) u + \lambda w$. By @eq:pltp-face-meet, $F(P, z_\lambda) = F(P, u)$ for $0 \le \lambda < 1$, so $\dim F(Q, z_\lambda) = \dim F(P, u)$ on $[0, 1)$. Let $S$ be the set of $\lambda \in [0, 1)$ with $F(Q, z_\lambda) = F(Q, u)$. For $\lambda$ near $\lambda_0$ the face $F(Q, z_\lambda)$ lies in $F(Q, z_{\lambda_0})$ and has the same dimension, so the two are equal by @prop:pltp-faces, part 3. So $S$ and its complement in $[0, 1)$ are open. Since $0 \in S$ and $[0, 1)$ is connected, $S = [0, 1)$. For $\lambda$ near $1$ we also get $F(Q, u) = F(Q, z_\lambda) \subseteq F(Q, w)$.

So $F(P, u) \subseteq F(P, w)$ implies $F(Q, u) \subseteq F(Q, w)$, and the converse holds in the same way. By @eq:pltp-normal-cone-face this gives $N(P, F(P, u)) = N(Q, F(Q, u))$ for each $u$. Each nonempty face has the form $F(P, u)$, so the fans are equal.
:::

::: check chk:pltp-fans

1. Describe the normal fan of the square $[-1, 1]^2$ and of the segment $[0, e_1]$ in $\mathbb{R}^2$.
2. How many edges has $C + [0, e_1 + e_2]$ for the square $C = [-1, 1]^2$?
3. Are $[0, 1]^2$ and $[0, 2] \times [0, 1]$ strongly isomorphic? Are $[0, 1]^2$ and $[0, 1] \times \{0\}$?
:::
