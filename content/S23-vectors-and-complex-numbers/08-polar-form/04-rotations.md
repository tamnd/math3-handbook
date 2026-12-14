---
title: Rotations of the plane
---

A rotation of the plane turns each point about a fixed centre through a fixed angle. Distances to the centre stay the same. Rotations about $0$ are multiplications, and rotations about other centres need one more step.

## Turns about the origin

Let $u = \cos\alpha + i\sin\alpha$. Then $|u| = 1$ and $\arg u$ differs from $\alpha$ by a multiple of $2\pi$. By @thm:polar-product, multiplication by $u$ turns each $z$ about $0$ through $\alpha$, and it does not stretch. So the rotation about $0$ through $\alpha$ is
$$ z \mapsto uz, \qquad u = \cos\alpha + i\sin\alpha. $$
Two rotations about $0$ in a row, through $\alpha$ and then through $\beta$, give a rotation through $\alpha + \beta$. In numbers: $(\cos\beta + i\sin\beta)(\cos\alpha + i\sin\alpha) = \cos(\alpha + \beta) + i\sin(\alpha + \beta)$.

::: example ex:polar-rotate-origin
Turn $z = 4 + 2i$ about $0$ through $\pi/3$. With $u = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$,
$$ uz = \left(\tfrac{1}{2} + \tfrac{\sqrt{3}}{2}\,i\right)(4 + 2i) = (2 - \sqrt{3}) + (1 + 2\sqrt{3})i. $$
Check: $|uz|^2 = (2 - \sqrt{3})^2 + (1 + 2\sqrt{3})^2 = 7 - 4\sqrt{3} + 13 + 4\sqrt{3} = 20 = |z|^2$.
:::

## Turns about any centre

To turn about a point $c$, move $c$ to $0$, turn about $0$, and move $0$ back to $c$ (@fig:polar-rotate-about).

::: proposition prop:polar-rotate-about (Rotation about a centre)
The rotation about the point $c$ through the angle $\alpha$ sends $z$ to
$$ z' = c + u(z - c), \qquad u = \cos\alpha + i\sin\alpha. $$ {#eq:polar-rotate-about}
:::

::: proof
The rotation keeps the distance to $c$ and turns the arrow from $c$ to $z$ through $\alpha$. The arrow from $c$ to $z$ is the complex number $z - c$, and the arrow from $c$ to $z'$ is $z' - c$. So $z' - c$ is $z - c$ turned about $0$ through $\alpha$, that is $z' - c = u(z - c)$.
:::

::: lean prop:polar-rotate-about
:::

::: figure fig:polar-rotate-about {fig=s23-polar-rotate-about width=0.95}
The rotation about $c = 3 + 2i$ through $\pi/2$, applied to $z = 5 + 3i$. (a) Move $c$ to $0$: $z - c = 2 + i$. (b) Turn about $0$: $i(z - c) = -1 + 2i$. (c) Move $0$ back to $c$: $z' = c + i(z - c) = 2 + 4i$.
:::

::: example ex:polar-rotate
Turn $z = 5 + 3i$ about $c = 3 + 2i$ through $\pi/2$. Here $u = i$, $z - c = 2 + i$ and $i(2 + i) = -1 + 2i$. So $z' = 3 + 2i + (-1 + 2i) = 2 + 4i$. Check: $|z' - c| = |-1 + 2i| = \sqrt{5} = |z - c|$.
:::

The half turn about $c$, with $u = -1$, sends $z$ to $c - (z - c) = 2c - z$. It is the reflection in the point $c$, and $c$ is the midpoint of $z$ and $2c - z$.

## Squares and equilateral triangles

Rotations give the corners of regular figures quickly.

::: example ex:polar-equilateral
Let $a = 1 + i$ and $b = 4 + 2i$. Find the third corner $c$ of an equilateral triangle on the side $ab$.

The side from $a$ to $c$ is the side from $a$ to $b$ turned about $a$ through $\pi/3$. With $u = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$ and $b - a = 3 + i$,
$$ c = a + u(b - a) = 1 + i + \left(\tfrac{3 - \sqrt{3}}{2} + \tfrac{1 + 3\sqrt{3}}{2}\,i\right) = \frac{5 - \sqrt{3}}{2} + \frac{3 + 3\sqrt{3}}{2}\,i. $$
The turn through $-\pi/3$ gives the second triangle, on the other side of $ab$: $c' = a + \overline{u}(b - a)$ (@fig:polar-equilateral).
:::

::: figure fig:polar-equilateral {fig=s23-polar-equilateral width=0.5}
The two equilateral triangles on the side from $a = 1 + i$ to $b = 4 + 2i$. The third corner is $c = a + u(b - a)$ or $c' = a + \overline{u}(b - a)$, with $u = \cos\frac{\pi}{3} + i\sin\frac{\pi}{3}$.
:::

For a square on the side $ab$, turn through $\pi/2$ instead. The corner next to $b$ is $b + i(b - a)$, and the corner next to $a$ is $a + i(b - a)$. @exr:polar-square asks for both squares.

In Chapter 3 we tested right angles with the dot product. Here a right angle is a factor $i$: for points $p$ and $q$ other than $c$, the angle $pcq$ is a right angle exactly when $q - c = t\,i\,(p - c)$ for a real number $t \ne 0$. In Chapter 10, the corners of a regular polygon with centre $0$ are the powers of one number of modulus $1$.

::: check chk:polar-rotations
1. Turn $3$ about $0$ through $\pi/3$.
2. Turn $2 + i$ about $1$ through $\pi$.
3. The segment from $0$ to $2$ is a side of a square above the real axis. Find its other two corners.
:::
