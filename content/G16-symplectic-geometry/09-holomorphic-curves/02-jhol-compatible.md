---
title: Compatible structures exist
---

@sec:slin-compatible studied complex structures on one symplectic vector space. The formulas there are smooth, and we now apply them in all tangent spaces of a manifold at the same time. The result is that each symplectic manifold has a compatible structure, and that any two can be joined by a path. So a number that is computed from $J$, and does not change along paths, belongs to the symplectic manifold itself. The first Chern number of a sphere is such a number.

## The definition

::: definition def:jhol-almost-complex (Almost complex structure) {lean="none: Mathlib has no almost complex structures on manifolds"}
An **almost complex structure** on a manifold $M$ is a smooth field $J$ of linear maps $J_x \colon T_xM \to T_xM$ with $J_x^2 = -1$ for each $x \in M$. The pair $(M, J)$ is an *almost complex manifold*.

Let $\omega$ be a symplectic form on $M$. The structure $J$ is *tamed by* $\omega$ if each $J_x$ is tamed by $\omega_x$, and it is *compatible with* $\omega$ if each $J_x$ is compatible with $\omega_x$ (@def:slin-compatible).
:::

If $J$ is tamed, then $\omega(v, Jv)$ is positive for each tangent vector $v \ne 0$. If $J$ is compatible, then $g_J(v, w) = \omega(v, Jw)$ is a [[riemannian-metric|Riemannian metric]] on $M$. For this metric $J$ is a rotation by a right angle: $g_J(Jv, Jw) = \omega(Jv, -w) = \omega(w, Jv) = g_J(v, w)$, and $g_J(v, Jv) = -\omega(v, v) = 0$.

The standard example is $J_0$ on $\mathbb{R}^{2n}$, compatible with $\omega_0$. On an oriented surface with a Riemannian metric, the rotation by a right angle in the positive direction is an almost complex structure, and it is compatible with the area form (@exr:jhol-surface).

A map $J_x$ makes $T_xM$ a complex vector space: $i$ acts as $J_x$. So the dimension of $M$ is even. A complex basis $v_1, \dots, v_n$ gives the real basis $v_1, Jv_1, \dots, v_n, Jv_n$. Any two such bases differ by a real matrix with a positive determinant, since the group of invertible complex matrices is connected. So $J$ orients $M$.

## Existence

Let $\mathcal{J}(M, \omega)$ be the set of all structures $J$ on $M$ that are compatible with $\omega$, and $\mathcal{J}_\tau(M, \omega)$ the set of the tamed ones. We use the $C^\infty$ topology: $J_k \to J$ if in each chart all partial derivatives of the matrix of $J_k$ converge to those of $J$, uniformly on compact sets.

::: theorem thm:jhol-compatible (Compatible structures exist and form a contractible set) {lean="none: Mathlib has no symplectic manifolds and no almost complex structures"}
Let $(M, \omega)$ be a symplectic manifold.

1. The set $\mathcal{J}(M, \omega)$ is not empty, and it is contractible.
2. The set $\mathcal{J}_\tau(M, \omega)$ is not empty, and it is contractible.
3. Let $K \subseteq M$ be closed, and let $J'$ be a compatible structure on an open neighborhood of $K$. Then there is a $J \in \mathcal{J}(M, \omega)$ with $J = J'$ on a smaller neighborhood of $K$. The set of all $J \in \mathcal{J}(M, \omega)$ with $J = J'$ on $K$ is contractible. The same holds with *tamed* in place of *compatible*.
:::

::: proof
*Part 1.* Let $g$ be a Riemannian metric on $M$. At each point $x$, @prop:slin-polar-structure gives a compatible structure $J_x = \Phi(g)_x$ on $(T_xM, \omega_x)$. We claim that $\Phi(g)$ is smooth. Near each point $x_0$ there are smooth vector fields that are a symplectic basis at each point. To see this, take fields $X_1, \dots, X_{2n}$ with constant coefficients in a chart that are a symplectic basis at $x_0$, in the order $e_1, f_1, e_2, \dots$. Put $e_1 = X_1$ and $f_1 = X_2/\omega(X_1, X_2)$ near $x_0$. Replace each other $X$ by $X - \omega(X, f_1)e_1 + \omega(X, e_1)f_1$, which does not change it at $x_0$. Then go on in the same way with the other fields. In this basis $\omega$ is $\omega_0$ at each point, and $g$ is a smooth function of the point with values in the inner products on $\mathbb{R}^{2n}$. The matrix of $J_x$ is the value of a fixed smooth function on $g_x$, by the same proposition. So it is smooth in $x$. Since $M$ has a Riemannian metric (@thm:tlie-metric-exists), $\mathcal{J}(M, \omega)$ is not empty.

By the chain rule $\Phi$ is continuous in the $C^\infty$ topology, and so is $J \mapsto g_J$. The proposition also says that $\Phi(g_J) = J$. Fix a metric $g_1$. For metrics $g$ and $g_1$ and $0 \le t \le 1$, $(1 - t)g + tg_1$ is a metric. So
$$ H(t, J) = \Phi\big( (1 - t)\,g_J + t\,g_1 \big) $$ {#eq:jhol-retraction}
is a continuous map $[0, 1] \times \mathcal{J}(M, \omega) \to \mathcal{J}(M, \omega)$ with $H(0, J) = J$ and $H(1, J) = \Phi(g_1)$. This contracts the set to one point.

*Part 2.* By part 1 we can fix a compatible $J_1$. By @lem:slin-unitary-basis each $T_xM$ has a basis that turns $\omega_x$ into $\omega_0$ and $J_1$ into $J_0$. So @thm:slin-cayley applies in $T_xM$, with $J_1$ in the role of $J_0$ and the norm of $g_{J_1}$. The formula
$$ W = (J + J_1)^{-1}(J - J_1) $$ {#eq:jhol-cayley}
is a bijection from the tamed structures $J$ on $M$ to the smooth fields $W$ of linear maps with $\lVert W_x \rVert < 1$ and $W_xJ_1 = -J_1W_x$ at each $x$. It is smooth in both directions, since the inverse matrix is a smooth function of the matrix. The conditions on $W$ are convex: if $W$ satisfies them, so does $(1 - t)W$. So the set of the fields $W$ contracts to $W = 0$, that is, $\mathcal{J}_\tau(M, \omega)$ contracts to $J_1$.

*Part 3.* Let $J'$ be defined on the open set $U \supseteq K$, and let $W'$ be its field from @eq:jhol-cayley. Take a smooth $\chi \colon M \to [0, 1]$ that is $1$ near $K$ and has its support in $U$ (@thm:pou-partition-exists). Then $W = \chi W'$, extended by $0$, is a smooth field on $M$ with the two properties. Its structure $J$ is tamed, and equal to $J'$ near $K$. By @thm:slin-cayley a structure is compatible exactly if $W$ is symmetric for $g_{J_1}$, and $\chi W'$ is symmetric if $W'$ is.

The fields $W$ with $W = W'$ on $K$ form a convex set, also if we ask for symmetric ones. It is not empty, as we saw, and a convex set contracts to each of its points.
:::

@fig:jhol-structures shows why we need the detour through metrics. The set $\mathcal{J}(M, \omega)$ is not convex, but it is a retract of a convex set. In part 3 it is important that $J'$ is given on a neighborhood of $K$ and not only on $K$. This is the form that Chapter 10 uses. There $K$ is the image of a closed ball, and $J'$ is the image of $J_0$.

::: figure fig:jhol-structures {fig=g16-jhol-structures width=0.8}
The idea of part 1. The metrics form a convex set, blue. The metrics $g_J$ of compatible structures form a curved subset, orange. The straight path from $g_J$ to $g_1$ leaves the subset, and $\Phi$ brings it back. The dashed arrows show $\Phi$ at three moments. The picture is exact for the metrics $a \, dq^2 + b \, dp^2$ on a plane. There the curve is $ab = 1$.
:::

Not each manifold of even dimension has an almost complex structure, even if it is orientable. The sphere $S^4$ has none. This is *stated*: it is a theorem of Ehresmann and Hopf [@cannasdasilva2001, Lecture 13]. The sphere $S^6$ has one, although it has no symplectic form (@cor:darb-no-sphere). It comes from the vector product of $\mathbb{R}^7$ (@exr:jhol-s6).

## The first Chern number of a sphere

Let $u \colon S^2 \to M$ be a continuous map into a symplectic manifold of dimension $2n$. A *symplectic frame* along $u$ over a set $D \subseteq S^2$ is a continuous family of linear maps $F(\zeta) \colon \mathbb{R}^{2n} \to T_{u(\zeta)}M$ for $\zeta \in D$ with $F(\zeta)^*\omega = \omega_0$. A frame over the whole sphere need not exist. We measure the obstruction by a loop in $\operatorname{Sp}(2n)$.

::: lemma lem:jhol-frames (Frames over cubes) {lean="none: Mathlib has no symplectic manifolds"}
Let $k \ge 1$, and let $v \colon [0, 1]^k \to M$ be continuous. Then there is a symplectic frame along $v$ over $[0, 1]^k$.
:::

::: proof
Near each point of $M$ there is a frame, by the symplectic bases in the proof of @thm:jhol-compatible. So we can divide the cube into small equal cubes such that a frame exists over each of them. Order the small cubes by their first index, then by the second, and so on. We add them one after the other. The next small cube $Q$ meets the union of the earlier ones in a set $A$, a union of faces of $Q$ that all contain the lowest corner of $Q$. If $A$ is empty, there is nothing to do. Otherwise take coordinates in which $Q = [0, 1]^k$ and $A$ is the set where $x_j = 0$ for some $j$ in a set $S$ of indices. The map $r(x) = x - (\min_{j \in S} x_j)\sum_{j \in S} e_j$ is a continuous map $Q \to A$ with $r = \operatorname{id}$ on $A$.

Let $F$ be the frame over the earlier cubes and $G$ a frame over $Q$. On $A$ we have $F = GP$ with a continuous $P \colon A \to \operatorname{Sp}(2n)$. Then $G(\zeta)P(r(\zeta))$ is a frame over $Q$ that equals $F$ on $A$. So $F$ extends to $Q$.
:::

Write $S^2 = \mathbb{C} \cup \{\infty\}$ with the coordinate $\zeta$, and let $D_+ = \{|\zeta| \le 1\}$ and $D_- = \{|\zeta| \ge 1\} \cup \{\infty\}$. Both are homeomorphic to a square, so there are frames $F_+$ over $D_+$ and $F_-$ over $D_-$.

::: definition def:jhol-chern-number (First Chern number of a sphere) {lean="none: Mathlib has no Chern classes and no symplectic manifolds"}
The *first Chern number* $c_1(u)$ is the Maslov index (@def:slin-maslov-loop) of the loop
$$ P(\theta) = F_+(e^{i\theta})^{-1}F_-(e^{i\theta}) , \qquad 0 \le \theta \le 2\pi , $$ {#eq:jhol-clutching}
in $\operatorname{Sp}(2n)$.
:::

::: proposition prop:jhol-chern-number (The number is well defined) {lean="none: Mathlib has no Chern classes and no symplectic manifolds"}
1. The number $c_1(u)$ does not depend on the frames, and homotopic maps have the same number.
2. Let $J$ be compatible with $\omega$. Let $G_+$ and $G_-$ be frames of complex vector spaces, that is, continuous families of linear maps with $GJ_0 = JG$. Then $c_1(u)$ is the degree of the loop $\det_{\mathbb{C}}(G_+^{-1}G_-)$ on the circle in $\mathbb{C} \setminus \{0\}$.
:::

::: proof
*Part 1.* Other frames are $F_\pm R_\pm$ with continuous maps $R_\pm \colon D_\pm \to \operatorname{Sp}(2n)$. The new loop is $R_+^{-1}PR_-$. The restriction of $R_\pm$ to the circle extends to a disc, so it is homotopic to a constant loop and has the index $0$. By @eq:slin-index-product the new loop has the index of $P$. For a homotopy $u_t$ we apply @lem:jhol-frames to the cubes $D_\pm \times [0, 1]$. The loops $P_t$ then depend continuously on $t$, and so their index is constant.

*Part 2.* The Gram-Schmidt process for the Hermitian form of $J$ makes $G_\pm$ into unitary frames $F_\pm = G_\pm T_\pm$, where $T_\pm$ is a triangular matrix with positive numbers on the diagonal. A unitary frame is symplectic by @eq:slin-hermitian. The loop $P = T_+^{-1}G_+^{-1}G_-T_-$ lies in $U(n)$, so its index is the degree of $\det_{\mathbb{C}}P$. This determinant is a positive function times $\det_{\mathbb{C}}(G_+^{-1}G_-)$, and a positive factor does not change the degree.
:::

So $c_1(u)$ depends only on $\omega$ and on the homotopy class of $u$, and we may compute it with any compatible $J$. The theory of characteristic classes shows more: there is a class $c_1(M, \omega)$ in $H^2(M; \mathbb{Z})$, and $c_1(u)$ is its value on the homology class of $u$. This is *stated* here, and we do not use it in a proof.

::: example ex:jhol-chern-numbers (Two values)
*The sphere itself.* Let $M = S^2$ and $u = \operatorname{id}$. Take $\partial_\zeta$ as a complex frame over $D_+$ and $\partial_\eta$ over $D_-$, where $\eta = 1/\zeta$. Since $d\zeta/d\eta = -\zeta^2$, we have $\partial_\eta = -\zeta^2\,\partial_\zeta$. So $G_+^{-1}G_- = -\zeta^2$, a loop of degree $2$, and $c_1 = 2$.

*A line.* Let $u(\zeta) = [\zeta : 1 : 0 : \dots : 0]$ in $\mathbb{C}P^n$. Over $D_+$ use the chart with the second coordinate $1$ and its coordinates $w_1 = \zeta$, $w_2, \dots, w_n$. Over $D_-$ use the chart with the first coordinate $1$ and its coordinates $v_1 = 1/w_1$ and $v_k = w_k/w_1$ for $k \ge 2$. At points of the line
$$ \partial_{v_1} = -\zeta^2\,\partial_{w_1} , \qquad \partial_{v_k} = \zeta\,\partial_{w_k} \quad (k \ge 2) . $$
The determinant is $-\zeta^2\zeta^{n - 1} = -\zeta^{n + 1}$, so a line in $\mathbb{C}P^n$ has $c_1 = n + 1$.
:::

The first value also holds for $u(\zeta) = (\zeta, c)$ in $S^2 \times T^{2n - 2}$, since the torus adds constant frames: there $c_1(u) = 2$.

::: check chk:jhol-compatible
1. Let $J$ be compatible with $\omega$. With which form is $-J$ compatible?
2. Why does part 3 of @thm:jhol-compatible fail if $J'$ is only a continuous field over the points of $K$?
3. Find $c_1$ of the constant map and of $\zeta \mapsto \zeta^d$ from $S^2$ to $S^2$, for $d \ge 1$.
4. A sphere $u$ lies in $\mathbb{R}^{2n}$. What is $c_1(u)$?
:::
