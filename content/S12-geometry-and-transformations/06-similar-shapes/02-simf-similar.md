---
title: Similar figures
---

A photo and its enlargement have the same shape. A map and the town have the same shape. In Chapter 5 two figures were congruent when moves took one onto the other. Now we allow one enlargement too.

## Same shape

::: definition def:simf-similar (Similar figures)
Two figures are similar when an enlargement, followed by a chain of slides, flips and turns, takes one figure onto the other. We call them **similar figures**. The scale factor of the enlargement is the scale factor from the first figure to the second.
:::

We write $ABC \sim DEF$ when the triangle $ABC$ is similar to the triangle $DEF$, and the moves take $A$ to $D$, $B$ to $E$ and $C$ to $F$. As with $\cong$ in Chapter 5, the order of the letters tells which corners match. @fig:simf-chain shows the two steps.

::: figure fig:simf-chain {fig=s12-simf-chain width=0.85}
Two similar triangles. The enlargement from $O$ with the scale factor 1.5 takes $ABC$ to the dashed triangle. A quarter turn and a slide then put the dashed triangle onto $DEF$. So $ABC \sim DEF$.
:::

Congruent figures are similar, with the scale factor 1. The enlargement with $k = 1$ leaves every point where it is, and only the moves are left. So @def:cng-congruent is a part of the new definition.

## What similar triangles share

::: proposition prop:simf-parts (Similar triangles have equal angles and sides in one ratio)
If $ABC \sim DEF$ with the scale factor $k$, then
$$
\angle A = \angle D, \qquad \angle B = \angle E, \qquad \angle C = \angle F,
$$
and
$$
DE = k \times AB, \qquad EF = k \times BC, \qquad FD = k \times CA.
$$
:::

::: proof
The enlargement keeps every angle and multiplies every side by $k$, by @prop:simf-basic. The slides, flips and turns keep every angle and every length, by @prop:mov-basic. So each angle of $DEF$ is equal to the matching angle of $ABC$, and each side of $DEF$ is $k$ times the matching side of $ABC$.
:::

We can write the second line as one chain of equal ratios:
$$
\frac{DE}{AB} = \frac{EF}{BC} = \frac{FD}{CA} = k.
$$
We say that the sides are in [[proportion]]. To find a missing side, find $k$ from one pair of matching sides, and then multiply.

::: example ex:simf-three-four-five (A triangle with the sides 3, 4 and 5)
A triangle has the sides 3 cm, 4 cm and 5 cm. A similar triangle has its shortest side 6 cm long. Find its other sides.

Step 1. The scale factor multiplies every side by the same positive number, so the shortest side goes to the shortest side. The scale factor is $k = 6 \div 3 = 2$.

Step 2. The other sides are $2 \times 4 = 8$ cm and $2 \times 5 = 10$ cm.
:::

::: example ex:simf-letters (Read the letters)
We know that $ABC \sim PQR$, with $AB = 6$ cm, $BC = 8$ cm, $PQ = 9$ cm and $RP = 12$ cm. Find $QR$ and $CA$.

Step 1. The letters match $A$ with $P$, $B$ with $Q$ and $C$ with $R$. So $PQ$ matches $AB$, and $k = 9 \div 6 = 1.5$.

Step 2. $QR$ matches $BC$, so $QR = 1.5 \times 8 = 12$ cm.

Step 3. $RP$ matches $CA$, so $12 = 1.5 \times CA$, and $CA = 12 \div 1.5 = 8$ cm.
:::

A common error is to add in place of multiplying. The sides 3, 4 and 5 with 3 more on each side give 6, 7 and 8. That triangle has a different shape: its sides are not in one ratio, since $6 \div 3 = 2$ but $7 \div 4 = 1.75$.

## Equal angles are not enough for four sides

For triangles, @sec:simf-two-angles proves that equal angles are enough for similar figures. For quadrilaterals this is false, and a test with the sides only is false too. @fig:simf-quads shows why.

::: figure fig:simf-quads {fig=s12-simf-quads width=0.85}
(a) A square and a rectangle. All their angles are right angles, but the sides of the rectangle are not in one ratio to the sides of the square. (b) A square and a rhombus. All four sides of each are equal, so the sides are in one ratio, but the angles are different.
:::

In (a), a square and a rectangle have the same four angles. If they were similar, each side of the rectangle would be $k$ times a side of the square. Then all four sides of the rectangle would be equal, and it would be a square. In (b), the sides of the rhombus are all $k$ times the side of the square. But a rhombus with an angle of $60^\circ$ cannot be similar to a square, because similar figures have equal angles. So for a quadrilateral we must check the angles and the ratio of the sides.

::: check chk:simf-similar
1. We know $ABC \sim XYZ$. Which angle of $XYZ$ is equal to $\angle B$? Which side matches $CA$?
2. Two triangles are similar with the scale factor 3. A side of the first is 7 cm long, and an angle is $40^\circ$. What are the matching side and angle of the second?
3. Are two squares always similar? Are two rectangles always similar?
:::
