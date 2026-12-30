---
title: Numbers as points
---

A complex number $a + bi$ is fixed by the pair $(a, b)$ of its real part and its imaginary part (@rem:cx-pairs). A point of the plane is also fixed by a pair of real numbers, its coordinates. So we can draw each complex number as a point.

::: definition def:plane-complex-plane (Complex plane)
The **complex plane** is a plane with a coordinate system in which the complex number $a + bi$ is the point $(a, b)$. The $x$-axis is the **real axis**, and the $y$-axis is the **imaginary axis**.
:::

::: lean def:plane-complex-plane
:::

The points of the real axis are the numbers $a + 0i = a$, so the real axis is the number line of earlier volumes. The points of the imaginary axis are the numbers $0 + bi = bi$: the number $0$ and the purely imaginary numbers. The number $0$ is the origin, $1$ is the point $(1, 0)$ and $i$ is the point $(0, 1)$ (@fig:plane-points). Each complex number is one point, and each point is one complex number. So we often say "the point $z$" for the point of the complex number $z$.

::: figure fig:plane-points {fig=s23-plane-points width=0.62}
The complex plane. The number $3 + 2i$ is the point $(3, 2)$: go 3 along the real axis and 2 up. The real number $-1$ lies on the real axis, and the purely imaginary number $3i$ lies on the imaginary axis.
:::

The four powers $1$, $i$, $-1$ and $-i$ of @fig:cx-powers are the four points where the axes meet the circle with centre 0 and radius 1. Each multiplication by $i$ moves one of them a quarter of the way round this circle. Section 4 shows that this is true for each point.

## Sums are sums of vectors

Each complex number $z = a + bi$ also gives the vector $(a, b)$. Its arrow from $0$ ends at the point $z$, so this vector is the [[position-vector]] of the point $z$. Now compare the sum of complex numbers with the sum of vectors:
$$ (a + bi) + (c + di) = (a + c) + (b + d)i, \qquad (a, b) + (c, d) = (a + c, b + d). $$
The parts of the sum are the [[component|components]] of the sum. So to add complex numbers, we add their arrows. By the [[parallelogram-rule]], the point $z + w$ is the fourth corner of the parallelogram with the corners $0$, $z$ and $w$ (@fig:plane-sum). In the same way, for a real number $t$ the number $tz = ta + tbi$ is the multiple $t(a, b)$ of the vector, and $-z$ is the [[opposite-vector]].

The rule "head minus tail" of Chapter 2 (@thm:coord-arrow) now reads: the arrow from the point $z$ to the point $w$ is the vector of $w - z$. So $z + (w - z) = w$, as the triangle rule says.

::: figure fig:plane-sum {fig=s23-plane-sum width=0.85}
(a) The sum of $z = 3 + i$ and $w = 1 + 2i$ is $z + w = 4 + 3i$, the fourth corner of the parallelogram. (b) The arrow from $z$ to $w$ is the vector of $w - z = -2 + i$. Drawn from 0, it ends at the point $w - z$.
:::

::: example ex:plane-parallelogram
The points $A = 1 + i$, $B = 4 + 2i$ and $C = 5 + 5i$ are three corners of a parallelogram $ABCD$. Find $D$.

In the parallelogram $ABCD$ the arrows from $A$ to $B$ and from $D$ to $C$ are equal. So $B - A = C - D$, and
$$ D = A + C - B = (1 + i) + (5 + 5i) - (4 + 2i) = 2 + 4i. $$
Check: the diagonals of a parallelogram bisect each other, and indeed $\frac{A + C}{2} = 3 + 3i = \frac{B + D}{2}$.
:::

The midpoint of the segment from $z$ to $w$ is $\frac{z + w}{2}$, as for position vectors in Chapter 2.

::: pitfall pit:plane-product (A product is not computed part by part)
Sums of complex numbers are sums of vectors. But the product of $a + bi$ and $c + di$ is not the point $(ac, bd)$. For example $(1 + i)(1 + i) = 2i$, not $1 + i$. The product of two complex numbers is new: vectors in Chapters 1 to 3 have no product that is again a vector of the plane. Section 4 and Chapter 8 show what multiplication does to the points.
:::

::: check chk:plane-points
1. Draw the points $2 - 3i$, $-4$, $3i$ and $-1 + i$. Which of them lie on an axis?
2. Let $z = 2 + i$ and $w = -1 + 3i$. Compute $z + w$, $w - z$ and $3z$, and draw them as arrows from 0.
3. The points $0$, $1 + 2i$ and $3 + i$ are three corners of a parallelogram, and $0$ is opposite to the fourth corner. Find the fourth corner.
:::
