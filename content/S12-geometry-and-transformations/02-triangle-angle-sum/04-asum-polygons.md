---
title: The angles of a polygon
---

In S7 a diagonal cut a four sided shape into two triangles, so its angles add up to $360^\circ$ (@prop:prot-four-sides). In this section we do the same for a polygon with any number of sides.

## Interior angles and convex polygons

::: definition def:asum-interior (Interior angle of a polygon)
The **interior angle** of a polygon at a vertex is the angle between the two sides at that vertex, on the inside of the polygon. The **angle sum of a polygon** is the sum of its interior angles.
:::

A polygon is convex if each of its interior angles is less than $180^\circ$. In S7 we said that no corner of a convex polygon points inward. For a convex polygon, each diagonal lies inside the polygon. In this section all polygons are convex, until the last part.

## Cut into triangles

@fig:asum-diagonals shows a quadrilateral, a pentagon and a hexagon. In each one we draw all the diagonals from one vertex.

::: figure fig:asum-diagonals {fig=s12-asum-diagonals width=0.95}
The diagonals from one vertex cut a polygon with 4, 5 or 6 sides into 2, 3 or 4 triangles.
:::

A polygon with $n$ sides has $n$ vertices. From the vertex $A_1$ there are no diagonals to $A_1$ itself and to its two neighbours $A_2$ and $A_n$. So $n - 3$ diagonals start at $A_1$. They cut the polygon into $n - 2$ triangles.

::: theorem thm:asum-polygon-sum (The angle sum of a polygon)
The interior angles of a convex polygon with $n$ sides add up to
$$(n - 2) \times 180^\circ.$$
:::

::: proof
Let the polygon be $A_1 A_2 \ldots A_n$. Draw the diagonals from $A_1$ to $A_3$, $A_4$, and so on to $A_{n-1}$. They cut the polygon into the $n - 2$ triangles $A_1 A_2 A_3$, $A_1 A_3 A_4$, up to $A_1 A_{n-1} A_n$.

Each angle of a triangle is an interior angle of the polygon or a part of one. At $A_1$ the angles of all the triangles lie side by side and fill the interior angle at $A_1$. At each other vertex, the angles of one or two triangles fill the interior angle. So the angles of the $n - 2$ triangles together make up the interior angles of the polygon, with nothing left over. Each triangle gives $180^\circ$ by @thm:asum-triangle-sum. So the sum is $(n - 2) \times 180^\circ$.
:::

| Sides $n$ | Triangles $n - 2$ | Angle sum | Each angle, if regular |
| --- | --- | --- | --- |
| 3 | 1 | $180^\circ$ | $60^\circ$ |
| 4 | 2 | $360^\circ$ | $90^\circ$ |
| 5 | 3 | $540^\circ$ | $108^\circ$ |
| 6 | 4 | $720^\circ$ | $120^\circ$ |
| 8 | 6 | $1080^\circ$ | $135^\circ$ |
| 10 | 8 | $1440^\circ$ | $144^\circ$ |
| 12 | 10 | $1800^\circ$ | $150^\circ$ |

## Regular polygons

A [[regular-polygon|regular polygon]] has equal sides and equal angles. Its $n$ equal angles share the angle sum, as in @fig:asum-regular.

::: corollary cor:asum-regular-angle (Each angle of a regular polygon)
Each interior angle of a regular polygon with $n$ sides is
$$\frac{(n - 2) \times 180^\circ}{n}.$$
:::

::: figure fig:asum-regular {fig=s12-asum-regular width=0.95}
A regular pentagon, hexagon and octagon. Each interior angle is $540^\circ \div 5 = 108^\circ$, $720^\circ \div 6 = 120^\circ$ and $1080^\circ \div 8 = 135^\circ$.
:::

::: example ex:asum-which-polygon (From the angle to the polygon)
(a) Each interior angle of a regular polygon is $140^\circ$. How many sides has it?

The $n$ angles add up to $140n$ degrees, and they also add up to $(n - 2) \times 180$ degrees. So $180n - 360 = 140n$. Then $40n = 360$ and $n = 9$. It is a regular polygon with 9 sides.

(b) Is there a regular polygon with interior angles of $100^\circ$?

The same equation gives $180n - 360 = 100n$, so $80n = 360$ and $n = 4.5$. A polygon has a whole number of sides. So no regular polygon has angles of $100^\circ$.
:::

::: pitfall pit:asum-n-triangles (Too many triangles)
Ben says that a hexagon has 6 vertices, so it cuts into 6 triangles. Then its angles add up to $6 \times 180^\circ = 1080^\circ$. That is wrong. The diagonals from one vertex make only $6 - 2 = 4$ triangles, because no diagonal goes to the vertex itself or to its two neighbours. If you cut from a point inside, you do get 6 triangles. But the angles round that point add up to $360^\circ$, and they are not angles of the hexagon. Both ways give $720^\circ$.
:::

## A corner that points inward

A polygon with a corner that points inward is not convex. Its interior angle at that corner is more than $180^\circ$. @fig:asum-dart shows such a quadrilateral, a dart, with a reflex angle of $230^\circ$ at $C$. The diagonal from $A$ to $C$ lies inside the dart and cuts it into two triangles. So its angles add up to $360^\circ$ too: $40^\circ + 45^\circ + 230^\circ + 45^\circ = 360^\circ$.

::: figure fig:asum-dart {fig=s12-asum-dart width=0.4}
A dart: a quadrilateral with a corner that points inward. The diagonal $AC$ cuts it into two triangles, so its angles still add up to $360^\circ$.
:::

In fact $(n - 2) \times 180^\circ$ holds for every polygon, convex or not. But the proof for every polygon needs more care, because a diagonal can go outside. We do not give it in this book.

::: check chk:asum-polygons
1. Find the angle sum of a polygon with 7 sides.
2. Four angles of a pentagon are $100^\circ$, $110^\circ$, $95^\circ$ and $125^\circ$. Find the fifth angle.
3. Find each interior angle of a regular polygon with 15 sides.
4. Is there a regular polygon with interior angles of $165^\circ$? If so, how many sides has it?
:::
