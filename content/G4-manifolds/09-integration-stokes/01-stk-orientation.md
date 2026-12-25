---
title: Orientation
---

A small circle drawn on a surface has a sense of turning. On the sphere we can choose this sense at every point so that it varies continuously, for example counterclockwise seen from outside. On the Möbius band we cannot: carry a small turning circle once around the band, and it comes back turning the other way. This section turns that picture into a definition.

## Orientations of a vector space

In $\mathbb{R}^2$ the basis $(e_1, e_2)$ turns counterclockwise, and $(e_2, e_1)$ turns clockwise. The matrix that changes one basis into the other has the [[determinant|determinant]] $-1$. In general, two ordered bases of a real vector space $V$ of dimension $n \ge 1$ have the same orientation if the matrix that changes one into the other has a positive determinant. This is an equivalence relation with exactly two classes, since determinants multiply. An **orientation** of $V$ is a choice of one class. Its bases are the positive bases, and the others are the negative bases. For $n = 0$, an orientation is a choice of the sign $+1$ or $-1$.

An invertible linear map $A \colon V \to W$ between oriented spaces preserves the orientations if it maps positive bases to positive bases. For $V = W$ this holds exactly when $\det A > 0$. A nonzero alternating $n$-tensor $\alpha$ on $V$ also gives an orientation: the bases with $\alpha(v_1, \dots, v_n) > 0$. By @eq:dfm-wedge-det two such tensors give the same orientation if and only if one is a positive multiple of the other.

## Orientations of a manifold

On a manifold we choose an orientation of each tangent space, and we want the choice to vary continuously. A chart gives such a choice on its domain: the coordinate basis $(\partial_1, \dots, \partial_n)$ at each point.

::: definition def:stk-orientation (Orientation of a manifold)
Let $M$ be a smooth manifold of dimension $n \ge 1$, with or without boundary. A pointwise orientation of $M$ chooses an orientation of $T_pM$ for each $p \in M$. A chart $(U, x)$ is positive if its coordinate basis is positive at each point of $U$, and negative if it is negative at each point. The pointwise orientation is continuous if each point of $M$ lies in the domain of a chart that is positive or negative. An **orientation of a manifold** is a continuous pointwise orientation. A manifold is **orientable** if it has an orientation. An oriented manifold is a manifold with a chosen orientation.
:::

::: lean def:stk-orientation
:::

A $0$-manifold is a set of points, and an orientation of it is a choice of a sign at each point. If $M$ is connected and orientable, it has exactly two orientations. Indeed, two orientations agree on an open set and disagree on an open set, by the continuity, and one of these sets is empty. The opposite orientation of an oriented $M$ is written $-M$.

Charts give a second description. Two positive charts $(U, x)$ and $(V, y)$ change the positive basis $(\partial / \partial x^i)$ into the positive basis $(\partial / \partial y^j)$ by the Jacobian matrix of the transition $y \circ x^{-1}$. So the [[jacobian-determinant|Jacobian determinant]] of the transition is positive on $x(U \cap V)$.

::: definition def:stk-oriented-atlas (Oriented atlas)
An **oriented atlas** of $M$ is an atlas whose transition maps all have a positive Jacobian determinant at each point.
:::

::: lean def:stk-oriented-atlas
:::

If $n \ge 2$ or $\partial M$ is empty, the positive charts of an orientation form an oriented atlas, by the next paragraph. Conversely, an oriented atlas defines an orientation: at $p$ take the class of the coordinate basis of any chart of the atlas at $p$. The transitions have positive determinants, so the class does not depend on the chart, and each chart of the atlas is positive. So a manifold of dimension $n \ge 2$, or without boundary, is orientable if and only if it has an oriented atlas.

A chart with a connected domain is either positive or negative for a given orientation, since the sign of the determinant cannot change on a connected set. A negative chart becomes positive after we change the sign of its first coordinate, unless $n = 1$ and the chart meets $\partial M$, since then the change does not keep $\mathbb{H}^1$. The interval $[a, b]$ with the orientation of $\partial_t$ shows this: each chart near $b$ with values in $\mathbb{H}^1$, such as $b - t$, is negative. So $[a, b]$ is oriented but has no oriented atlas, and for this reason the definition allows negative charts. So, to orient a manifold with a few connected charts, we only need the signs of the transition determinants.

## Spheres and tori

::: example ex:stk-sphere-atlas (The sphere $S^n$)
The stereographic charts $\varphi_N$ and $\varphi_S$ of @eq:smf-stereo-n cover $S^n$, and by @exr:smf-stereo-sn their transition is the inversion $u \mapsto u / |u|^2$ of $\mathbb{R}^n \setminus \{0\}$. Its Jacobian matrix is $|u|^{-2}(I - 2 \hat u \hat u^{T})$ with $\hat u = u / |u|$. The matrix $I - 2 \hat u \hat u^{T}$ is the reflection in the hyperplane at a right angle to $\hat u$, with the determinant $-1$. So the determinant is $-|u|^{-2n}$, which is negative. Replace $\varphi_S$ by $\varphi_S$ followed by the reflection of the first coordinate. The new transition has the determinant $|u|^{-2n} > 0$, and the two charts form an oriented atlas. So $S^n$ is orientable for each $n \ge 1$.
:::

::: example ex:stk-torus-atlas (The torus $T^n$)
The angle charts of $T^n = S^1 \times \dots \times S^1$ take each point to its $n$ angles, each in an open interval of length $2\pi$. On the overlap of two such charts the angles differ by constant multiples of $2\pi$ on each component. So each transition is a translation, with the Jacobian matrix $I$ and the determinant $1$. The angle charts form an oriented atlas, and $T^n$ is orientable.
:::

Every open subset of an orientable manifold is orientable, with the restricted charts. A product $M \times N$ of oriented manifolds is oriented by the product charts, whose transitions have the determinant $\det(\cdot) \det(\cdot)$ of the two factors.

## The Möbius band and the projective spaces

The open Möbius band $E_1$ of @ex:vbd-mobius-band is the quotient of the plane by $(t, v) \sim (t + 2\pi, -v)$. Let $q \colon \mathbb{R}^2 \to E_1$ be the quotient map, a local diffeomorphism, and let $\tau(t, v) = (t + 2\pi, -v)$. Then $q \circ \tau = q$, and $\det d\tau = -1$.

::: proposition prop:stk-mobius (The Möbius band) {lean="none: this library has orientations of manifolds, but not this result"}
The open Möbius band $E_1$ is not orientable.
:::

::: proof
Suppose that $E_1$ has an orientation. At each point $z$ of the plane, choose the orientation of $T_z\mathbb{R}^2$ that $dq_z$ maps to the orientation of $E_1$. This is a continuous pointwise orientation of the plane, since $q$ maps small discs diffeomorphically onto open sets of $E_1$. The plane is connected, so it is the standard orientation or its opposite at every point. From $q \circ \tau = q$ we get $dq_{\tau(z)} \circ d\tau_z = dq_z$. So $d\tau_z$ maps the chosen orientation at $z$ to the chosen orientation at $\tau(z)$, and $\det d\tau > 0$. This contradicts $\det d\tau = -1$.
:::

The same argument works for each quotient by a group of diffeomorphisms that reverses an orientation of a connected cover. The real projective space $\mathbb{R}P^n$ is the quotient of $S^n$ by the antipodal map $a(p) = -p$ (@def:smf-real-projective-space), and the quotient map $\pi \colon S^n \to \mathbb{R}P^n$ is a local diffeomorphism (@thm:smf-projective). Orient $S^n$ by the outward normal: a basis $(v_1, \dots, v_n)$ of $T_pS^n$ is positive if $(p, v_1, \dots, v_n)$ is a positive basis of $\mathbb{R}^{n+1}$. Then $da_p(v_i) = -v_i$ at the point $-p$, and $(-p, -v_1, \dots, -v_n)$ is $(-1)^{n+1}$ times the basis $(p, v_1, \dots, v_n)$ in the sense of the determinant. So $a$ preserves the orientation of $S^n$ if $n$ is odd and reverses it if $n$ is even. @fig:stk-projective shows the case $n = 2$.

::: figure fig:stk-projective {fig=g4-stk-projective width=1.0}
The antipodal map of $S^2$ reverses the orientation. (a) A small triangle $p_1 p_2 p_3$ near the north pole, run counterclockwise seen from outside, and its image $-p_1, -p_2, -p_3$ near the south pole, which runs clockwise seen from outside. (b) The same two triangles seen from above the north pole and from below the south pole, with their senses of turning.
:::

::: proposition prop:stk-projective (Orientability of $\mathbb{R}P^n$) {lean="none: the statement uses the smooth structure of the projective space, which this library has not defined yet"}
For $n \ge 1$, $\mathbb{R}P^n$ is orientable if and only if $n$ is odd.
:::

::: proof
Let $n$ be odd. At $[p] = \pi(p)$, give $T_{[p]}\mathbb{R}P^n$ the orientation that $d\pi_p$ maps from the orientation of $T_pS^n$. The point $-p$ gives the same orientation, since $\pi \circ a = \pi$ and $a$ preserves the orientation. The images under $\pi$ of the positive charts of $S^n$ with small domains are positive charts of this pointwise orientation, so it is continuous.

Let $n$ be even, and suppose that $\mathbb{R}P^n$ has an orientation. Pull it back to $S^n$ by $\pi$, as in the proof of @prop:stk-mobius. Since $S^n$ is connected, the pullback is the outward orientation or its opposite. Since $\pi \circ a = \pi$, the map $a$ preserves the pullback, but $a$ reverses the orientation of $S^n$. This is a contradiction.
:::

By @prop:smf-so3-ball, $SO(3)$ is homeomorphic to $\mathbb{R}P^3$. It is orientable, since every Lie group is orientable, by a frame of left invariant vector fields (@exr:stk-lie-orientable). Chapter 12 returns to these fields.

The orientations of surfaces in N2 and G3 are special cases. A [[surface-orientation|surface orientation]] of a surface $S$ in $\mathbb{R}^3$ is a continuous unit normal $N$. It orients $T_pS$ by the bases $(v, w)$ with $\det(N, v, w) > 0$, and the positive charts of G3 are the positive charts of this orientation. @prop:stk-mobius, applied to the band of N2 with its edge removed, gives @prop:mobius-not-orientable, since an open subset of an orientable surface is orientable.

::: check chk:stk-orientation
1. Which of the bases $(e_2, e_3, e_1)$ and $(e_2, e_1, e_3)$ of $\mathbb{R}^3$ have the orientation of $(e_1, e_2, e_3)$?
2. The chart $(t, v) \mapsto [t, v]$ of $E_1$ on $(0, 2\pi) \times \mathbb{R}$ and the chart on $(\pi, 3\pi) \times \mathbb{R}$ overlap in two strips. Find the sign of the transition determinant on each strip.
3. Does the antipodal map of $S^3$ preserve the outward orientation?
:::
