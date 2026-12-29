---
title: Touching and right angles
---

An inversion bends lines into circles, but it keeps two things that olympiad problems care about: touching and right angles. With them we make two circles concentric.

## Curves and their images

In this chapter a *curve* is a line or a circle. For a curve $\kappa$, write $\kappa'$ for the whole line or circle that contains the image of $\kappa$ by @thm:ivc-line-circle. The curve $\kappa'$ passes through $O$ exactly when $\kappa$ is a line. Its points other than $O$ are the images of the points of $\kappa$ other than $O$, and $(\kappa')' = \kappa$.

A line and a circle touch when they have exactly one common point (@def:cir-tangent), and two circles touch when they have exactly one common point. Two lines with one common point do not touch in this sense. Two circles that touch at $T$ have a common tangent at $T$ (@thm:rax-radical-axis (c)).

## Touching is kept

::: proposition prop:ivc-tangent (Touching curves) {lean="none: G24 writes no Lean; the proof counts the common points"}
Let $\kappa_1$ and $\kappa_2$ be two different curves, not both lines.

(a) If $\kappa_1$ and $\kappa_2$ touch at a point $T \ne O$, then $\kappa_1'$ and $\kappa_2'$ touch at $T'$.

(b) If $\kappa_1$ and $\kappa_2$ touch at $O$, then $\kappa_1'$ and $\kappa_2'$ are two different parallel lines.

(c) If $\ell_1$ and $\ell_2$ are two different parallel lines, then $\ell_1'$ and $\ell_2'$ touch at $O$.
:::

::: proof
The inversion is a bijection of the plane without $O$. So the common points of $\kappa_1'$ and $\kappa_2'$ other than $O$ are the images of the common points of $\kappa_1$ and $\kappa_2$ other than $O$. The point $O$ is on both $\kappa_1'$ and $\kappa_2'$ only when both $\kappa_1$ and $\kappa_2$ are lines.

(a) Here $\kappa_1$ and $\kappa_2$ have only the common point $T$, and they are not both lines. So $T'$ is the only common point of $\kappa_1'$ and $\kappa_2'$. These are not both lines: otherwise $\kappa_1$ and $\kappa_2$ would both pass through $O$, a second common point. So $\kappa_1'$ and $\kappa_2'$ touch at $T'$.

(b) Both curves pass through $O$, so $\kappa_1'$ and $\kappa_2'$ are lines. They have no common point other than $O$, and $O$ is not on both. So they are parallel, and they are different because $\kappa_1 \ne \kappa_2$.

(c) At most one of the lines passes through $O$, so at most one of $\ell_1'$ and $\ell_2'$ is a line. Both $\ell_1'$ and $\ell_2'$ pass through $O$, and they have no other common point, because $\ell_1$ and $\ell_2$ have none.
:::

The kind of touching may change. The circles $x^2 + y^2 = 1$ and $(x - 3)^2 + y^2 = 4$ touch from outside at $(1, 0)$, because the distance $3$ of the centres is $1 + 2$. Invert at the origin with $k = 1$. The first circle stays, and by @thm:ivc-line-circle (d) with $p = 5$ the second goes to the circle with the centre $(\tfrac35, 0)$ and the radius $\tfrac25$. Now the distance of the centres is $\tfrac35 = 1 - \tfrac25$, so the images touch from inside. In @sec:ivc-uses we need the kind of touching, and we find it with @eq:ivc-power.

## Angles are kept

The *angle* of two curves at a common point $X$ is the angle between their tangents at $X$, a number from $0^\circ$ to $90^\circ$. The tangent of a line is the line itself. Let $\theta$ be the directed angle from one tangent to the other, taken from $0^\circ$ to $180^\circ$. Then the angle of the curves is the smaller of $\theta$ and $180^\circ - \theta$. So $\theta$ and $-\theta$ give the same angle.

::: proposition prop:ivc-angle (Angles of curves) {lean="none: G24 writes no Lean; Mathlib has the derivative of the inversion as EuclideanGeometry.hasFDerivAt_inversion in Mathlib/Geometry/Euclidean/Inversion/Calculus.lean"}
Let $X \ne O$ be a point.

(a) Let a curve $\kappa$ pass through $X$, with the tangent $t$ at $X$, and let $t'$ be the tangent to $\kappa'$ at $X'$. Then $\measuredangle(OX, t') \equiv -\measuredangle(OX, t)$.

(b) Let two curves $\kappa_1$ and $\kappa_2$ pass through $X$, with the tangents $t_1$ and $t_2$ at $X$. Then the tangents $t_1'$ and $t_2'$ of $\kappa_1'$ and $\kappa_2'$ at $X'$ satisfy $\measuredangle(t_1', t_2') \equiv -\measuredangle(t_1, t_2)$. So the angle of $\kappa_1'$ and $\kappa_2'$ at $X'$ equals the angle of $\kappa_1$ and $\kappa_2$ at $X$.
:::

::: figure fig:ivc-angle {fig=g24-ivc-angle width=0.65}
The proof of @prop:ivc-angle. The dashed circle $\sigma$ passes through $O$ and touches the tangent $t$ of $\kappa$ at $X$. Its image is the line $t'$, parallel to the tangent $s$ of $\sigma$ at $O$, and $t'$ touches the image $\kappa'$ at $X'$.
:::

::: proof
(a) First let $t$ be the line $OX$. If $\kappa = t$, then $\kappa' = t$, and $t' = t$. Otherwise $\kappa$ is a circle that touches the line $OX$ at $X$, so $O$ is not on $\kappa$. The line $OX$ is its own image by @thm:ivc-line-circle (a), so by @prop:ivc-tangent (a) the curve $\kappa'$ touches $OX$ at $X'$. Again $t' = OX$, and both directed angles are $0^\circ$.

Now let $t \ne OX$ (@fig:ivc-angle). The perpendicular to $t$ at $X$ and the perpendicular bisector $m$ of $OX$ are not parallel, so they meet at a point $Z$. The circle $\sigma$ with the centre $Z$ through $X$ passes through $O$, and it touches $t$ at $X$ (@thm:cir-tangent-radius). We show that $\sigma' = t'$.

If $\kappa = \sigma$, then $\sigma'$ is a line, and its tangent at $X'$ is $\sigma'$ itself. If $\kappa$ is the line $t$, it touches $\sigma$ at $X$. If $\kappa \ne \sigma$ is a circle, its centre lies on the perpendicular to $t$ at $X$, like $Z$. A second common point $Y$ of $\kappa$ and $\sigma$ would put both centres on the perpendicular bisector of $XY$. This line does not pass through $X$, so it meets the perpendicular to $t$ at $X$ at most once. Then the two centres would be equal, and $\kappa = \sigma$, as both circles pass through $X$. So $\kappa$ touches $\sigma$ at $X$ in each case, and $O$ is not on $\kappa$, because $\kappa$ and $\sigma$ meet only at $X$. By @prop:ivc-tangent (a), $\kappa'$ touches $\sigma'$ at $X'$. Here $\sigma'$ is a line and $\kappa'$ is a circle, so $\sigma'$ is the tangent $t'$.

By @thm:ivc-line-circle (c), $\sigma'$ is parallel to the tangent $s$ of $\sigma$ at $O$. The reflection in $m$ takes $\sigma$ to itself, because $Z$ is on $m$, and it swaps $O$ and $X$. So it takes the tangent $t$ at $X$ to the tangent $s$ at $O$, and it takes the line $OX$ to itself. By @prop:dan-reflection (b), $\measuredangle(OX, s) \equiv -\measuredangle(OX, t)$. As $t'$ is parallel to $s$, $\measuredangle(OX, t') \equiv \measuredangle(OX, s)$.

(b) The line $OX$ passes through $X'$. By (a) and the laws of @prop:dan-laws,
$$ \measuredangle(t_1', t_2') \equiv \measuredangle(OX, t_2') - \measuredangle(OX, t_1') \equiv -\measuredangle(OX, t_2) + \measuredangle(OX, t_1) \equiv -\measuredangle(t_1, t_2) . $$
By the remark before the proposition, the two angles of the curves are equal.
:::

Two circles that meet at two points $X$ and $Y$ have the same angle at both points. The reflection in the line of the centres takes each circle to itself and swaps $X$ and $Y$. So it takes the two tangents at $X$ to the two tangents at $Y$. Two circles meet at a right angle exactly when their tangents at a common point are perpendicular. As a tangent is perpendicular to the radius, this happens exactly when the radii are perpendicular there, so the circles are orthogonal (@def:rax-orthogonal). A line meets a circle at a right angle exactly when it passes through the centre. So an inversion takes orthogonal curves to orthogonal curves.

## Circles that do not move

::: theorem thm:ivc-orthogonal (Circles orthogonal to the circle of inversion) {lean="none: G24 writes no Lean; the proof uses the homothety of thm:ivc-line-circle (d)"}
Let $\omega \ne \Gamma$ be a circle.

(a) The image of $\omega$ is $\omega$ exactly when $\omega$ is orthogonal to $\Gamma$.

(b) If $\omega$ passes through a point $X$ and through its image $X' \ne X$, then $\omega$ is orthogonal to $\Gamma$.
:::

::: proof
(a) If $\omega$ passes through $O$, its image is a line, and $\omega$ is not orthogonal to $\Gamma$, because the power of $O$ is $0 \ne k^2$ (@prop:rax-orthogonal). Otherwise, let $\omega$ have the centre $P$ and the radius $\rho$, and let $p$, $\lambda$ and $Q$ be as in @thm:ivc-line-circle (d). If $\omega$ is orthogonal to $\Gamma$, then $p = k^2$ by @prop:rax-orthogonal. So $\lambda = 1$, the homothety $h$ is the identity, and the image $h(\omega)$ is $\omega$. Conversely, let the image be $\omega$. Then $Q = P$ and $\lvert \lambda \rvert \rho = \rho$. If $P = O$, the image has the radius $k^2/\rho$, so $\rho = k$ and $\omega = \Gamma$, which is excluded. If $P \ne O$, then $Q = P$ gives $\lambda = 1$, that is $p = k^2$, and $\omega$ is orthogonal to $\Gamma$.

(b) The line $OX$ meets $\omega$ at the two different points $X$ and $X'$, which are on the same ray from $O$. By @prop:rax-power, $\operatorname{pow}(O, \omega) = \overline{OX} \cdot \overline{OX'} = \lvert OX \rvert \lvert OX' \rvert = k^2$. So $\omega$ is orthogonal to $\Gamma$ by @prop:rax-orthogonal.
:::

On a circle that is its own image, only the two common points with $\Gamma$ stay. A line is its own image exactly when it passes through $O$, and then it is orthogonal to $\Gamma$ too.

::: proposition prop:ivc-power-circle (The inversion that keeps a circle) {lean="none: G24 writes no Lean; the proposition is the case lambda = 1 of thm:ivc-line-circle (d)"}
Let $\omega$ be a circle, and let $P$ be a point outside $\omega$, with $p = \operatorname{pow}(P, \omega) > 0$. The inversion with the centre $P$ and the radius $\sqrt{p}$ takes $\omega$ to itself. For each point $X$ of $\omega$, the image $X'$ is the second point of the line $PX$ on $\omega$, and $X' = X$ when $PX$ touches $\omega$.
:::

::: proof
The circle $\omega$ does not have the centre $P$, so $\omega \ne \Gamma$. As $\operatorname{pow}(P, \omega) = k^2$, the circle $\omega$ is orthogonal to $\Gamma$ (@prop:rax-orthogonal) and is its own image by @thm:ivc-orthogonal (a). In the proof of @thm:ivc-line-circle (d) we found $X' = h(Y)$, with $Y$ the second point of $PX$ on $\omega$. Here $\lambda = 1$, so $X' = Y$.
:::

If $P$ is inside $\omega$, then $p < 0$. Take the inversion with the centre $P$ and the radius $\sqrt{-p}$, and then the half turn about $P$. Now $\lambda = -1$, and the same proof shows that this map takes each point $X$ of $\omega$ to the second point of $PX$ on $\omega$.

## Two circles with one centre

::: theorem thm:ivc-concentric (Two circles become concentric) {lean="none: G24 writes no Lean; the proof uses the coaxal sets of Chapter 3"}
Let $\omega_1$ and $\omega_2$ be two circles with different centres and no common point, and let $L_1$ and $L_2$ be the limit points of the coaxal set $\{\omega_1, \omega_2\}$. Then $L_1$ and $L_2$ are on neither circle, and an inversion with the centre $L_1$ and any radius takes $\omega_1$ and $\omega_2$ to two circles with the centre $L_2'$.
:::

::: proof
The two circles have one radical axis $\ell$, so they form a coaxal set (@def:rax-coaxal). Let $m$, $K$ and $c$ be as in @prop:rax-limit-points (a). If $c \le 0$, the circles would have a common point by @prop:rax-limit-points (b) and (c). So $c > 0$, and $L_1$ and $L_2$ are the points of $m$ at the distance $\sqrt{c}$ from $K$, by (d). Put a ruler on $m$ with $0$ at $K$, so that $L_1$ and $L_2$ are at $\pm\sqrt{c}$. A circle of the set with the centre $q$ and the radius $\rho$ has $q^2 - \rho^2 = c$, so the power of $\pm\sqrt{c}$ for it is $(q \mp \sqrt{c})^2 - \rho^2 = 2c \mp 2q\sqrt{c}$. This is zero only if $q^2 = c$, that is $\rho = 0$. So no limit point is on $\omega_1$ or $\omega_2$.

Let $\mathcal{F}'$ be the set of the circles with the centre on $\ell$ and the power $-c$ at $K$. By @prop:rax-orthogonal-family (a) it is a coaxal set with the axis $m$ and the power $-c < 0$ at $K$. By @prop:rax-limit-points (b), applied to $\mathcal{F}'$, all its circles pass through $L_1$ and $L_2$. Take two of them, $\sigma_1$ and $\sigma_2$, for example with the centres $K$ and $K + w$ for a unit vector $w$ along $\ell$. By @prop:rax-orthogonal-family (b), both are orthogonal to $\omega_1$ and to $\omega_2$.

Now invert at $L_1$. The circles $\sigma_1$ and $\sigma_2$ pass through $L_1$, so $\sigma_1'$ and $\sigma_2'$ are lines (@thm:ivc-line-circle (c)). Both pass through $L_2'$, and they are different. The circles $\omega_1$ and $\omega_2$ do not pass through $L_1$, so $\omega_1'$ and $\omega_2'$ are circles. Orthogonal circles have common points, and these are not $L_1$. So by @prop:ivc-angle the circle $\omega_1'$ meets $\sigma_1'$ and $\sigma_2'$ at right angles. A line at right angles to a circle passes through its centre. So the centre of $\omega_1'$ is the common point $L_2'$ of the two lines, and the same holds for $\omega_2'$.
:::

::: figure fig:ivc-concentric {fig=g24-ivc-concentric width=0.95}
(a) The circle $\omega_1$ has the centre $(0, 0)$ and the radius $4$, and $\omega_2$ has the centre $(\tfrac74, 0)$ and the radius $\tfrac54$. Two dashed circles pass through their limit points $L_1$ and $L_2$. (b) The inversion with the centre $L_2$ and $k^2 = 48$ keeps $\omega_1$. The image of $\omega_2$ has the centre $L_1'$, and the dashed circles become lines through $L_1'$.
:::

In @fig:ivc-concentric the radical axis is $x = 5$, because the powers $x^2 + y^2 - 16$ and $x^2 - \tfrac72 x + y^2 + \tfrac32$ are equal there. The point $K = (5, 0)$ has the power $c = 9$, so $L_1 = (2, 0)$ and $L_2 = (8, 0)$. Invert at $L_2$ with $k^2 = \operatorname{pow}(L_2, \omega_1) = 48$. Then $\omega_1$ is its own image (@thm:ivc-orthogonal (a)). For $\omega_2$, $p = (\tfrac{25}{4})^2 - \tfrac{25}{16} = \tfrac{75}{2}$ and $\lambda = \tfrac{32}{25}$, so its image has the centre $(8, 0) + \tfrac{32}{25}(-\tfrac{25}{4}, 0) = (0, 0) = L_1'$ and the radius $\tfrac85$.

::: check chk:ivc-angles
1. A circle and a line touch at $O$. What are their images?
2. Find all circles that are their own images under the inversion with the centre $(0, 0)$ and $k = 3$ and have the centre $(5, 0)$.
3. In @fig:ivc-concentric, test that the circle with the centre $(5, 0)$ and the radius $3$ is orthogonal to $\omega_1$ and to $\omega_2$.
4. Two circles meet at a right angle at $X$. Do they meet at a right angle at their second common point?
:::
