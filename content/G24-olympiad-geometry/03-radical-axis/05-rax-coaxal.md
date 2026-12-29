---
title: Families of circles
---

All circles through two points $X$ and $Y$ have the radical axis $XY$. Which other sets of circles share one radical axis?

## Coaxal circles

::: definition def:rax-coaxal (Coaxal circles) {lean="none: G24 writes no Lean"}
A set of at least two circles with pairwise different centres is a set of **coaxal circles** when every two of them have the same radical axis.
:::

::: proposition prop:rax-limit-points (The three kinds of coaxal circles) {lean="none: G24 writes no Lean"}
Let the circles of a coaxal set have the radical axis $\ell$.

(a) Their centres are on one line $m \perp \ell$. With $K$ the common point of $\ell$ and $m$, all the circles have the same power $c$ at $K$. A circle with its centre $Q$ on $m$ and the radius $\rho$ can be added to the set exactly when $\lvert KQ \rvert^2 - \rho^2 = c$.

(b) If $c < 0$, all the circles pass through the two points of $\ell$ at the distance $\sqrt{-c}$ from $K$.

(c) If $c = 0$, all the circles touch $\ell$ at $K$.

(d) If $c > 0$, no two of the circles have a common point. Let $L_1$ and $L_2$ be the two points of $m$ at the distance $\sqrt{c}$ from $K$, the *limit points* of the set. Then each circle of the set has exactly one limit point inside it.
:::

::: proof
(a) Let $Q_1$ be the centre of one circle. For every other centre $Q$, the line $Q_1 Q$ is perpendicular to $\ell$ by @thm:rax-radical-axis (a), so it is the line $m$ through $Q_1$ perpendicular to $\ell$. The point $K$ is on every axis, so its powers are equal. Now let $Q$ be on $m$ and let $\Gamma$ have the centre $Q$ and the radius $\rho$. For $P$ on $\ell$, @thm:pyt-similar in the triangle $PKQ$ (or $P = K$, or $Q = K$) gives
$$ \operatorname{pow}(P, \Gamma) = \lvert PK \rvert^2 + \lvert KQ \rvert^2 - \rho^2 . $$ {#eq:rax-power-on-axis}
If $\lvert KQ \rvert^2 - \rho^2 = c$, every point of $\ell$ has the power $\lvert PK \rvert^2 + c$ for $\Gamma$ and for each circle of the set, so $\ell$ is the radical axis. If not, $K$ has two different powers.

(b), (c) By @eq:rax-power-on-axis, a point $P$ of $\ell$ is on a circle of the set exactly when $\lvert PK \rvert^2 = -c$. This gives two points if $c < 0$, and only $K$ if $c = 0$. In case (c) the radius $QK$ is perpendicular to $\ell$, so $\ell$ is the tangent at $K$ by @thm:cir-tangent-radius (a).

(d) A common point of two circles has the power $0$ for both, so it is on $\ell$. But no point of $\ell$ is on a circle, by @eq:rax-power-on-axis. For the limit points, take a ruler on $m$ with $K$ at $0$, $L_1$ at $\sqrt{c}$, $L_2$ at $-\sqrt{c}$ and $Q$ at $q$, so $\rho^2 = q^2 - c$. Then
$$ \operatorname{pow}(L_1, \Gamma) = (\sqrt{c} - q)^2 - q^2 + c = 2\sqrt{c}\,(\sqrt{c} - q), \qquad \operatorname{pow}(L_2, \Gamma) = 2\sqrt{c}\,(\sqrt{c} + q) . $$
Their product is $4c\,(c - q^2) = -4c\rho^2 < 0$. So exactly one of the two powers is negative, and exactly one limit point is inside $\Gamma$.
:::

## The families that cut each other at right angles

::: proposition prop:rax-orthogonal-family (Two families at right angles) {lean="none: G24 writes no Lean"}
Let $\mathcal{F}$ be a coaxal set as in @prop:rax-limit-points (a). Let $\mathcal{F}'$ be the set of the circles with the centre on $\ell$ and the power $-c$ at $K$.

(a) $\mathcal{F}'$ is a coaxal set with the radical axis $m$.

(b) Every circle of $\mathcal{F}'$ is orthogonal to every circle of $\mathcal{F}$.

(c) A circle that is orthogonal to two circles of $\mathcal{F}$ is in $\mathcal{F}'$.
:::

::: proof
(a) With $\ell$ and $m$ exchanged, @eq:rax-power-on-axis says that every point $P$ of $m$ has the power $\lvert PK \rvert^2 - c$ for each circle of $\mathcal{F}'$. Two circles of $\mathcal{F}'$ with one centre have one radius, so the centres are different. So any two circles of $\mathcal{F}'$ have the radical axis $m$.

(b) Let $\Gamma \in \mathcal{F}$ have the centre $Q$ and the radius $\rho$, and let $\Gamma' \in \mathcal{F}'$ have the centre $Q'$ and the radius $\rho'$. Then $\rho^2 = \lvert KQ \rvert^2 - c$ and $\rho'^2 = \lvert KQ' \rvert^2 + c$. As $KQ \perp KQ'$, @thm:pyt-similar gives $\lvert QQ' \rvert^2 = \lvert KQ \rvert^2 + \lvert KQ' \rvert^2 = \rho^2 + \rho'^2$. By @prop:rax-orthogonal, the circles are orthogonal.

(c) Let $\Sigma$, with the centre $S$ and the radius $\sigma$, be orthogonal to $\Gamma_1, \Gamma_2 \in \mathcal{F}$. By @prop:rax-orthogonal, $\operatorname{pow}(S, \Gamma_1) = \sigma^2 = \operatorname{pow}(S, \Gamma_2)$, so $S$ is on $\ell$. By @eq:rax-power-on-axis, $\sigma^2 = \lvert SK \rvert^2 + c$, so $\operatorname{pow}(K, \Sigma) = \lvert KS \rvert^2 - \sigma^2 = -c$.
:::

The constant of $\mathcal{F}'$ is $-c$. So for $c \ne 0$ one of the two sets passes through two points, and these points are the limit points of the other set (@fig:rax-families).

::: figure fig:rax-families {fig=g24-rax-families width=0.6}
The circles through $X$ and $Y$ (solid) and the circles orthogonal to them (dashed). The points $X$ and $Y$ are the limit points of the dashed set.
:::

::: example ex:rax-disjoint-pair (Two circles without a common point)
Let $\Gamma_1$ and $\Gamma_2$ have different centres and no common point. Prove that there are two points $L_1$, $L_2$ such that the circles orthogonal to both $\Gamma_1$ and $\Gamma_2$ are exactly the circles through $L_1$ and $L_2$.
:::

*How the figure leads to the idea.* In @fig:rax-families, take two dashed circles. The circles orthogonal to them are the solid circles.

::: proof
The two circles form a coaxal set with the axis $\ell$, and $c > 0$ because $K$ is outside both circles (@thm:rax-radical-axis (d)). Let $L_1$, $L_2$ be its limit points. By @prop:rax-orthogonal-family (b) and (c), the circles orthogonal to both are the circles of $\mathcal{F}'$. By @prop:rax-limit-points (b) for $\mathcal{F}'$, they pass through $L_1$ and $L_2$. Conversely, a circle $\Sigma$ through $L_1$ and $L_2$ has its centre on the perpendicular bisector $\ell$ of $L_1 L_2$, and $\operatorname{pow}(K, \Sigma) = \overline{KL_1} \cdot \overline{KL_2} = -c$ by @prop:rax-power. So $\Sigma \in \mathcal{F}'$.
:::

::: check chk:rax-coaxal
1. The circles of a coaxal set have the centres $(q, 0)$ and the power $c = 4$ at the origin. What is the radius of the circle with the centre $(5, 0)$? Which limit point is inside it?
2. The circles through $(0, 3)$ and $(0, -3)$ form a coaxal set. What are $\ell$, $m$, $K$ and $c$?
3. For the set of question 2, which circle of $\mathcal{F}'$ has the centre $(0, 4)$?
:::
