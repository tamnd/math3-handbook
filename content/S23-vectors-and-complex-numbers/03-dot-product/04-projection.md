---
title: Projection
---

At noon the sun stands high, and a stick that leans over flat ground throws a shadow straight below it. The shadow is the part of the stick along the ground. In the same way, each vector $\mathbf{u}$ has a part along a given vector $\mathbf{v}$: drop a perpendicular from the end of $\mathbf{u}$ to the line of $\mathbf{v}$ (@fig:dot-projection).

::: figure fig:dot-projection {fig=s23-dot-projection width=0.95}
The projection in three steps. (a) The vectors $\mathbf{u} = (2, 4)$ and $\mathbf{v} = (3, 1)$ from $O$. (b) Drop the perpendicular from the end of $\mathbf{u}$ to the line of $\mathbf{v}$. (c) The projection $\mathbf{p} = (3, 1)$ lies along $\mathbf{v}$, and $\mathbf{u} - \mathbf{p} = (-1, 3)$ is at a right angle to $\mathbf{v}$.
:::

We look for the part $\mathbf{p}$ of $\mathbf{u}$ along $\mathbf{v}$. It must be a multiple $\mathbf{p} = t\mathbf{v}$, and the rest $\mathbf{u} - \mathbf{p}$ must be perpendicular to $\mathbf{v}$. So $(\mathbf{u} - t\mathbf{v}) \cdot \mathbf{v} = 0$, that is $\mathbf{u} \cdot \mathbf{v} - t\,\mathbf{v} \cdot \mathbf{v} = 0$. This gives $t$.

::: definition def:dot-projection (Projection)
Let $\mathbf{v} \ne \mathbf{0}$. The **projection** of $\mathbf{u}$ onto $\mathbf{v}$ is the vector
$$ \operatorname{proj}_{\mathbf{v}} \mathbf{u} = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\,\mathbf{v}. $$ {#eq:dot-projection}
:::

::: lean def:dot-projection
:::

The fraction is a number, a dot product divided by a dot product, and it multiplies the vector $\mathbf{v}$. So the projection is a vector along $\mathbf{v}$.

::: theorem thm:dot-projection (Splitting a vector along a direction)
Let $\mathbf{v} \ne \mathbf{0}$ and let $\mathbf{u}$ be a vector. Then $\mathbf{p} = \operatorname{proj}_{\mathbf{v}} \mathbf{u}$ is a multiple of $\mathbf{v}$, and $\mathbf{u} - \mathbf{p}$ is perpendicular to $\mathbf{v}$. It is the only such vector: if $\mathbf{u} = t\mathbf{v} + \mathbf{q}$ with $\mathbf{q} \cdot \mathbf{v} = 0$, then $t\mathbf{v} = \mathbf{p}$.
:::

::: proof
The vector $\mathbf{p}$ is a multiple of $\mathbf{v}$ by @eq:dot-projection. By the rules of @prop:dot-rules,
$$ (\mathbf{u} - \mathbf{p}) \cdot \mathbf{v} = \mathbf{u} \cdot \mathbf{v} - \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\,(\mathbf{v} \cdot \mathbf{v}) = 0. $$
For the second statement, take the dot product of $\mathbf{u} = t\mathbf{v} + \mathbf{q}$ with $\mathbf{v}$: $\mathbf{u} \cdot \mathbf{v} = t\,\mathbf{v} \cdot \mathbf{v} + 0$. So $t = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}$, and $t\mathbf{v} = \mathbf{p}$.
:::

::: lean thm:dot-projection
:::

::: example ex:dot-projection
Let $\mathbf{u} = (2, 4)$ and $\mathbf{v} = (3, 1)$, as in @fig:dot-projection. Then $\mathbf{u} \cdot \mathbf{v} = 10$ and $\mathbf{v} \cdot \mathbf{v} = 10$, so $\operatorname{proj}_{\mathbf{v}} \mathbf{u} = \mathbf{v} = (3, 1)$. The rest is $\mathbf{u} - \mathbf{p} = (-1, 3)$, and indeed $(-1, 3) \cdot (3, 1) = 0$.
:::

## The dot product as a projection

When $\mathbf{v}$ is a [[unit-vector>|unit vector]], $\mathbf{v} \cdot \mathbf{v} = 1$ and the formula is shorter: $\operatorname{proj}_{\mathbf{v}} \mathbf{u} = (\mathbf{u} \cdot \mathbf{v})\,\mathbf{v}$. Then the number $\mathbf{u} \cdot \mathbf{v}$ is the signed length of the shadow of $\mathbf{u}$ on the line of $\mathbf{v}$. It is positive when the shadow points the way of $\mathbf{v}$ and negative when it points the other way (@fig:dot-projection-obtuse).

For a vector $\mathbf{v}$ of any length, the same reading gives
$$ \mathbf{u} \cdot \mathbf{v} = \left(\lVert \mathbf{u} \rVert \cos\theta\right) \lVert \mathbf{v} \rVert. $$
The bracket is the signed length of the projection of $\mathbf{u}$ onto $\mathbf{v}$. So the dot product is this signed length times the length of $\mathbf{v}$. This is the picture to keep in mind: the dot product measures how far one vector goes along the other.

::: figure fig:dot-projection-obtuse {fig=s23-dot-projection-obtuse width=0.6}
When the angle is obtuse, the projection points against $\mathbf{v}$. Here $\mathbf{u} = (-3, 2)$, $\mathbf{v} = (3, 1)$, $\mathbf{u} \cdot \mathbf{v} = -7$, and $\operatorname{proj}_{\mathbf{v}} \mathbf{u} = -0.7\,\mathbf{v} = (-2.1, -0.7)$.
:::

This also explains @fig:dot-no-cancel. All vectors with the same projection onto $\mathbf{u}$ have the same dot product with $\mathbf{u}$. Their arrows from $O$ end on one line at a right angle to $\mathbf{u}$.

::: example ex:dot-ramp
A box of weight 50 N stands on a ramp that rises at $30^\circ$. How hard does gravity pull it down the ramp, and how hard does it press on the ramp?

Take $\mathbf{e}_1$ along the ground and $\mathbf{e}_2$ upward. Gravity is $\mathbf{g} = (0, -50)$, and the unit vector up the ramp is $\mathbf{s} = (\cos 30^\circ, \sin 30^\circ)$. Then $\mathbf{g} \cdot \mathbf{s} = -50 \sin 30^\circ = -25$, so
$$ \operatorname{proj}_{\mathbf{s}} \mathbf{g} = -25\,\mathbf{s}. $$
Gravity pulls the box down the ramp with 25 N. The rest, $\mathbf{g} + 25\,\mathbf{s}$, is at a right angle to the ramp. By Pythagoras its size is $\sqrt{50^2 - 25^2} \approx 43.3$ N, and with this force the box presses on the ramp (@fig:dot-ramp).
:::

::: figure fig:dot-ramp {fig=s23-dot-ramp width=0.6}
Gravity $\mathbf{g}$ on a box on a ramp at $30^\circ$, split into the projection $-25\,\mathbf{s}$ along the ramp and a part at a right angle to the ramp.
:::

## The nearest point of a line

The rest $\mathbf{u} - \operatorname{proj}_{\mathbf{v}} \mathbf{u}$ gives the distance from a point to a line through the origin. Chapter 4 extends this to all lines.

::: example ex:dot-closest
Find the point of the line through $O$ in the direction $\mathbf{v} = (2, 1)$ that is nearest to $P = (1, 5)$, and the distance from $P$ to the line.

Let $\mathbf{u} = \overrightarrow{OP} = (1, 5)$. Then $\mathbf{u} \cdot \mathbf{v} = 7$ and $\mathbf{v} \cdot \mathbf{v} = 5$, so the projection is $\tfrac{7}{5}(2, 1) = (2.8, 1.4)$. This is the foot $F$ of the perpendicular from $P$ (@fig:dot-closest). The rest is $\overrightarrow{FP} = (1, 5) - (2.8, 1.4) = (-1.8, 3.6)$, and the distance is $\sqrt{1.8^2 + 3.6^2} = \sqrt{16.2} \approx 4.02$.

For each other point $X$ of the line, $\overrightarrow{XP} = \overrightarrow{XF} + \overrightarrow{FP}$, and the two parts are perpendicular. By @eq:dot-square-sum, $XP^2 = XF^2 + FP^2 > FP^2$. So $F$ is the nearest point.
:::

::: figure fig:dot-closest {fig=s23-dot-closest width=0.55}
The foot $F$ of the perpendicular from $P = (1, 5)$ to the line through $O$ in the direction $(2, 1)$. The vector $\overrightarrow{OF}$ is the projection of $\overrightarrow{OP}$, and $F$ is the point of the line nearest to $P$.
:::

::: pitfall pit:dot-projection-divide (Divide by the square of the length)
The projection divides by $\mathbf{v} \cdot \mathbf{v} = \lVert \mathbf{v} \rVert^2$, not by $\lVert \mathbf{v} \rVert$. The short form $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{v}$ is right only for a unit vector $\mathbf{v}$. Test your formula on $\mathbf{u} = \mathbf{v}$: the projection of $\mathbf{v}$ onto itself must be $\mathbf{v}$, and $\frac{\mathbf{v} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\mathbf{v} = \mathbf{v}$ passes the test.
:::

::: check chk:dot-projection
1. Find $\operatorname{proj}_{\mathbf{v}} \mathbf{u}$ for $\mathbf{u} = (4, 2)$ and $\mathbf{v} = (1, 1)$.
2. Find $\operatorname{proj}_{\mathbf{e}_1} (5, -3)$ and $\operatorname{proj}_{\mathbf{e}_2} (5, -3)$.
3. If $\mathbf{u} \cdot \mathbf{v} < 0$, which way does $\operatorname{proj}_{\mathbf{v}} \mathbf{u}$ point?
:::
