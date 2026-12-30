---
title: The conjugate as a reflection, and a first turn
---

## Three images of a number

The conjugate of $z = a + bi$ is $\overline{z} = a - bi$. The point $(a, b)$ goes to the point $(a, -b)$, so $\overline{z}$ is the mirror image of $z$ in the real axis. In the same way $-z = -a - bi$ is the point $(-a, -b)$, the image of $z$ under a half turn about 0. And $-\overline{z} = -a + bi$ is the mirror image of $z$ in the imaginary axis (@fig:plane-reflections).

::: figure fig:plane-reflections {fig=s23-plane-reflections width=0.62}
The number $z = 3 + 2i$ and three images of it. The conjugate $\overline{z}$ is the mirror image in the real axis, $-\overline{z}$ is the mirror image in the imaginary axis, and $-z$ is the image under a half turn about 0. The four points are the corners of a rectangle with centre 0.
:::

The picture explains the rules of the conjugate in Chapter 6. A reflection keeps distances, so $|\overline{z}| = |z|$. The points that stay where they are under the reflection are the points of the mirror: $\overline{z} = z$ exactly when $z$ is real (@prop:cx-conj-rules (d)). In the same way $\overline{z} = -z$ exactly when $z$ is on the imaginary axis. The midpoint of $z$ and $\overline{z}$ is $\frac{z + \overline{z}}{2} = \operatorname{Re} z$, a point of the mirror.

## Conjugate pairs

By @thm:cx-quadratic, a quadratic equation with real coefficients and $D < 0$ has two solutions that are conjugates. In the plane they are mirror images in the real axis. @fig:plane-root-pairs follows the solutions of $z^2 - 2z + c = 0$ as $c$ grows. The sum of the solutions is always 2, so their midpoint is always 1. For $c < 1$ they are $1 \pm \sqrt{1 - c}$ on the real axis, and they move towards each other. For $c = 1$ they meet at 1. For $c > 1$ they are $1 \pm i\sqrt{c - 1}$, and they leave the real axis upward and downward, as a pair of mirror images.

::: figure fig:plane-root-pairs {fig=s23-plane-root-pairs width=0.5}
The two solutions of $z^2 - 2z + c = 0$ for $c = -3, 0, 1, 2, 5, 10$. For $c < 1$ they lie on the real axis; for $c = 1$ they meet at 1; for $c > 1$ they are conjugates on the line $\operatorname{Re} z = 1$. The labels are on the upper solutions; each lower one is its mirror image.
:::

## Multiplication by $i$ is a quarter turn

Multiply $z = a + bi$ by $i$:
$$ iz = ai + bi^2 = -b + ai. $$
The point $(a, b)$ goes to the point $(-b, a)$. In Chapter 3 we saw that the vector $(-b, a)$ is the vector $(a, b)$ turned by $90^\circ$ counterclockwise.

::: proposition prop:plane-i-turn (Multiplication by $i$)
For each complex number $z$, the point $iz$ is the point $z$ turned about 0 by $90^\circ$ counterclockwise. The point $-z$ is $z$ turned by $180^\circ$, and $-iz$ is $z$ turned by $90^\circ$ clockwise.
:::

::: proof
For $z = a + bi$ we have $iz = -b + ai$, the point $(-b, a)$. @sec:angle shows that $(-b, a)$ is $(a, b)$ turned by $90^\circ$ counterclockwise. Then $-z = i(iz)$ is $z$ turned twice by $90^\circ$, that is by $180^\circ$, and $-iz = i(-z)$ is $z$ turned by $270^\circ$ counterclockwise, which is $90^\circ$ clockwise.
:::

::: lean prop:plane-i-turn
:::

Check with @rem:plane-dot: $\overline{z} \cdot iz = i|z|^2$ is purely imaginary, so the arrows of $z$ and $iz$ are perpendicular (@fig:plane-turn (a)), and $|iz| = |i|\,|z| = |z|$.

::: figure fig:plane-turn {fig=s23-plane-turn width=0.85}
(a) The arrow of $iz = -b + ai$ is the arrow of $z = a + bi$ turned by $90^\circ$ about 0. (b) Multiply each point of a shape $H$ by $i$: the shape turns by $90^\circ$. Four quarter turns bring it back, because $i^4 = 1$.
:::

Now the rule $i^2 = -1$ has a picture. Multiplication by $-1$ is a half turn of the plane, and multiplication by $i$ is a quarter turn. Two quarter turns make a half turn (@fig:plane-opening). The mystery of Chapter 6 was a number on the number line whose square is $-1$. There is no such number on the line, but there is one in the plane, one step off the line.

If we multiply each point of a shape by $i$, the whole shape turns by $90^\circ$ about 0 (@fig:plane-turn (b)). A turn about another point $c$ is also easy: the point $z$ goes to $c + i(z - c)$, because $z - c$ is the arrow from $c$ to $z$.

::: example ex:plane-square
The points $A = 1 + i$ and $B = 4 + 2i$ are two neighbouring corners of a square $ABCD$, in counterclockwise order. Find $C$ and $D$.

The arrow from $A$ to $B$ is $B - A = 3 + i$. The arrow from $B$ to $C$ is this arrow turned by $90^\circ$ counterclockwise, that is $i(3 + i) = -1 + 3i$. So
$$ C = B + (-1 + 3i) = 3 + 5i, \qquad D = A + (-1 + 3i) = 4i. $$
Check: $|C - B| = |-1 + 3i| = \sqrt{10} = |B - A|$, and the midpoints of the diagonals are both $\frac{A + C}{2} = 2 + 3i = \frac{B + D}{2}$.
:::

Chapter 8 shows that multiplication by any complex number other than 0 turns and stretches the plane. The angle of the turn is the [[argument>]] of the number, and the stretch is its modulus. This leads to the [[polar-form>]] of a complex number.

::: check chk:plane-reflections
1. Let $z = -2 + 5i$. Give $\overline{z}$, $-z$, $iz$, and the mirror image of $z$ in the imaginary axis.
2. Multiply the corners $0$, $1$, $1 + i$ and $i$ of a square by $i$. Draw the square and its image.
3. Which point do you get when you turn $5$ by $90^\circ$ counterclockwise about $2$?
:::
