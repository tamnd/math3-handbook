---
title: Volume forms and the boundary orientation
---

The area form $\omega_p(v, w) = \det(p, v, w)$ of $S^2$ (@eq:dfm-area-form) is positive on a basis $(v, w)$ of $T_pS^2$ exactly when the basis turns counterclockwise seen from outside. So one form, nowhere $0$, records the outward orientation at every point at once. This section shows that every orientation comes from such a form, and then orients the boundary of a manifold.

## Volume forms

::: definition def:stk-volume-form (Volume form)
A **volume form** on a manifold $M$ of dimension $n \ge 1$ is an $n$-form $\mu \in \Omega^n(M)$ with $\mu_p \ne 0$ at each point $p$. It is positive for an orientation of $M$ if $\mu_p(v_1, \dots, v_n) > 0$ for each positive basis of each $T_pM$.
:::

::: lean def:stk-volume-form
:::

In a chart, $\mu = f \, dx^1 \wedge \dots \wedge dx^n$ with $f = \mu(\partial_1, \dots, \partial_n)$ and $f \ne 0$. On $S^2$ the area form is $\sin\varphi \, d\varphi \wedge d\theta$ in spherical coordinates (@eq:dfm-area-spherical), with $\sin\varphi > 0$, and $-4(1 + u^2 + v^2)^{-2} \, du \wedge dv$ in the chart $\varphi_N$ (@eq:dfm-area-stereo). So the spherical chart $(\varphi, \theta)$ is positive for the outward orientation, and $\varphi_N$ is negative.

::: theorem thm:stk-volume-form-orientable (Volume forms and orientations) {lean="none: this library has orientations and volume forms, but not this result"}
A manifold $M$ of dimension $n \ge 1$, with or without boundary, is orientable if and only if it has a volume form. Each volume form is positive for exactly one orientation, and two volume forms are positive for the same orientation if and only if their quotient is a positive function.
:::

::: proof
Let $\mu$ be a volume form. At each $p$, choose the orientation of $T_pM$ whose positive bases have $\mu_p > 0$. Let $(U, x)$ be a chart with $U$ connected. Then $f = \mu(\partial_1, \dots, \partial_n)$ has no zero on $U$, so it has one sign. So the chart is positive if $f > 0$ and negative if $f < 0$, and the pointwise orientation is continuous. Each other orientation for which $\mu$ is positive equals this one at each point. If $\nu$ is a second volume form, then $\nu = g \mu$ for the smooth function $g = \nu(\partial_1, \dots, \partial_n) / f$, and $\nu$ is positive for the same orientation exactly when $g > 0$.

Conversely, let $M$ be oriented. Cover $M$ by charts $(U_\alpha, x_\alpha)$ with connected domains, each positive or negative, with the sign $\epsilon_\alpha = \pm 1$, and let $\{\rho_\alpha\}$ be a partition of unity with $\operatorname{supp} \rho_\alpha \subseteq U_\alpha$ (@thm:pou-partition-exists). Put
$$ \mu = \sum_\alpha \epsilon_\alpha \rho_\alpha \, dx_\alpha^1 \wedge \dots \wedge dx_\alpha^n , $$ {#eq:stk-volume-glue}
where each term is extended by $0$ outside $U_\alpha$. The sum is locally finite, so $\mu$ is smooth. Let $(v_1, \dots, v_n)$ be a positive basis of $T_pM$. Each term gives $\epsilon_\alpha \rho_\alpha(p) \det(dx_\alpha^i(v_j)) \ge 0$, and the terms with $\rho_\alpha(p) > 0$ give a positive value. At least one such term exists, since the $\rho_\alpha(p)$ add up to $1$. So $\mu_p(v_1, \dots, v_n) > 0$, and $\mu$ is a volume form.
:::

The torus $T^2$ has the volume form $d\theta \wedge d\varphi$ of its angle charts. The open Möbius band has no volume form, by @prop:stk-mobius.

## Maps that preserve the orientation

::: definition def:stk-orientation-preserving (Maps that preserve the orientation)
Let $M$ and $N$ be oriented manifolds of the same dimension, and let $F \colon M \to N$ be a local diffeomorphism. Then $F$ is **orientation preserving** if each $dF_p$ maps positive bases of $T_pM$ to positive bases of $T_{F(p)}N$, and orientation reversing if it maps them to negative bases.
:::

::: lean def:stk-orientation-preserving
:::

If $\mu$ is a positive volume form on $N$, then by the definition of the pullback, $F$ preserves the orientation exactly when $F^*\mu$ is positive on $M$. For a map of open sets of $\mathbb{R}^n$ this is the sign of the Jacobian determinant, by @prop:dfm-top-pullback. A chart is positive exactly when it preserves the orientation as a map to $\mathbb{R}^n$. The antipodal map of $S^n$ preserves the outward orientation if $n$ is odd and reverses it if $n$ is even, as in @sec:stk-orientation.

## The orientation double cover

A manifold that cannot be oriented has a cover with two sheets that can. A point of the cover is a point of $M$ together with one of the two orientations of its tangent space.

::: definition def:stk-orientation-cover (Orientation double cover)
Let $M$ be a manifold of dimension $n \ge 1$. Its **orientation double cover** is the set $\widetilde{M}$ of the pairs $(p, o)$, where $p \in M$ and $o$ is an orientation of $T_pM$, with the map $\pi(p, o) = p$. For each chart $(U, x)$ of $M$, the two sets $U^\pm = \{(p, \pm o_x(p)) : p \in U\}$, where $o_x(p)$ is the class of the coordinate basis, are the domains of the charts $x \circ \pi$ of $\widetilde{M}$.
:::

::: lean def:stk-orientation-cover
:::

::: proposition prop:stk-double-cover (The orientation double cover) {lean="none: this library has the orientation double cover as a set, but not its smooth structure"}
The charts of @def:stk-orientation-cover form a smooth atlas of a Hausdorff second countable topology on $\widetilde{M}$. The map $\pi$ is a local diffeomorphism, two to one. The tangent space at $(p, o)$ has the orientation that $d\pi$ maps to $o$, and this is an orientation of $\widetilde{M}$.
:::

::: proof
Two charts $x \circ \pi$ on $U^+$ and $y \circ \pi$ on $V^+$ meet in the set of the points $(p, o_x(p))$ with $o_x(p) = o_y(p)$. This is the part of $U \cap V$ where the transition $y \circ x^{-1}$ has a positive determinant, which is open, and the transition of the two charts of $\widetilde{M}$ is $y \circ x^{-1}$ there. The other cases are the same. So the charts form a smooth atlas, and $\pi$ is a local diffeomorphism in these charts. Two distinct points of $\widetilde{M}$ over one $p$ lie in the disjoint sets $U^+$ and $U^-$, and points over distinct points of $M$ are separated by the preimages of open sets of $M$. A countable atlas of $M$ gives a countable atlas of $\widetilde{M}$. Finally, the chart $x \circ \pi$ on $U^+$ maps the given orientation at $(p, o_x(p))$ to the coordinate orientation $o_x(p)$, so it is a positive chart. On $U^-$ the chart becomes positive after the sign of its first coordinate is changed.
:::

If $M$ is oriented, $\widetilde{M}$ is two copies of $M$, one for each orientation. The cases of interest are the other ones.

::: example ex:stk-projective-cover (The cover of $\mathbb{R}P^2$)
The map $p \mapsto (\pi(p), d\pi_p(o_p))$, where $o_p$ is the outward orientation of $T_pS^2$, is a diffeomorphism from $S^2$ onto the orientation double cover of $\mathbb{R}P^2$. It is one to one because $a$ reverses the orientation: the points $p$ and $-p$ give the two different orientations at $\pi(p)$. In charts it is $\pi$ itself, so it is a local diffeomorphism. So the cover of @def:stk-orientation-cover is the sphere, and the antipodal map exchanges its two sheets.
:::

For the Möbius band $E_1$, the cover is the cylinder $S^1 \times \mathbb{R}$, which goes around the band twice, as @fig:stk-double-cover shows. A point $[t, v]$ of the band with the orientation that comes from $(\partial_t, \partial_v)$ at $(t, v)$ is the same as $[t + 2\pi, -v]$ with the opposite orientation, so the cover is the quotient of the plane by $(t, v) \sim (t + 4\pi, v)$.

::: figure fig:stk-double-cover {fig=g4-stk-double-cover width=1.0}
The orientation double cover of the Möbius band. (a) The band, with its central circle and a small turning circle that comes back reversed after one trip around. (b) The cylinder over it, with angles $t \in [0, 4\pi]$. The marked arcs $t \in [0, 2\pi]$ and $t \in [2\pi, 4\pi]$ both cover the whole band, and the turning circle keeps its sense on the cylinder.
:::

## The boundary orientation

On the closed unit disc the boundary circle is usually run counterclockwise, with the disc on the left. On the annulus $1 \le |x| \le 2$ the outer circle runs counterclockwise and the inner circle runs clockwise. One rule gives both.

Let $M$ have a boundary, and let $p \in \partial M$. A vector $v \in T_pM$ points outward if $dx^n(v) < 0$ in a boundary chart with values in the half-space $\mathbb{H}^n = \{x^n \ge 0\}$ (@def:smf-half-space). This does not depend on the boundary chart, since a transition maps $\partial \mathbb{H}^n$ into itself and the interior into the interior, so $\partial y^n / \partial x^n > 0$ on the boundary.

::: definition def:stk-boundary-orientation (Boundary orientation) {lean="none: the definition uses the smooth structure of the boundary, which Mathlib does not have"}
Let $M$ be an oriented manifold of dimension $n \ge 1$ with boundary. The **boundary orientation** of $\partial M$ takes a basis $(v_1, \dots, v_{n-1})$ of $T_p\partial M$ to be positive if $(N, v_1, \dots, v_{n-1})$ is a positive basis of $T_pM$ for an outward vector $N$. For $n = 1$, a boundary point gets the sign $+1$ if an outward vector is a positive basis of $T_pM$, and $-1$ otherwise.
:::

In short, the outward normal comes first. Two outward vectors differ by a positive multiple plus a tangent vector of $\partial M$, so the rule does not depend on $N$. On $[a, b]$ with the orientation of $\partial_t$, the point $b$ gets $+1$ and $a$ gets $-1$. For the closed disc, at $p = (1, 0)$ the outward vector is $e_1$ and $(e_1, e_2)$ is positive, so $e_2$ is positive: the circle runs counterclockwise. On the inner circle of the annulus at $(1, 0)$, the outward vector is $-e_1$, and $(-e_1, -e_2)$ is positive, so the circle runs clockwise. @fig:stk-boundary draws these rules.

::: figure fig:stk-boundary {fig=g4-stk-boundary width=1.0}
Outward normal first. (a) The closed disc: at each boundary point the outward normal $N$ and the positive tangent $v$ form a counterclockwise pair. (b) The annulus: the outer circle runs counterclockwise and the inner circle clockwise, and in both cases the region lies on the left. (c) A solid cylinder: on the top the boundary orientation turns counterclockwise seen from above, on the bottom clockwise seen from above, and on the side it turns counterclockwise seen from outside.
:::

The boundary orientation is continuous. Let $(U, x)$ be a positive boundary chart. At a boundary point, $-\partial_n$ points outward, and $(-\partial_n, \partial_1, \dots, \partial_{n-1})$ is obtained from $(\partial_1, \dots, \partial_n)$ by $n - 1$ exchanges and one change of sign. So the chart $(x^1, \dots, x^{n-1})$ of $\partial M$ has the sign $(-1)^n$ at each point. In particular,
$$ \partial \mathbb{H}^n = \mathbb{R}^{n-1} \text{ with the sign } (-1)^n . $$ {#eq:stk-half-space-boundary}
For $M \times [0, 1]$ with the product orientation, with $\partial_t$ last, the outward vector is $\partial_t$ at $t = 1$ and $-\partial_t$ at $t = 0$. So $\partial(M \times [0, 1]) = (-1)^{m} (M \times \{1\} - M \times \{0\})$ for $\dim M = m$, and for $[0, 1] \times M$ it is $M \times \{1\}$ minus $M \times \{0\}$ without the sign.

::: proposition prop:stk-boundary-sphere (The sphere as a boundary) {lean="none: the statement uses the boundary orientation, which this library has not defined yet"}
The boundary orientation of $S^{n-1} = \partial \bar B^n$, for the standard orientation of the closed ball, is the orientation of $S^{n-1}$ by the outward normal of @sec:stk-orientation.
:::

::: proof
At $p \in S^{n-1}$ the vector $p$ points outward from the ball. A basis $(v_1, \dots, v_{n-1})$ of $T_pS^{n-1}$ is positive for the boundary orientation if $(p, v_1, \dots, v_{n-1})$ is a positive basis of $\mathbb{R}^n$, and that is the definition of the outward orientation.
:::

::: check chk:stk-volume-forms
1. Is $x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$ a volume form on $\mathbb{R}^3$? On $S^2$, after the pullback by the inclusion?
2. Orient the strip $[0, 1] \times \mathbb{R}$ by $(\partial_t, \partial_v)$. Which way does each of its two boundary lines run?
3. Show that the map $(x, y, z) \mapsto (x, y, -z)$ of $S^2$ reverses the outward orientation.
:::
