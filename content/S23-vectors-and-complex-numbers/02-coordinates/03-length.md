---
title: Length and distance
---

The [[length>]] $\lVert \mathbf{v} \rVert$ of a vector is the length of each of its arrows (Chapter 1). With components, Pythagoras' theorem computes it.

::: proposition prop:coord-length (Length in components)
Let $\mathbf{v} = (a, b)$. Then
$$ \lVert \mathbf{v} \rVert = \sqrt{a^2 + b^2}. $$ {#eq:coord-length}
:::

::: proof
Draw the arrow of $\mathbf{v}$ from $O$ to the point $V = (a, b)$, and let $V_1 = (a, 0)$. If $a$ and $b$ are not 0, then $O V_1 V$ is a triangle with a right angle at $V_1$ (@fig:coord-length). Its legs have lengths $|a|$ and $|b|$, and its hypotenuse is the arrow. By Pythagoras' theorem $\lVert \mathbf{v} \rVert^2 = |a|^2 + |b|^2 = a^2 + b^2$. If $a = 0$ or $b = 0$, the arrow lies on an axis and its length is $|b|$ or $|a|$, which is again $\sqrt{a^2 + b^2}$.
:::

::: lean prop:coord-length
:::

::: figure fig:coord-length {fig=s23-coord-length width=0.55}
The vector $(4, 3)$ is the hypotenuse of a right triangle with legs 4 and 3. Its length is $\sqrt{4^2 + 3^2} = 5$.
:::

The squares make the signs of the components disappear: $\lVert (-4, 3) \rVert = \sqrt{16 + 9} = 5$ too. A move to the left is as long as the same move to the right.

::: corollary cor:coord-distance (Distance between two points)
The distance between $A = (a_1, a_2)$ and $B = (b_1, b_2)$ is
$$ AB = \lVert \overrightarrow{AB} \rVert = \sqrt{(b_1 - a_1)^2 + (b_2 - a_2)^2}. $$ {#eq:coord-distance}
:::

::: proof
The distance $AB$ is the length of the arrow from $A$ to $B$, and $\overrightarrow{AB} = (b_1 - a_1, b_2 - a_2)$ by @thm:coord-arrow. Apply @prop:coord-length.
:::

::: lean cor:coord-distance
:::

::: example ex:coord-triangle-sides
Let $A = (1, 1)$, $B = (5, 3)$ and $C = (0, 3)$. Then $\overrightarrow{AB} = (4, 2)$, $\overrightarrow{AC} = (-1, 2)$ and $\overrightarrow{BC} = (-5, 0)$. So
$$ AB = \sqrt{20}, \qquad AC = \sqrt{5}, \qquad BC = 5. $$
Since $AB^2 + AC^2 = 20 + 5 = 25 = BC^2$, the converse of Pythagoras' theorem says that the angle at $A$ is a right angle. Chapter 3 gives a shorter test for right angles.
:::

## Unit vectors

A vector of length 1 is a [[unit-vector>]]. The vectors $\mathbf{e}_1$ and $\mathbf{e}_2$ are unit vectors, and there are many others. To make a unit vector that points the way of a vector $\mathbf{v} \ne \mathbf{0}$, divide $\mathbf{v}$ by its length:
$$ \frac{1}{\lVert \mathbf{v} \rVert}\,\mathbf{v}. $$ {#eq:coord-unit}
By @eq:length-of-multiple of Chapter 1, its length is $\frac{1}{\lVert \mathbf{v} \rVert}\lVert \mathbf{v} \rVert = 1$, and it points the way of $\mathbf{v}$ because the number $1/\lVert \mathbf{v} \rVert$ is positive. This step is often called [normalizing]{.idx} the vector.

::: example ex:coord-unit
Let $\mathbf{v} = (3, 4)$. Then $\lVert \mathbf{v} \rVert = 5$, and the unit vector in the direction of $\mathbf{v}$ is $\left(\tfrac{3}{5}, \tfrac{4}{5}\right)$. Check: $\tfrac{9}{25} + \tfrac{16}{25} = 1$. A vector of length 10 in the same direction is $10\left(\tfrac{3}{5}, \tfrac{4}{5}\right) = (6, 8)$.
:::

The arrows from $O$ of all unit vectors end on the circle of radius 1 about $O$, the [unit circle]{.idx} (@fig:coord-unit).

::: figure fig:coord-unit {fig=s23-coord-unit width=0.55}
Unit vectors end on the unit circle. The vectors $(4, 3)$ and $(-1, 2)$ shrink to the unit vectors $(0.8, 0.6)$ and $(-1/\sqrt{5}, 2/\sqrt{5})$ in their directions.
:::

## Length and direction

A unit vector that makes the angle $\theta$ with the $x$-axis, measured counterclockwise, ends at the point $(\cos\theta, \sin\theta)$ of the unit circle. So a vector of length $r$ in that direction is
$$ \mathbf{v} = r \begin{bmatrix} \cos\theta \\ \sin\theta \end{bmatrix} = \begin{bmatrix} r\cos\theta \\ r\sin\theta \end{bmatrix}. $$ {#eq:coord-polar}
Physics and navigation often give a vector by its length and its direction, and @eq:coord-polar turns that into components.

::: example ex:coord-two-forces
Two ropes pull a post. The first pulls with 10 N in the direction $30^\circ$ above the $x$-axis, and the second with 8 N in the direction $120^\circ$. Find the total force.

By @eq:coord-polar the forces are
$$ \mathbf{F}_1 = 10\begin{bmatrix} \cos 30^\circ \\ \sin 30^\circ \end{bmatrix} \approx \begin{bmatrix} 8.66 \\ 5 \end{bmatrix}, \qquad \mathbf{F}_2 = 8\begin{bmatrix} \cos 120^\circ \\ \sin 120^\circ \end{bmatrix} \approx \begin{bmatrix} -4 \\ 6.93 \end{bmatrix}. $$
The total force is $\mathbf{F}_1 + \mathbf{F}_2 \approx (4.66, 11.93)$, with length $\sqrt{4.66^2 + 11.93^2} \approx 12.8$ N. The two directions are $90^\circ$ apart, so Pythagoras gives the same length: $\sqrt{10^2 + 8^2} = \sqrt{164} \approx 12.8$. @fig:coord-angle shows the forces.
:::

::: figure fig:coord-angle {fig=s23-coord-angle width=0.55}
The forces of @ex:coord-two-forces. Each force has the components $r\cos\theta$ and $r\sin\theta$. The total force is the diagonal of the rectangle that they span.
:::

To go back from components to length and direction, use @eq:coord-length for $r$, and find $\theta$ from $\cos\theta = a/r$ and $\sin\theta = b/r$. Chapter 8 studies this angle with care, because it plays a main role for complex numbers.

::: pitfall pit:coord-length-sum (A length is not a sum of components)
$\lVert (3, 4) \rVert$ is 5, not $3 + 4 = 7$. Also $\sqrt{a^2 + b^2}$ is not $a + b$: test with $a = 3$ and $b = 4$. And a negative component counts with its square: $\lVert (-6, 8) \rVert = \sqrt{36 + 64} = 10$, not $\sqrt{-36 + 64}$.
:::

::: check chk:coord-length
1. Find $\lVert (-5, 12) \rVert$ and the distance between $(2, 7)$ and $(-1, 3)$.
2. Find the unit vector in the direction of $(1, -1)$.
3. Write the vector of length 6 in the direction $60^\circ$ in components.
:::
