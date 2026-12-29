---
title: Polarity
---

## The polar of a polytope

The square $[-1, 1]^2$ has the rows $\pm x_1 \le 1$ and $\pm x_2 \le 1$. A vector $y$ is in its polar if and only if $\langle v, y \rangle \le 1$ for the four corners $v = (\pm 1, \pm 1)$, that is, $|y_1| + |y_2| \le 1$. So the polar of the square is $\operatorname{conv}\{\pm e_1, \pm e_2\}$, the hull of the normals of its rows. The four edges of the square match the four corners of the polar, and the four corners match the four edges.

If $P$ is a polytope with $0 \in \operatorname{int} P$, we call $P^\circ$ the **polar polytope** of $P$. The name is justified by part 1 of the next theorem.

::: theorem thm:pltp-polar (Polar of a polytope) {lean="none: Mathlib has LinearMap.polar with the absolute value of the pairing, and not this one-sided polar"}
Let $P \subseteq \mathbb{R}^n$ be a polytope with $0 \in \operatorname{int} P$.

1. If $P = \operatorname{conv}\{v_1, \dots, v_k\}$, then $P^\circ = \{ y : \langle v_j, y \rangle \le 1, \ j = 1, \dots, k \}$. This is a polytope with $0 \in \operatorname{int} P^\circ$.
2. $P^{\circ\circ} = P$. More generally, $K^{\circ\circ} = K$ for each convex body $K$ with $0 \in K$.
3. $P$ has the form $\{ x : \langle a_i, x \rangle \le 1, \ i = 1, \dots, m \}$, and then $P^\circ = \operatorname{conv}\{a_1, \dots, a_m\}$.
:::

::: proof

1. If $\langle v_j, y \rangle \le 1$ for all $j$, then $\langle \sum_j \lambda_j v_j, y \rangle \le 1$ for each convex combination, so $y \in P^\circ$. The converse holds since $v_j \in P$. Choose $r, R > 0$ with $B(0, r) \subseteq P \subseteq B(0, R)$. If $y \in P^\circ$ and $y \ne 0$, then $x = r y / |y| \in P$ gives $r |y| = \langle x, y \rangle \le 1$, so $P^\circ \subseteq B(0, 1/r)$. If $|y| < 1/R$, then $\langle x, y \rangle < 1$ for all $x \in P$, so $B(0, 1/R) \subseteq P^\circ$. So $P^\circ$ is a bounded H-polyhedron with $0$ in its interior, and it is a polytope by @thm:pltp-main.
2. Let $K$ be a convex body with $0 \in K$. If $x \in K$ and $y \in K^\circ$, then $\langle x, y \rangle \le 1$, so $K \subseteq K^{\circ\circ}$. Let $z \notin K$. By @thm:cvxh-separation, applied to $\{z\}$ and $K$, there is a $u$ with $h_K(u) < \langle z, u \rangle$, and $h_K(u) \ge 0$ since $0 \in K$. If $h_K(u) > 0$, then $y = u / h_K(u) \in K^\circ$ and $\langle z, y \rangle > 1$. If $h_K(u) = 0$, then $t u \in K^\circ$ for all $t > 0$, and $\langle z, t u \rangle > 1$ for a large $t$. In both cases $z \notin K^{\circ\circ}$.
3. Write $P = \{ x : \langle a_i, x \rangle \le b_i \}$ by @thm:pltp-main. First drop the rows with $a_i = 0$, which hold everywhere since $P \ne \varnothing$. A row stays, since $P$ is bounded. Choose $\varepsilon > 0$ with $B(0, \varepsilon) \subseteq P$. The point $\varepsilon a_i / |a_i|$ is in $P$, so $b_i \ge \varepsilon |a_i| > 0$, and we divide row $i$ by $b_i$. Let $Q = \operatorname{conv}\{a_1, \dots, a_m\}$. By the argument of part 1, $Q^\circ = P$. If $0 \notin Q$, then @thm:cvxh-separation gives $u$ with $\langle a_i, u \rangle < 0$ for all $i$, and $t u \in P$ for all $t \ge 0$, which is false. So $0 \in Q$, and part 2 gives $P^\circ = Q^{\circ\circ} = Q$.
:::

By part 3 the cube $[-1, 1]^n$, with the $2n$ rows $\pm x_i \le 1$, has the polar $\operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$. This is the cross-polytope of @sec:pltp-opening. Our program finds the f-vectors $(8, 12, 6)$ and $(6, 12, 8)$ for $n = 3$, and $(16, 32, 24, 8)$ and $(8, 24, 32, 16)$ for $n = 4$. Each list is the other one in the reverse order, as the next result predicts.

## Faces of the polar

For a face $F$ of $P$ let
$$ \widehat{F} = \{ y \in P^\circ : \langle x, y \rangle = 1 \text{ for all } x \in F \} . $$ {#eq:pltp-dual-face}
For a face $G$ of $P^\circ$ we define $\widehat{G} \subseteq P^{\circ\circ} = P$ in the same way. In @fig:pltp-polar the octagon $P = [-1, 1]^2 \cap \{ |x_1| + |x_2| \le 3/2 \}$ has the vertex $v = (1, 1/2)$. Only the vertices $(1, 0)$ and $(2/3, 2/3)$ of $P^\circ$ give the value $1$ at $v$, so $\widehat{\{v\}}$ is the edge between them.

::: figure fig:pltp-polar {fig=g26-pltp-polar}
(a) The octagon $P$ with the vertex $v = (1, 1/2)$ and the edge $F$ on the line $x_1 = 1$. (b) The polar $P^\circ = \operatorname{conv}\{(\pm 1, 0), (0, \pm 1), (\pm 2/3, \pm 2/3)\}$. The edge $\widehat{\{v\}}$, marked $\widehat{v}$, from $(1, 0)$ to $(2/3, 2/3)$ belongs to $v$, and the vertex $\widehat{F} = (1, 0)$ belongs to $F$.
:::

::: proposition prop:pltp-polar-faces (Faces of the polar) {lean="none: Mathlib has LinearMap.polar with the absolute value of the pairing, and not this one-sided polar"}
Let $P \subseteq \mathbb{R}^n$ be a polytope with $0 \in \operatorname{int} P$. The map $F \mapsto \widehat{F}$ is a bijection from the faces of $P$ onto the faces of $P^\circ$, with the inverse $G \mapsto \widehat{G}$. It reverses inclusion, and $\dim \widehat{F} = n - 1 - \dim F$. In particular $\widehat{\varnothing} = P^\circ$ and $\widehat{P} = \varnothing$.
:::

::: proof
We show that $\widehat{F}$ is a face, that $\widehat{\widehat{F}} = F$, and then we count dimensions along a chain of faces.

Let $V = \operatorname{vert} P$. By @prop:pltp-faces, part 4, $P = \operatorname{conv} V$, so $P^\circ$ has one row $\langle v, y \rangle \le 1$ for each $v \in V$. For a nonempty face $F$ we have $F = \operatorname{conv}(V \cap F)$, so $\widehat{F}$ is the set of points of $P^\circ$ where the rows with $v \in V \cap F$ hold with equality. By @prop:pltp-faces, part 1, this is a face of $P^\circ$. Also $\widehat{\varnothing} = P^\circ$, and $\widehat{P} = \varnothing$ since $\langle 0, y \rangle = 0$. If $F \subseteq F'$, then $\widehat{F'} \subseteq \widehat{F}$.

Next, $F \subseteq \widehat{\widehat{F}}$ is clear for each $F$. Let $F$ be a nonempty proper face, $F = F(P, u)$ with $u \ne 0$. Then $h_P(u) > 0$, since $0 \in \operatorname{int} P$. The point $y_0 = u / h_P(u)$ lies in $P^\circ$, and $\langle x, y_0 \rangle = 1$ exactly for $x \in F$. So $y_0 \in \widehat{F}$, and $\widehat{\widehat{F}} \subseteq \{ x \in P : \langle x, y_0 \rangle = 1 \} = F$. For $F = P$ and $F = \varnothing$ the equality follows from the last paragraph, applied to $P$ and to $P^\circ$. By @thm:pltp-polar, part 2, the same holds with $P$ and $P^\circ$ exchanged. So the map is a bijection that reverses inclusion.

For the dimensions we first build a chain. Let $F$ be a nonempty face of dimension $j$. A face $G$ of $P$ with $G \subseteq H$ for a face $H$ is also a face of $H$, since $G = F(P, u)$ gives $G = F(H, u)$. By @thm:pltp-facets, part 3, a nonempty proper face $G$ of $H$ lies in a facet of $H$, which is a face of $P$ by @prop:pltp-faces, part 5. Start with $H = P$, and replace $H$ by a facet of $H$ that contains $F$ until $H = F$. Then do the same inside $F$, with a vertex of $F$ in place of $F$. This gives faces $\varnothing = G_{-1} \subset G_0 \subset \dots \subset G_n = P$ with $\dim G_i = i$ and $G_j = F$.

If $G \subset G'$ are faces and $G \ne G'$, then $\dim G < \dim G'$ by @prop:pltp-faces, part 3. The faces $\widehat{G_{-1}} \supset \widehat{G_0} \supset \dots \supset \widehat{G_n}$ are $n + 2$ distinct faces of $P^\circ$, so their dimensions fall strictly from at most $n$ to at least $-1$. So $\dim \widehat{G_i} = n - 1 - i$.
:::

## Simple and simplicial polytopes

::: definition def:pltp-simple (Simple and simplicial polytopes) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope of dimension $d \ge 1$. It is a **simple polytope** if each vertex lies in exactly $d$ facets. It is a **simplicial polytope** if each facet is a simplex, that is, the hull of $d$ affinely independent points.
:::

By the rank test of @prop:pltp-faces, part 4, and @thm:pltp-facets, a vertex of a polytope of dimension $d$ lies in at least $d$ facets. The cube is simple and the cross-polytope is simplicial. The square pyramid is neither: its apex lies in four facets, and its base is a square.

::: proposition prop:pltp-simple-simplicial (Simple and simplicial polytopes are polar) {lean="none: Mathlib has no faces of polytopes"}
Let $P \subseteq \mathbb{R}^n$ be a polytope with $0 \in \operatorname{int} P$. Then $P$ is simple if and only if $P^\circ$ is simplicial, and $P$ is simplicial if and only if $P^\circ$ is simple.
:::

::: proof
By @prop:pltp-polar-faces a vertex $v$ of $P$ goes to the facet $\widehat{\{v\}}$ of $P^\circ$, and the facets of $P$ through $v$ go to the vertices of $P^\circ$ in $\widehat{\{v\}}$. These are the vertices of the face $\widehat{\{v\}}$ by @prop:pltp-faces, part 5. So $v$ lies in exactly $n$ facets if and only if the facet $\widehat{\{v\}}$ has exactly $n$ vertices. A polytope of dimension $n - 1$ is the hull of its vertices, so it has at least $n$ of them, and it is a simplex if and only if it has exactly $n$. The second claim follows from the first one, applied to $P^\circ$, since $P^{\circ\circ} = P$.
:::

Polarity also gives a fact about ridges that the rest of the volume uses.

::: proposition prop:pltp-ridge (Ridges lie in two facets) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a polytope of dimension $d \ge 1$. Each ridge of $P$ lies in exactly two facets of $P$.
:::

::: proof
As in @sec:pltp-faces, an affine bijection of $\operatorname{aff} P$ onto $\mathbb{R}^d$ preserves faces and dimensions, and we may move a point of $\operatorname{int} P$ to $0$. So we may assume $d = n$ and $0 \in \operatorname{int} P$. By @prop:pltp-polar-faces a ridge $R$ goes to a face $\widehat{R}$ of dimension $1$, and the facets through $R$ go to the vertices of $\widehat{R}$, as in the last proof. A polytope of dimension $1$ is a segment $[a, b]$ with $a \ne b$, and its only extreme points are $a$ and $b$. By @prop:pltp-faces, part 4, these are its vertices.
:::

::: check chk:pltp-polar

1. Find the polar of the triangle $\operatorname{conv}\{(-1, -1), (2, -1), (-1, 2)\}$.
2. A polytope $P$ of dimension $4$ with $0 \in \operatorname{int} P$ has the f-vector $(5, 10, 10, 5)$. What is the f-vector of $P^\circ$?
3. Is the octagon of @fig:pltp-polar simple? Is it simplicial?
:::
