---
title: Two circles
---

Any two circles have the same shape. So a homothety should take one to the other, and we ask where its centre lies. In this section $\omega_1$ and $\omega_2$ are circles with the centres $O_1$, $O_2$ and the radii $r_1$, $r_2$, and $d = \lvert O_1 O_2 \rvert$.

## The two centres

By @prop:hmt-image (c), a homothety with the centre $O$ and the factor $k$ takes $\omega_1$ to the circle with the centre $O + k(O_1 - O)$ and the radius $\lvert k \rvert r_1$. This circle is $\omega_2$ exactly when $\lvert k \rvert = r_2 / r_1$ and $O + k(O_1 - O) = O_2$. So there are two candidates for $k$, one positive and one negative.

::: definition def:hmt-centre-similitude (Centres of similitude) {lean="none: G24 writes no Lean; Mathlib has no centres of similitude"}
Let $\omega_1$ and $\omega_2$ be different circles. The centre of a homothety with a positive factor that takes $\omega_1$ to $\omega_2$ is an **outer centre of similitude** of the two circles. The centre of such a homothety with a negative factor is an **inner centre of similitude**. Together they are the **centres of similitude** of $\omega_1$ and $\omega_2$.
:::

The homothety with the same centre and the factor $1/k$ takes $\omega_2$ back to $\omega_1$, and $1/k$ has the sign of $k$. So the definition does not depend on the order of the two circles.

::: proposition prop:hmt-two-circles (The centres of similitude) {lean="none: G24 writes no Lean; the proof solves one linear equation"}
Let $\omega_1$ and $\omega_2$ be different circles.

(a) They have exactly one inner centre of similitude
$$ I = \frac{r_2\,O_1 + r_1\,O_2}{r_1 + r_2} , $$
and the factor of its homothety is $-r_2/r_1$.

(b) If $r_1 \ne r_2$, they have exactly one outer centre of similitude
$$ E = \frac{r_1\,O_2 - r_2\,O_1}{r_1 - r_2} , $$
and the factor of its homothety is $r_2/r_1$. If $r_1 = r_2$, they have no outer centre of similitude.

(c) If $O_1 \ne O_2$, then $I$ and $E$ lie on the line $O_1 O_2$, and
$$ \frac{\overline{O_1 I}}{\overline{I O_2}} = \frac{r_1}{r_2} , \qquad \frac{\overline{O_1 E}}{\overline{E O_2}} = -\frac{r_1}{r_2} . $$
If $O_1 = O_2$, then $I = E = O_1$.
:::

::: proof
(a), (b) The condition on $O$ reads $(1 - k)\,O = O_2 - k O_1$. For $k = -r_2/r_1$ and for $k = r_2/r_1 \ne 1$, it has exactly one solution, and multiplying by $r_1$ gives $I$ and $E$. If $r_1 = r_2$ and $k = 1$, it says $O_1 = O_2$, and then the circles are equal, which is excluded.

(c) Use the ruler $x$ with $X = O_1 + x(X)\,u$ on the line $O_1 O_2$, where $u = (O_2 - O_1)/d$ (@def:rax-directed-length). The formulas give $I - O_1 = r_1 d\,u/(r_1 + r_2)$, $O_2 - I = r_2 d\,u/(r_1 + r_2)$, $E - O_1 = r_1 d\,u/(r_1 - r_2)$ and $O_2 - E = -r_2 d\,u/(r_1 - r_2)$. If $O_1 = O_2$, both formulas give $O_1$.
:::

So $I$ divides $O_1 O_2$ inside in the ratio $r_1 : r_2$, and $E$ divides it outside in the same ratio. Two different circles with equal radii have only the inner centre, the midpoint of $O_1 O_2$.

## Common tangents

A line $t$ is a *common tangent* of $\omega_1$ and $\omega_2$ when it touches both. Its distance from $O_i$ is $r_i > 0$ (@prop:cir-line-distance), so neither centre is on $t$.

::: proposition prop:hmt-common-tangents (Common tangents and the centres) {lean="none: G24 writes no Lean; the proof uses the signed distance to a line"}
Let $\omega_1$ and $\omega_2$ have different centres.

(a) A common tangent with $O_1$ and $O_2$ on opposite sides passes through $I$.

(b) A common tangent with $O_1$ and $O_2$ on the same side passes through $E$ if $r_1 \ne r_2$, and is parallel to $O_1 O_2$ if $r_1 = r_2$.

(c) Each line through $I$ that touches $\omega_1$ also touches $\omega_2$. The same holds for $E$ when $r_1 \ne r_2$.
:::

::: proof
Write the line $t$ as the set of points with $g(X) = 0$, where $g(X) = n \cdot X - c$ and $n$ is a unit vector perpendicular to $t$. Then $\lvert g(X) \rvert$ is the distance from $X$ to $t$, and the sign of $g(X)$ tells the side of $t$. For weights $a + b = 1$ we have $g(aX + bY) = a\,g(X) + b\,g(Y)$.

(a) Here $g(O_1) = \varepsilon r_1$ and $g(O_2) = -\varepsilon r_2$ with $\varepsilon = \pm 1$. The weights of $I$ give $g(I) = \varepsilon (r_2 r_1 - r_1 r_2)/(r_1 + r_2) = 0$.

(b) Here $g(O_1) = \varepsilon r_1$ and $g(O_2) = \varepsilon r_2$. If $r_1 \ne r_2$, the weights of $E$ give $g(E) = 0$. If $r_1 = r_2$, then $n \cdot (O_2 - O_1) = 0$, so $t$ is parallel to $O_1 O_2$.

(c) Let $h$ be the homothety of @prop:hmt-two-circles with the centre $I$ or $E$. A line $t$ through the centre touches $\omega_1$ at exactly one point $P$. By @prop:hmt-image (b), $h$ takes $t$ to $t$, so $t$ meets $\omega_2 = h(\omega_1)$ exactly at $h(P)$.
:::

A line through a point $Q$ at the angle $\varphi \le 90^\circ$ to $QO_1$ is at the distance $\lvert QO_1 \rvert \sin\varphi$ from $O_1$. So by (c) and @prop:cir-line-distance, common tangents through $I$ exist exactly when $\lvert O_1 I \rvert \ge r_1$. As $\lvert O_1 I \rvert = r_1 d/(r_1 + r_2)$, this means $d \ge r_1 + r_2$. In the same way, for $r_1 \ne r_2$ common tangents through $E$ exist exactly when $d \ge \lvert r_1 - r_2 \rvert$. @fig:hmt-two-circles shows two circles with four common tangents.

::: figure fig:hmt-two-circles {fig=g24-hmt-two-circles width=0.8}
Two circles with no common point. The two outer common tangents meet at the outer centre of similitude $E$, and the two inner common tangents meet at the inner centre $I$. Both centres are on the line $O_1 O_2$.
:::

## Circles that touch

Chapter 3 says that two circles *touch* when they have exactly one common point.

::: proposition prop:hmt-tangent-circles (Touching circles) {lean="none: G24 writes no Lean; the proof is a computation on the line of the centres"}
Let $\omega_1$ and $\omega_2$ have different centres and touch at $T$. Then either $d = r_1 + r_2$ and $T = I$, or $d = \lvert r_1 - r_2 \rvert$ and $T = E$.
:::

::: proof
By @thm:rax-radical-axis (c), $T$ is on the line $O_1 O_2$. Put $u = (O_2 - O_1)/d$, so $T = O_1 + s u$ with $\lvert s \rvert = r_1$, and $\lvert s - d \rvert = \lvert TO_2 \rvert = r_2$. If $s = r_1$ and $d - r_1 = r_2$, then $T = O_1 + r_1 (O_2 - O_1)/(r_1 + r_2) = I$. If $s = r_1$ and $r_1 - d = r_2$, or if $s = -r_1$ and $r_1 + d = r_2$, then $d = \lvert r_1 - r_2 \rvert$, and in both cases $T = O_1 + r_1 (O_2 - O_1)/(r_1 - r_2) = E$.
:::

In the first case the circles touch *from outside*. In the second case the smaller circle touches the larger one *from inside*. So the point of contact is a centre of similitude, and a homothety with the centre $T$ takes one circle to the other. This answers the opening question.

::: proposition prop:hmt-arc-midpoint (The chord of a touching circle) {lean="none: G24 writes no Lean; the proof uses one homothety"}
Let a circle $\omega$ touch a circle $\Gamma$ from inside at $T$, and let a chord $AB$ of $\Gamma$ touch $\omega$ at $P$. Then the line $TP$ meets $\Gamma$ again at the midpoint $M$ of the arc $AB$ that does not contain $T$. So $\lvert MA \rvert = \lvert MB \rvert$, and $M$ and $T$ are on opposite sides of $AB$.
:::

::: proof
Let $O$, $R$ and $r < R$ be the centre of $\Gamma$ and the radii. If $T$ were on the line $AB$, it would be $A$ or $B$ (@cor:cir-line-twice), so a common point of $\omega$ and $AB$, and $T = P$. Then $AB$ would be the common tangent at $T$ (@thm:rax-radical-axis (c)), which meets $\Gamma$ only at $T$. So $T$ is not on $AB$, and $P \ne T$.

By @prop:hmt-tangent-circles, $T$ is the outer centre of $\omega$ and $\Gamma$, so the homothety $h$ with the centre $T$ and the factor $k = R/r > 1$ takes $\omega$ to $\Gamma$. The point $h(P) \ne T$ is on $\Gamma$ and on the line $TP$, so $h(P) = M$. The line $AB$ meets $\omega$ only at $P$, so its image $m$ meets $\Gamma$ only at $M$: it is the tangent at $M$. By @prop:hmt-image (b), $m$ is parallel to $AB$, as a tangent cannot contain a chord. So $OM \perp AB$ (@thm:cir-tangent-radius), and the line $OM$ is the perpendicular bisector of $AB$ (@thm:cir-chord-perp). So $\lvert MA \rvert = \lvert MB \rvert$.

Let $g$ be the signed distance to $AB$, as in the proof of @prop:hmt-common-tangents. Then $g(P) = 0$ and $M = (1 - k)T + kP$, so $g(M) = (1 - k)\,g(T)$. As $k > 1$ and $g(T) \ne 0$, the points $M$ and $T$ are on opposite sides of $AB$. This is the point of $\Gamma$ that Chapter 2 calls the midpoint of the arc $AB$ that does not contain $T$ (@thm:cyq-arc-midpoint).
:::

## Three circles

::: theorem thm:hmt-monge (Monge's theorem) {lean="none: G24 writes no Lean; the proof uses Menelaus's theorem"}
Let $\omega_1$, $\omega_2$, $\omega_3$ be circles, and write $E_{ij}$ and $I_{ij}$ for the centres of similitude of $\omega_i$ and $\omega_j$.

(a) If the three radii are different, then $E_{12}$, $E_{23}$ and $E_{31}$ lie on one line.

(b) If $\omega_1 \ne \omega_2$, $\omega_2 \ne \omega_3$ and $r_1 \ne r_3$, then $I_{12}$, $I_{23}$ and $E_{31}$ lie on one line.
:::

::: proof
First let the centres be the vertices of a triangle. By @prop:hmt-two-circles (c), each point is on a side line, and it is not a vertex: $E_{12} - O_1 = r_1 (O_2 - O_1)/(r_1 - r_2) \ne 0$, and so on. In (a), the product of the three ratios is
$$ \Big(-\frac{r_1}{r_2}\Big)\Big(-\frac{r_2}{r_3}\Big)\Big(-\frac{r_3}{r_1}\Big) = -1 . $$
In (b) it is $(r_1/r_2)(r_2/r_3)(-r_3/r_1) = -1$. In both cases @thm:cev-menelaus (a) for the triangle $O_1 O_2 O_3$ gives one line.

Now let the centres lie on one line $m$. Each of the three points has the form $aO_i + bO_j$ with $a + b = 1$, so it lies on $m$ by @lem:dan-direction (a). If all three centres are equal, the three points are this centre.
:::

In (b), two inner centres and one outer centre lie on a line. If the centres form a triangle, the three inner centres never lie on one line, since the product of their ratios is $+1$. @fig:hmt-monge shows (a), and @exr:hmt-monge-again gives a proof by @prop:hmt-composition.

::: figure fig:hmt-monge {fig=g24-hmt-monge width=0.75}
Three circles with different radii. For each pair, the two outer common tangents meet at the outer centre of similitude. The three points lie on one dashed line.
:::

::: check chk:hmt-two-circles
1. Find $E$ and $I$ for the circles with the centres $(0, 0)$, $(6, 0)$ and the radii $1$, $2$.
2. Do the circles with $d = 5$, $r_1 = 4$, $r_2 = 2$ have common tangents through $I$? Through $E$?
3. Two circles touch from outside. Explain why the common tangent at the point of contact passes through $I$.
:::
