---
title: Enlargement from a point
---

A projector puts a small picture on a large screen. Light goes out from the lamp in straight lines, and each point of the picture lands on the screen along its line. Points twice as far from the lamp are twice as far apart. This is the move of this section.

## The centre and the scale factor

::: definition def:simf-enlargement (Enlargement)
Let $O$ be a point and let $k$ be a positive number. The **enlargement** with the centre $O$ and the scale factor $k$ takes each point $P$ to the point $P'$ on the ray $OP$ with
$$
OP' = k \times OP.
$$
The point $O$ is the **centre of enlargement**. It goes to itself.
:::

The front of this book calls an enlargement a stretch from a point. @fig:simf-enlarge-def shows the enlargement with the scale factor 2. The ray from $O$ through $A$ goes on to $A'$, and $A'$ is twice as far from $O$ as $A$ is. In the same way $OB' = 2 \times OB$ and $OC' = 2 \times OC$.

::: figure fig:simf-enlarge-def {fig=s12-simf-enlarge-def width=0.85}
The enlargement with the centre $O$ and the scale factor 2. Each corner of the triangle $ABC$ goes along its ray from $O$ to twice its distance from $O$. The image $A'B'C'$ has the same shape, and its sides are twice as long.
:::

The [[scale-factor|scale factor]] of S9 multiplies every length of a shape to give the length in the copy (@def:scl-factor). An enlargement gives a copy of this kind, and it also fixes where the copy is. When $k$ is more than 1, the image is larger than the figure. When $k$ is less than 1, the image is smaller, and it lies between $O$ and the figure. S9 called such a copy a reduction. In this book we call this move an enlargement too, so that one name covers every scale factor. When $k = 1$, every point stays where it is.

An enlargement is not a [[rigid-motion|rigid motion]] when $k$ is not 1, because it changes lengths. But it does not change the shape. The next fact says what it keeps. We use it from now on, and we prove it in @sec:simf-parallel-cut.

::: proposition prop:simf-basic (The basic fact of enlargements)
Let an enlargement with the scale factor $k$ take the points $A$ and $B$ to $A'$ and $B'$. Then it takes the segment $AB$ onto the segment $A'B'$. This segment is parallel to $AB$, or on the same line, and
$$
A'B' = k \times AB.
$$
An enlargement keeps the size of every angle.
:::

In @fig:simf-enlarge-def you can check this with a ruler and a protractor. Each side of $A'B'C'$ is parallel to the matching side of $ABC$ and twice as long, and the angles are the same.

## Enlargements on the grid

On the coordinate grid, an enlargement from the origin has a short rule.

::: proposition prop:simf-origin (Enlargement from the origin)
The enlargement with the centre $(0, 0)$ and the scale factor $k$ takes each point $(x, y)$ to the point $(kx, ky)$.
:::

We prove this rule at the end of @sec:simf-parallel-cut. Here we use it. @fig:simf-grid shows two examples.

::: figure fig:simf-grid {fig=s12-simf-grid width=0.85}
Enlargements from the origin. (a) The scale factor 2 takes the triangle with the corners $(1, 1)$, $(3, 1)$ and $(1, 2)$ to the triangle with the corners $(2, 2)$, $(6, 2)$ and $(2, 4)$. (b) The scale factor $\tfrac{1}{2}$ takes the rectangle with the corners $(2, 2)$ and $(6, 4)$ to the rectangle with the corners $(1, 1)$ and $(3, 2)$.
:::

::: example ex:simf-grid (Enlarge on the grid)
Enlarge the triangle with the corners $(1, 1)$, $(3, 1)$ and $(1, 2)$ from the origin with the scale factor 2. Then enlarge the rectangle with the corners $(2, 2)$, $(6, 2)$, $(6, 4)$ and $(2, 4)$ with the scale factor $\tfrac{1}{2}$.

Step 1. Multiply each coordinate by 2. The triangle goes to $(2, 2)$, $(6, 2)$ and $(2, 4)$.

Step 2. Check the sides. The bottom side was 2 long, and now it is 4 long. The upright side was 1 long, and now it is 2 long. Both doubled.

Step 3. Multiply each coordinate of the rectangle by $\tfrac{1}{2}$. The corners go to $(1, 1)$, $(3, 1)$, $(3, 2)$ and $(1, 2)$. The rectangle was 4 by 2, and now it is 2 by 1.
:::

For a centre $O = (a, b)$ that is not the origin, use a slide. The slide by $(-a, -b)$ takes $O$ to the origin, and it keeps lengths and rays. So enlarge from the origin, and then slide back by $(a, b)$.

::: proposition prop:simf-any-centre (Enlargement from any centre)
The enlargement with the centre $(a, b)$ and the scale factor $k$ takes the point $(x, y)$ to
$$
\bigl(a + k(x - a),\; b + k(y - b)\bigr).
$$
:::

::: proof
The slide by $(-a, -b)$ takes $(x, y)$ to $(x - a, y - b)$. The enlargement from the origin takes this point to $\bigl(k(x - a), k(y - b)\bigr)$, by @prop:simf-origin. The slide by $(a, b)$ takes it to the point in the statement. The two slides keep all distances and take rays to rays, so the three steps together are the enlargement from $(a, b)$.
:::

## Finding the centre

Sometimes you see a figure and its image, and you want the centre and the scale factor. Each point and its image lie on one ray from the centre. So the line through $A$ and $A'$ passes through $O$, and so do the lines through $B$ and $B'$ and through $C$ and $C'$. @fig:simf-find-centre shows the three lines.

::: figure fig:simf-find-centre {fig=s12-simf-find-centre width=0.85}
A triangle $ABC$ and its image $A'B'C'$. The lines through matching corners meet at one point. That point is the centre $O$ of the enlargement. Here the scale factor is 2.5.
:::

To find the centre, draw two of these lines. They meet at $O$. The third line is a check: it must pass through $O$ too. To find the scale factor, divide a side of the image by the matching side of the figure. By @prop:simf-basic, this gives $k$ for every side. In @fig:simf-find-centre, $A'B' \div AB = 2.5$.

## Two centres, one scale factor

What changes when we keep the scale factor and move the centre? @fig:simf-two-centres shows the answer: the image moves, and nothing else changes.

::: figure fig:simf-two-centres {fig=s12-simf-two-centres width=0.85}
Two enlargements with the scale factor 2. The one from $O$ takes the triangle $PQR$ to $P'Q'R'$. The one from the corner $P$ takes it to $PQ_1R_1$. The slide along the arrow from $P$ to $P'$ takes $PQ_1R_1$ onto $P'Q'R'$.
:::

::: proposition prop:simf-two-centres (Two centres differ by a slide)
Let $O$ and $P$ be two points and $k$ a positive number. For each point $X$, let $X'$ be its image under the enlargement from $O$, and $X_1$ its image under the enlargement from $P$, both with the scale factor $k$. Then the slide that takes $P$ to $P'$ takes each $X_1$ to $X'$.
:::

::: proof
Let $O = (a, b)$, $P = (c, d)$ and $X = (x, y)$. By @prop:simf-any-centre, the first coordinate of $X'$ is $a + k(x - a)$, and the first coordinate of $X_1$ is $c + k(x - c)$. The first minus the second is
$$
a - ka - c + kc = (1 - k)(a - c).
$$
In the same way the second coordinates differ by $(1 - k)(b - d)$. These differences do not depend on $X$. So the same slide takes every $X_1$ to $X'$. For $X = P$ we get $P_1 = P$, so this slide takes $P$ to $P'$.
:::

This fact lets us choose the centre that suits us. An enlargement from any point is an enlargement from a corner of the figure, followed by a slide. The proofs in @sec:simf-parallel-cut and @sec:simf-two-angles use this choice.

::: check chk:simf-enlarge
1. The enlargement from the origin with the scale factor 3 takes $(2, -1)$ to which point?
2. In an enlargement with the centre $O$ and the scale factor 1.5, $OA = 4$ cm. How far is $A'$ from $O$, and where does it lie?
3. A segment of 6 cm goes to a segment of 2 cm in an enlargement. What is the scale factor?
:::
