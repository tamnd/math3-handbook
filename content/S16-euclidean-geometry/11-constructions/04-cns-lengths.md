---
title: Constructible lengths
---

A ruler with no marks cannot measure. To speak about lengths, we start from two points $O$ and $I$ and call their distance 1. This segment $OI$ is the unit.

::: definition def:cns-constructible (Constructible length)
A positive number $a$ is a **constructible length** if, starting from two points at distance 1, a construction with ruler and compasses gives two points at distance $a$.
:::

For example, 2 is a constructible length: copy the unit twice along a line. So is $\sqrt2$, the diagonal of a square with side 1, because the square can be constructed with perpendiculars. In this section we find many more, with the four operations of arithmetic and the square root.

## Sums, differences and equal parts

Let $a$ and $b$ be constructible lengths. Copy a segment of length $a$ onto a line, from a point $X$ to a point $Y$. Copy $b$ from $Y$ onto the ray opposite to $YX$, to a point $Z$. Then $Y$ is between $X$ and $Z$, and $XZ = a + b$. If $a > b$, copy $b$ from $Y$ onto the ray $YX$ instead. Then $XZ = a - b$. So sums and differences of constructible lengths are constructible.

::: proposition prop:cns-divide (Dividing a segment into equal parts)
Let $AB$ be a segment and $n \ge 2$ a whole number. Draw a ray from $A$ that is not on the line $AB$, and mark on it the points $A_1, A_2, \ldots, A_n$ with $A A_1 = A_1 A_2 = \cdots = A_{n-1} A_n$. Through each of $A_1, \ldots, A_{n-1}$, draw the parallel to $A_n B$, and let it meet $AB$ at $B_1, \ldots, B_{n-1}$. Then these points cut $AB$ into $n$ equal parts (@fig:cns-divide).
:::

::: figure fig:cns-divide {fig=s16-cns-divide width=0.6}
Five equal steps on a ray from $A$, and the parallels to $A_5 B$. They cut $AB$ into five equal parts.
:::

::: proof
The parallels exist by @prop:cns-parallel. Fix $k$ with $1 \le k \le n - 1$. By @lem:smr-one-point the segment $AB$ has a point $B_k$ with $A B_k / AB = k / n$. In the triangle $A A_n B$ we also have $A A_k / A A_n = k / n$, so by the converse of the intercept theorem (@thm:smr-intercept-converse) the line $A_k B_k$ is parallel to $A_n B$. By the parallel axiom it is the parallel through $A_k$ that we drew. So this parallel meets $AB$ at the point $B_k$ with $A B_k = \frac{k}{n} AB$. Each part $B_{k-1} B_k$ then has the length $\frac1n AB$, with $B_0 = A$ and $B_n = B$.
:::

The parallels of @fig:cns-divide cut equal steps on the ray, so by @thm:pgm-equal-intercepts they cut equal steps on $AB$ too. This gives a second proof, without the intercept theorem.

## Products and quotients

The intercept theorem multiplies and divides. Its basic construction has its own name.

::: proposition prop:cns-fourth (The fourth proportional)
Let $a$, $b$ and $c$ be lengths. Draw two rays, as in @fig:cns-arithmetic (a), from a point $O$ that are not on one line. On the first ray mark $A$ and $B$ with $OA = a$ and $OB = b$. On the second ray mark $C$ with $OC = c$. The parallel to $AC$ through $B$ meets the second ray at a point $X$, and
$$ OX = \frac{bc}{a} . $$
The length $OX$ is the **fourth proportional** to $a$, $b$ and $c$, because $a : b = c : OX$.
:::

::: figure fig:cns-arithmetic {fig=s16-cns-arithmetic width=0.85}
(a) The parallel to $AC$ through $B$ cuts off $OX = bc / a$. (b) On a semicircle with diameter $a + 1$, the perpendicular at $H$ has the length $\sqrt a$.
:::

::: proof
If $b = a$, then $B = A$ and $X = C$, so $OX = c = bc / a$. If $b > a$, the triangle $OBX$ has the point $A$ on the side $OB$ and the point $C$ on the side $OX$, with $AC$ parallel to $BX$ (@fig:cns-arithmetic (a)). By @thm:smr-intercept, $OA / OB = OC / OX$, so $a / b = c / OX$ and $OX = bc / a$. If $b < a$, the same theorem in the triangle $OAC$, with the parallel $BX$, gives $OB / OA = OX / OC$, and again $OX = bc / a$.
:::

With $a = 1$ the construction gives the product $bc$. With $c = 1$ it gives the quotient $b / a$. So products and quotients of constructible lengths are constructible.

## Square roots

::: proposition prop:cns-root (The square root of a length)
Let $a$ be a length. On a line, mark $A$, $H$ and $B$ with $H$ between $A$ and $B$, $AH = a$ and $HB = 1$. Draw the circle with diameter $AB$, and the perpendicular to $AB$ at $H$. The perpendicular meets the circle at a point $C$, and
$$ HC = \sqrt a . $$
:::

::: proof
The midpoint of $AB$ is constructed by @prop:cns-perp-bisector, and it is the centre of the circle. The point $H$ is between $A$ and $B$, so it is inside the circle by @lem:cir-inside. So the perpendicular at $H$ is a line through a point inside the circle, and it meets the circle at two points (@prop:cir-line-distance). Let $C$ be one of them (@fig:cns-arithmetic (b)). By @cor:cir-semicircle (a), $\angle ACB = 90^\circ$, and $CH$ is the height of the right triangle $ABC$ to the hypotenuse. By @thm:pyt-altitude, $HC^2 = AH \cdot HB = a \cdot 1 = a$. So $HC = \sqrt a$.
:::

The same figure with $AH = a$ and $HB = b$ gives $HC = \sqrt{ab}$, the geometric mean of $a$ and $b$ (@exr:cns-mean).

## What the operations give

The four propositions together give the main result of this section.

::: theorem thm:cns-field (The constructible lengths)
Start from the number 1, and make a finite chain of numbers. Each new number of the chain is the sum, the difference, the product or the quotient of two numbers before it, or the square root of one number before it. If every number of the chain is positive, then every number of the chain is a constructible length.
:::

::: proof
Go along the chain in order. The first number, 1, is the unit. Each later number is made from lengths that we have already constructed, by one of the constructions above. A sum or a difference comes from copying segments, a product or a quotient from @prop:cns-fourth, and a square root from @prop:cns-root. So after a finite number of constructions we have a segment for each number of the chain.
:::

The condition that every number of the chain is positive is not a real limit. A chain such as $1 - 2 + 5$ can be rearranged as $(1 + 5) - 2$, and in the same way each chain can be changed so that it uses only positive numbers and gives the same positive result. So we say in short: each positive number built from 1 by the four operations and square roots is a constructible length.

::: example ex:cns-golden (The golden ratio)
The number $\varphi = \frac{1 + \sqrt5}{2}$ is a constructible length. Indeed, $5 = 1 + 1 + 1 + 1 + 1$, then $\sqrt5$, then $1 + \sqrt5$, then the quotient by 2. A shorter way: a right triangle with the legs 1 and 2 has the hypotenuse $\sqrt5$, by the theorem of Pythagoras. Extend the hypotenuse by 1, and bisect the result. The number $\varphi$ is the ratio of the diagonal to the side of a regular pentagon (@exr:cns-pentagon), and with it the regular pentagon can be constructed.
:::

More examples: $\sqrt3$, $\sqrt{2 + \sqrt3}$, $\frac{3}{7}$ and $\sqrt[4]{2} = \sqrt{\sqrt2}$ are constructible lengths. Is every length constructible? The answer is no, and the reason is a converse of @thm:cns-field.

::: remark rem:cns-only-these (Only these lengths)
The converse of @thm:cns-field is also true: each constructible length is obtained from 1 by the five operations. Here is the idea. Put coordinates on the plane, with $O = (0, 0)$ and $I = (1, 0)$. A line through two points has an equation $px + qy = s$, and a circle has an equation $(x - u)^2 + (y - v)^2 = t^2$, with numbers $p, q, s, u, v, t$ computed from the coordinates of the earlier points by the four operations and square roots. A new point solves two such equations at once. Two lines give a point by the four operations. A line and a circle, or two circles, give a quadratic equation, and its solutions need only one more square root. So the coordinates of each new point, and its distances, are built from 1 by the five operations. Chapter 12 puts coordinates on the plane, and a later volume (A5, Chapter 3) writes this proof out.
:::

::: check chk:cns-lengths
1. Which constructions give $\frac{2}{3}$ from the unit?
2. In @prop:cns-root, take $AH = 9$ and $HB = 1$. How long is $HC$?
3. Is $\sqrt{1 + \sqrt{2}}$ a constructible length? Is $\sqrt{\pi}$ obtained from 1 by the five operations?
:::
