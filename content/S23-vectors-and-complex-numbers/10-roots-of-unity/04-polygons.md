---
title: Regular polygons
---

The roots of unity give regular polygons with centre $0$ and one vertex at $1$. A regular polygon in a drawing can have its centre anywhere and can be turned in any way. Complex numbers handle this case with one subtraction and one multiplication.

## A polygon from its centre and one vertex

Let a regular polygon with $n$ sides have the centre $c$ and the vertex $v$. Move the plane by $-c$, so that the centre goes to $0$ and the vertex goes to $v - c$. Now the vertices are the $n$-th roots of $(v - c)^n$, and by @thm:uni-nth-roots they are $(v - c)\,\omega^k$. Move back by $c$. The vertices of the polygon, in counterclockwise order, are
$$ c + (v - c)\,\omega^k, \qquad k = 0, 1, \dots, n - 1. $$ {#eq:uni-polygon}

::: example ex:uni-square-centre
A square has the centre $c = 1 + i$ and the vertex $3 + i$. Find its other vertices.

Here $n = 4$, $\omega = i$ and $v - c = 2$. By @eq:uni-polygon the vertices are $1 + i + 2i^k$:
$$ 3 + i, \qquad 1 + 3i, \qquad -1 + i, \qquad 1 - i. $$
Each arrow from the centre to a vertex is the arrow before it turned by $90^\circ$, that is multiplied by $i$ (@fig:unity-square-centre).
:::

::: figure fig:unity-square-centre {fig=s23-unity-square-centre width=0.5}
The square with the centre $c = 1 + i$ and the vertex $3 + i$. The arrow from $c$ to the next vertex is the arrow from $c$ to $3 + i$ multiplied by $i$.
:::

## Sides that turn

Walk around a regular polygon with $n$ sides counterclockwise. At each vertex you turn left by the same angle, and after $n$ turns you face the first direction again. So each turn is $\frac{2\pi}{n}$, and each side, as an arrow, is the side before it multiplied by $\omega$. For vertices $a_0, a_1, \dots, a_{n - 1}$ in counterclockwise order,
$$ a_{k + 1} - a_k = \omega\,(a_k - a_{k - 1}). $$
For a triangle this rule gives a test with one equation.

::: proposition prop:uni-equilateral (Equilateral triangles)
Let $a$ and $b$ be different complex numbers, let $c$ be a complex number, and let $\omega = \cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}$. The triangle with the vertices $a$, $b$, $c$ in counterclockwise order is equilateral exactly when
$$ a + \omega b + \omega^2 c = 0. $$ {#eq:uni-equilateral}
:::

::: proof
First we show that the triangle is equilateral and counterclockwise exactly when $c - b = \omega\,(b - a)$. If the triangle is equilateral and counterclockwise, then at $b$ the walk from $a$ turns left (@fig:unity-equilateral) by $\frac{2\pi}{3}$, and the sides have equal lengths. So $c - b$ is $b - a$ turned by $\frac{2\pi}{3}$, that is $\omega\,(b - a)$. Conversely, let $c - b = \omega\,(b - a)$. Then $|c - b| = |b - a|$, and the walk turns left at $b$. By @thm:uni-sum-zero, $1 + \omega = -\omega^2$, so
$$ a - c = -(b - a) - (c - b) = -(1 + \omega)(b - a) = \omega^2\,(b - a), $$
and $|a - c| = |b - a|$ too. So all three sides are equal.

Second, $c - b = \omega\,(b - a)$ is the same as $\omega a - (1 + \omega)\,b + c = 0$, that is $\omega a + \omega^2 b + c = 0$. Multiply by $\omega^2 \ne 0$ and use $\omega^3 = 1$ and $\omega^4 = \omega$: this is $a + \omega b + \omega^2 c = 0$.
:::

::: lean prop:uni-equilateral
:::

::: figure fig:unity-equilateral {fig=s23-unity-equilateral width=0.55}
An equilateral triangle $a$, $b$, $c$ in counterclockwise order. At each vertex the walk turns left by $\frac{2\pi}{3}$, so each side is the side before it multiplied by $\omega$.
:::

::: example ex:uni-third-vertex
Find the point $c$ such that $0$, $2$, $c$ is an equilateral triangle in counterclockwise order.

By the proof of @prop:uni-equilateral, $c = b + \omega\,(b - a)$ with $a = 0$ and $b = 2$. So
$$ c = 2 + 2\omega = 2 + 2\left(-\frac{1}{2} + \frac{\sqrt{3}}{2}\,i\right) = 1 + \sqrt{3}\,i. $$
The height of an equilateral triangle with side $2$ is $\sqrt{3}$, which agrees.
:::

::: pitfall pit:uni-orientation (Two triangles on one side)
Two equilateral triangles have the side from $a$ to $b$: one on each side of the line $ab$. The formula $c = b + \omega\,(b - a)$ gives the one on the left of the arrow from $a$ to $b$, with $a$, $b$, $c$ counterclockwise. The other one is $c' = b + \overline{\omega}\,(b - a)$. A test with @eq:uni-equilateral must take the vertices counterclockwise; in the other order, use $a + \omega c + \omega^2 b = 0$.
:::

## The regular pentagon

The value of $\cos 72^\circ$ from @eq:uni-cos72 gives the side of the regular pentagon in the unit circle.

::: example ex:uni-pentagon-side
Let $\omega = \cos 72^\circ + i\sin 72^\circ$, and let $s = |1 - \omega|$ be the side of the regular pentagon of the fifth roots of unity. Then
$$ s^2 = (1 - \omega)(1 - \overline{\omega}) = 1 - (\omega + \overline{\omega}) + \omega\overline{\omega} = 2 - 2\cos 72^\circ = 2 - \frac{\sqrt{5} - 1}{2} = \frac{5 - \sqrt{5}}{2}. $$
So $s = \sqrt{\frac{5 - \sqrt{5}}{2}} \approx 1.176$ (@fig:unity-pentagon).
:::

::: figure fig:unity-pentagon {fig=s23-unity-pentagon width=0.5}
The regular pentagon of the fifth roots of unity. The foot of the perpendicular from $\omega$ to the real axis is at $\cos 72^\circ = \frac{\sqrt{5} - 1}{4}$, and the side is $s = \sqrt{(5 - \sqrt{5})/2}$.
:::

::: remark rem:uni-construct (Ruler and compass)
The number $\frac{\sqrt{5} - 1}{4}$ comes from whole numbers by the four operations and one square root. Lengths of this kind can be drawn with a ruler and a compass. So the regular pentagon can be drawn with these tools: mark $\cos 72^\circ$ on the real axis, and go up to the unit circle. As a student, before 1798, Gauss found that $\cos\frac{2\pi}{17}$ also needs only square roots, so the regular polygon with 17 sides can be drawn too [@oconnor1996b]. For other numbers of sides, such as 7, it cannot be done [@stillwell2010]. The proof of this needs the algebra of a later volume.
:::

::: check chk:uni-polygons
1. A square has the centre $0$ and the vertex $1 + 2i$. Find its other vertices.
2. Use @eq:uni-equilateral to test whether $0$, $2$, $1 + \sqrt{3}\,i$ is an equilateral triangle.
3. An equilateral triangle has the centre $0$ and the vertex $2i$. Find its other vertices.
:::
