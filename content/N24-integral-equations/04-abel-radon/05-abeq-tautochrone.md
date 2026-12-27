---
title: The cycloid
---

We return to the bead. A *slide* is given by an absolutely continuous function $x$ on $[0, H]$. The point of the slide at the height $y$ is $(x(y), y)$. The length up to the height $y$ and the time of descent are
$$ S(y) = \int_0^y \sqrt{1 + x'(\eta)^2} \, d\eta , \qquad T(h) = \int_0^h \frac{S'(y)}{\sqrt{2g(h - y)}} \, dy . $$ {#eq:abeq-slide-time}
So $S$ is absolutely continuous, $S(0) = 0$, and $S' = \sqrt{1 + x'^2} \ge 1$ almost everywhere. By @thm:abeq-inversion with $\alpha = \frac12$ and $f = \sqrt{2g} \, T$, the function $T$ determines $S'$ almost everywhere. Conversely, a function $T$ is the time of a slide for almost every height exactly when @eq:abeq-descent has a solution $S' \in L^1$ with $S' \ge 1$. Then one can take $x' = \sqrt{S'^2 - 1}$.

::: example ex:abeq-straight (The time is a multiple of the root of the height)
Let $T(h) = c \sqrt h$. Then $f(t) = c \sqrt{2g} \, \sqrt t$, and by @ex:abeq-powers the solution is the constant $S' = c \sqrt{\frac g2}$. So $x'$ has a constant size, and a slide with a continuous $x'$ is a straight line. Its angle $\vartheta$ with the ground has $\frac{1}{\sin \vartheta} = c \sqrt{\frac g2}$. This needs $c \ge \sqrt{2/g}$, and for $c = \sqrt{2/g}$ the bead falls straight down.

For $g = 9.81$ the smallest $c$ is $0.4515$. For $c = 0.8$ we get $S' = 1.7718$ and $\vartheta = 34.4^\circ$.
:::

::: definition def:abeq-tautochrone (Tautochrone) {lean="none: Mathlib has no curve of this kind"}
A slide on $[0, H]$ is a **tautochrone** if $T(h)$ is the same number for all $h \in (0, H]$.
:::

The word is Greek and means "the same time".

::: theorem thm:abeq-tautochrone (The tautochrone is a cycloid) {lean="none: Mathlib has no Abel equation"}
Let $x$ be a slide on $[0, H]$ and let $T_0 > 0$. Put $R = \frac{g T_0^2}{\pi^2}$, so that $T_0 = \pi \sqrt{\frac Rg}$.

1. We have $T(h) = T_0$ for all $h \in (0, H]$ if and only if
$$ S(y)^2 = \frac{8 g T_0^2}{\pi^2} \, y = 8Ry \qquad \text{for } 0 \le y \le H . $$ {#eq:abeq-tautochrone-length}
In this case $H \le 2R$, and $x'(y)^2 = \frac{2R - y}{y}$ for almost every $y$.
2. If, in addition, $x'$ is continuous on $(0, H]$, then the slide is an arc of the cycloid
$$ x = \pm R (\varphi + \sin \varphi) + x(0) , \qquad y = R (1 - \cos \varphi) , \qquad 0 \le \varphi \le \varphi_H \le \pi . $$ {#eq:abeq-cycloid}
Conversely, each such arc is a tautochrone with the time $\pi \sqrt{\frac Rg}$.
:::

::: proof
*Part 1.* Let $T(h) = T_0$ for all $h \in (0, H]$. Then $f = \sqrt{2g} \, T_0$ is constant, and @eq:abeq-smooth-data gives $S'(y) = \frac{\sqrt{2g} \, T_0}{\pi \sqrt y}$ for almost every $y$. Integrate and square to get @eq:abeq-tautochrone-length. Conversely, @eq:abeq-tautochrone-length gives $S'(y) = \sqrt{\frac{2R}{y}}$ for $y > 0$, and for every $h \in (0, H]$
$$ T(h) = \sqrt{\frac Rg} \int_0^h \frac{dy}{\sqrt{y (h - y)}} = \sqrt{\frac Rg} \; B \big( \tfrac12, \tfrac12 \big) = \pi \sqrt{\frac Rg} = T_0 . $$
From $1 + x'^2 = S'^2 = \frac{2R}{y}$ we get $x'^2 = \frac{2R - y}{y}$ almost everywhere. This is not negative, so $H \le 2R$.

*Part 2.* The function $x'$ is continuous on $(0, H]$ and not 0 for $y < 2R$. So it has one sign there, say $+$. For $0 < \varphi \le \varphi_H$ put $y = R(1 - \cos \varphi)$, where $\varphi_H \in (0, \pi]$ belongs to $y = H$. Then
$$ \frac{dx}{d\varphi} = \sqrt{\frac{2R - y}{y}} \; \frac{dy}{d\varphi} = \sqrt{\frac{1 + \cos \varphi}{1 - \cos \varphi}} \; R \sin \varphi = R (1 + \cos \varphi) , $$
since $\sin \varphi = \sqrt{(1 - \cos \varphi)(1 + \cos \varphi)}$. This gives $x = R(\varphi + \sin \varphi) + x(0)$. Conversely, on such an arc $x'(y)^2 = \frac{2R - y}{y}$, so $S'(y) = \sqrt{2R/y}$ and $S(y)^2 = 8Ry$. Now use part 1.
:::

The cycloid is drawn by a point of a circle with the radius $R$ that rolls under the line $y = 2R$. At $y = 2R$ the arc has a vertical tangent, and the way from there to the ground has the length $S(2R) = 4R$. For $R = 1$ meter the time is $1.0030$ seconds from each height. If the time shall be 1 second, then $R = \frac{g}{\pi^2} = 0.9940$ meters, and the slide can be at most $1.988$ meters high.

There is a reason in mechanics for the equal times. Let $s(t)$ be the length that is still before the bead at the time $t$. On the cycloid its height is $y = \frac{s^2}{8R}$ by @eq:abeq-tautochrone-length, so the energy law is
$$ \frac12 \Big( \frac{ds}{dt} \Big)^2 + \frac{g}{8R} \, s^2 = gh . $$
The force along the wire gives $s'' = -\frac{g}{4R} \, s$. This is the equation of a mass on a spring, and the bead starts at rest at $s(0) = S(h)$. So the bead moves like $s(t) = S(h) \cos \frac{\pi t}{2T_0}$, and the period of a spring does not depend on the amplitude. The height is $y(t) = h \cos^2 \frac{\pi t}{2T_0}$, and @fig:abeq-cycloid at the start of the chapter shows it for three beads.

::: pitfall pit:abeq-folded (The time does not see the direction)
Without the continuity of $x'$ the cycloid is not the only answer. The integral @eq:abeq-slide-time contains $x'^2$ only. So we may reflect the part of the slide above any height, and we may do this at many heights. The bead then goes to and fro, and it needs the same time. What $T$ determines is the length $S(y)$, not the curve.
:::

::: check chk:abeq-tautochrone
1. How must $R$ change if the time $T_0$ shall be twice as long?
2. Is there a slide on $[0, H]$ with $T(h) = ch$ and $c > 0$?
3. After which part of the time $T_0$ has a bead on the cycloid covered half of its way?
:::
