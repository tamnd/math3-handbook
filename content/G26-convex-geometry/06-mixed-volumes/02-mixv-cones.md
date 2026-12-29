---
title: Volume from the facets
---

## Facet normals

For a set $A$ in an affine subspace $E$ of dimension $k$, $|A|_k$ is its $k$-dimensional volume: choose an affine isometry $\varphi$ of $E$ onto $\mathbb{R}^k$ and put $|A|_k = \operatorname{vol}_k(\varphi(A))$. Two such maps differ by an isometry of $\mathbb{R}^k$, which keeps volume (@thm:cvar-linear), so $|A|_k$ does not depend on $\varphi$. A point has $|A|_0 = 1$.

Let $P$ be a nonempty polytope in $\mathbb{R}^n$, $n \ge 1$, and let $S^{n-1}$ be the unit sphere. We write
$$ U(P) = \{ u \in S^{n-1} : \dim F(P, u) = n - 1 \} . $$
If $\dim P = n$, then $U(P)$ is the set of the unit outer normals of the facets. Indeed, a face $F(P, u)$ of dimension $n - 1$ is a facet, and @thm:pltp-facets (part 2, with the facet rows and the row $\langle x, u \rangle \le h_P(u)$) shows that $u$ is the unit normal $u_F$ of this facet. So $U(P)$ is finite (@prop:pltp-faces), and by @thm:pltp-facets
$$ P = \{ x : \langle x, u \rangle \le h_P(u) \text{ for all } u \in U(P) \} . $$ {#eq:mixv-facets}
If $\dim P = n - 1$, then $P$ lies in a hyperplane $\{ \langle x, v \rangle = c \}$ with $|v| = 1$, and $U(P) = \{ v, -v \}$. For $u \ne \pm v$ the function $\langle \cdot, u \rangle$ is not constant on $P$, so $F(P, u)$ is a proper face and has dimension less than $n - 1$ (@prop:pltp-faces). If $\dim P \le n - 2$, then $U(P)$ is empty.

## The cone formula

::: example ex:mixv-triangle-cones (A triangle)
Let $T = \operatorname{conv}\{ 0, (2, 0), (0, 1) \}$, of area $1$. Its edges have the unit normals $(0, -1)$, $(-1, 0)$ and $(1, 2)/\sqrt5$, the lengths $2$, $1$ and $\sqrt5$, and the values $h_T = 0$, $0$ and $2/\sqrt5$. So $\sum h_T(u) |F(T, u)|_1 = (2/\sqrt5) \sqrt5 = 2 = 2 \operatorname{vol}(T)$. The triangle is the cone from $0$ over the long edge, and the two other cones are flat. Also $2(0, -1) + 1 \cdot (-1, 0) + \sqrt5 (1, 2)/\sqrt5 = 0$.
:::

::: proposition prop:mixv-cone-formula (Volume from the facets) {lean="none: Mathlib has no faces of polytopes"}
Let $P$ be a nonempty polytope in $\mathbb{R}^n$, $n \ge 1$. Then
$$ n \operatorname{vol}(P) = \sum_{u \in U(P)} h_P(u) \, |F(P, u)|_{n-1} . $$ {#eq:mixv-cone}
:::

If $\dim P \le n - 1$, both sides are $0$: the sum is empty, or it is $h_P(v)|P|_{n-1} + h_P(-v)|P|_{n-1}$ with $h_P(-v) = -c = -h_P(v)$. So only the case $\dim P = n$ needs a proof. We prove the formula first with $0 \in \operatorname{int} P$, then the balance of the facets, and then the general case.

::: proof
*Case $0 \in \operatorname{int} P$.* Then $h_P(u) > 0$ for all $u \ne 0$. For $u \in U(P)$ let $C_u = \operatorname{conv}(\{0\} \cup F(P, u))$, a pyramid with base $F(P, u)$. Choose a rotation $R$ with $Ru = e_n$; it keeps volume (@prop:cvar-rotation). Put $h = h_P(u)$. The section of $RC_u$ at the height $s \in [0, h]$ is $(s/h) RF(P, u)$, with $(n-1)$-volume $(s/h)^{n-1} |F(P, u)|_{n-1}$ (@prop:omeas-dilation). By @thm:fub-tonelli,
$$ \operatorname{vol}(C_u) = \int_0^h \Big( \frac{s}{h} \Big)^{n-1} |F(P, u)|_{n-1} \, ds = \frac1n h_P(u) |F(P, u)|_{n-1} . $$

The pyramids cover $P$. Let $x \in P$, $x \ne 0$, and let $s \ge 1$ be the largest number with $y = sx \in P$. By @eq:mixv-facets some $u \in U(P)$ has $\langle y, u \rangle = h_P(u)$, since otherwise a small ball around $y$ lies in $P$. So $y \in F(P, u)$ and $x \in C_u$.

The pyramids overlap only in null sets. Let $x = ay = bz \ne 0$ with $y \in F(P, u)$, $z \in F(P, w)$, $u \ne w$ and $a, b \in (0, 1]$. If $a < b$, then $y = (b/a) z$ lies beyond $z$ on the ray from $0$, and $z$ lies in $\operatorname{int} P$ by @lem:cvxh-segment. This is false, since $z$ lies on a face. So $a = b$ and $y = z$, and then $\langle x, h_P(w) u - h_P(u) w \rangle = a(h_P(w) h_P(u) - h_P(u) h_P(w)) = 0$. The vector $h_P(w) u - h_P(u) w$ is not $0$, so $C_u \cap C_w$ lies in a hyperplane. Additivity of $\operatorname{vol}$ gives @eq:mixv-cone.

*General case.* For $z \in \mathbb{R}^n$ the polytope $P + z$ has the same volume and the same set $U(P)$, with $h_{P+z}(u) = h_P(u) + \langle z, u \rangle$ and faces $F(P, u) + z$. So the right side of @eq:mixv-cone changes by $\langle z, \sum_u |F(P, u)|_{n-1} u \rangle$, which is $0$ by @prop:mixv-closed below. Choose $z$ with $0 \in \operatorname{int}(P + z)$.
:::

If $0 \notin \operatorname{int} P$, some numbers $h_P(u)$ are $0$ or negative. Then the formula counts the pyramid over $F(P, u)$ with the sign of $h_P(u)$, as in @fig:mixv-cones. For the triangle $T + (1, 1)$ the values are $-1$, $-1$ and $5/\sqrt5$, and $-2 - 1 + 5 = 2$.

::: figure fig:mixv-cones {fig=g26-mixv-cones width=0.9}
(a) A pentagon with $0$ inside is the union of the five pyramids over its edges. (b) The triangle $T + (1, 1)$ with $0$ outside. The pyramid over the long edge has the area $5/2$; the pyramids over the two other edges, of areas $1$ and $1/2$, carry the sign of $h$, which is negative, and $5/2 - 1 - 1/2 = 1$.
:::

## The facets are balanced

::: proposition prop:mixv-closed (The facets are balanced) {lean="none: Mathlib has no faces of polytopes"}
For each nonempty polytope $P$ in $\mathbb{R}^n$,
$$ \sum_{u \in U(P)} |F(P, u)|_{n-1} \, u = 0 . $$ {#eq:mixv-closed}
:::

::: proof
For $\dim P \le n - 1$ this is plain, so let $\dim P = n$. Fix a unit vector $w$. We show $\sum_u \langle u, w \rangle |F(P, u)|_{n-1} = 0$. Let $\pi$ be the orthogonal projection onto $w^\perp$.

*Step 1.* For $u \in S^{n-1}$ and a set $A$ in a hyperplane orthogonal to $u$, $|\pi(A)|_{n-1} = |\langle u, w \rangle| \, |A|_{n-1}$. If $u = \pm w$, then $\pi$ moves $A$ by a translation. Otherwise let $e_1$ be a unit vector in $u^\perp \cap \operatorname{span}(u, w)$, and let $e_2, \dots, e_{n-1}$ be an orthonormal basis of $u^\perp \cap w^\perp$. The map $\pi$ fixes $e_2, \dots, e_{n-1}$, and $\pi e_1 = e_1 - \langle e_1, w \rangle w$ is orthogonal to them. In the plane $\operatorname{span}(u, w)$ we have $w = \langle w, e_1 \rangle e_1 + \langle w, u \rangle u$, so $|\pi e_1|^2 = 1 - \langle e_1, w \rangle^2 = \langle u, w \rangle^2$. In orthonormal bases the linear map $\pi : u^\perp \to w^\perp$ is $\operatorname{diag}(|\langle u, w \rangle|, 1, \dots, 1)$, and @thm:cvar-linear gives the claim.

*Step 2.* Let $D = \pi(P)$ and $U_+ = \{ u \in U(P) : \langle u, w \rangle > 0 \}$. For $y \in D$ the top point of $P$ over $y$ is $x = y + bw$ with the largest $b$. For each $\varepsilon > 0$ the point $x + \varepsilon w$ is outside $P$, so by @eq:mixv-facets it breaks one of the finitely many inequalities. One $u$ serves for a sequence $\varepsilon \to 0$, and then $\langle x, u \rangle = h_P(u)$ and $\langle w, u \rangle > 0$. So the sets $\pi(F(P, u))$, $u \in U_+$, cover $D$. Each point $x$ of such a face is the top point over $\pi(x)$, since $\langle x + \varepsilon w, u \rangle > h_P(u)$. So if $y$ lies in two of these sets, its top point lies in the meet of two facets, a face of dimension at most $n - 2$ (@prop:pltp-faces). These meets have null projections. By Step 1, $\sum_{u \in U_+} \langle u, w \rangle |F(P, u)|_{n-1} = |D|_{n-1}$.

*Step 3.* The bottom points give in the same way $\sum_{u \in U_-} |\langle u, w \rangle| |F(P, u)|_{n-1} = |D|_{n-1}$, with $U_- = \{ u : \langle u, w \rangle < 0 \}$. The difference of the two equations is the claim.
:::

In physical terms, the outer pressure on the faces of a closed box adds up to the force $0$.

::: check chk:mixv-cones

1. Check @eq:mixv-cone for the square $[0, 1]^2$ and for the square $[-1/2, 1/2]^2$.
2. Check @eq:mixv-closed for the tetrahedron $\operatorname{conv}\{ 0, e_1, e_2, e_3 \}$.
3. In Step 2 of the proof of @prop:mixv-closed, where is a facet with $\langle u, w \rangle = 0$?
:::
