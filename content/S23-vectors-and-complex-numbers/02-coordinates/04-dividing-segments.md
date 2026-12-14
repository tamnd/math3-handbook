---
title: Dividing a segment in a ratio
---

A map shows a straight road from the town $A = (2, 1)$ to the town $B = (11, 7)$. A rest stop stands one third of the way from $A$ to $B$. Where is it? In Chapter 1 we found the midpoint of a segment with vectors (@prop:midpoint-vector). The same idea finds each point of the segment.

## Points of a line

Let $P$ be a point of the line $AB$. By @prop:collinear-points, $\overrightarrow{AP} = t\,\overrightarrow{AB}$ for a number $t$. With position vectors, $\mathbf{p} - \mathbf{a} = t(\mathbf{b} - \mathbf{a})$, and so
$$ \mathbf{p} = \mathbf{a} + t(\mathbf{b} - \mathbf{a}) = (1 - t)\,\mathbf{a} + t\,\mathbf{b}. $$ {#eq:coord-point-on-line}

::: proposition prop:coord-segment (Points of a segment)
Let $A \ne B$ be points with position vectors $\mathbf{a}$ and $\mathbf{b}$. The points of the line $AB$ are the points with position vectors $(1 - t)\mathbf{a} + t\mathbf{b}$, one for each number $t$. The point lies on the segment $AB$ exactly when $0 \le t \le 1$, and then $AP = t \cdot AB$.
:::

::: proof
The first sentence is @eq:coord-point-on-line, read in both directions. For the second, $\overrightarrow{AP} = t\overrightarrow{AB}$ points from $A$ toward $B$ when $t \ge 0$, and $AP = |t| \cdot AB$ by @eq:length-of-multiple. So $P$ lies between $A$ and $B$ exactly when $t \ge 0$ and $t \cdot AB \le AB$, that is $0 \le t \le 1$.
:::

::: lean prop:coord-segment
:::

The number $t$ is like a clock. At $t = 0$ the point is at $A$, at $t = 1$ it is at $B$, and at $t = \tfrac{1}{2}$ it is at the midpoint. For $t > 1$ the point has passed $B$, and for $t < 0$ it lies on the other side of $A$ (@fig:coord-tline). Chapter 4 uses this idea to describe whole lines.

::: figure fig:coord-tline {fig=s23-coord-tline width=0.75}
The points $(1 - t)\mathbf{a} + t\mathbf{b}$ of the line $AB$ for $t = -\tfrac{1}{2}, 0, \tfrac{1}{2}, 1, \tfrac{3}{2}$. The points of the segment $AB$ have $0 \le t \le 1$.
:::

For the rest stop of the opening, $t = \tfrac{1}{3}$, and
$$ \mathbf{p} = \tfrac{2}{3}(2, 1) + \tfrac{1}{3}(11, 7) = \left(\tfrac{4 + 11}{3}, \ \tfrac{2 + 7}{3}\right) = (5, 3). $$

## The section formula

A point $P$ of the segment $AB$ [divides the segment in the ratio]{.idx} $m : n$ when $AP : PB = m : n$, where $m$ and $n$ are positive numbers. Then $AP$ is the fraction $\frac{m}{m + n}$ of the whole segment.

::: theorem thm:coord-section (Section formula)
Let $P$ divide the segment $AB$ in the ratio $m : n$. Then
$$ \mathbf{p} = \frac{n\,\mathbf{a} + m\,\mathbf{b}}{m + n}. $$ {#eq:coord-section}
:::

::: proof
Since $AP : PB = m : n$ and $AP + PB = AB$, we have $AP = \frac{m}{m + n} AB$. So @prop:coord-segment gives $t = \frac{m}{m + n}$, and $1 - t = \frac{n}{m + n}$. Put these into $(1 - t)\mathbf{a} + t\mathbf{b}$.
:::

::: lean thm:coord-section
:::

Look at the weights in @eq:coord-section. The point $\mathbf{a}$ gets the weight $n$, which belongs to the far part $PB$. So the point $P$ is nearer to the end with the larger weight. @fig:coord-ratio shows the case $m : n = 2 : 1$.

::: figure fig:coord-ratio {fig=s23-coord-ratio width=0.7}
The point $P$ with $AP : PB = 2 : 1$ for $A = (1, 1)$ and $B = (7, 4)$. The segment is cut into three equal parts, and $P$ is at the end of the second part: $\mathbf{p} = \tfrac{1}{3}\mathbf{a} + \tfrac{2}{3}\mathbf{b} = (5, 3)$.
:::

::: pitfall pit:coord-ratio-order (The weights change places)
For $AP : PB = 2 : 1$ the point is $\frac{1}{3}\mathbf{a} + \frac{2}{3}\mathbf{b}$, near $B$. The formula $\frac{2\mathbf{a} + \mathbf{b}}{3}$ gives the point near $A$, with $AP : PB = 1 : 2$. Test your answer with the lengths: here $AP$ is the larger part, so $P$ must be far from $A$ and near $B$.
:::

## The centroid in coordinates

In Chapter 1, @thm:medians-meet showed that the medians of a triangle meet at the point $G$ with
$$ \mathbf{g} = \tfrac{1}{3}(\mathbf{a} + \mathbf{b} + \mathbf{c}). $$
In coordinates, the [centroid]{.idx} is the average of the three vertices, coordinate by coordinate.

::: example ex:coord-centroid
Let $A = (0, 0)$, $B = (6, 1)$ and $C = (3, 5)$. Then $G = \left(\frac{0 + 6 + 3}{3}, \frac{0 + 1 + 5}{3}\right) = (3, 2)$.

Check it on one median. The midpoint of $BC$ is $M = (4.5, 3)$. The point of the median $AM$ with $AG : GM = 2 : 1$ is, by @eq:coord-section,
$$ \tfrac{1}{3}(0, 0) + \tfrac{2}{3}(4.5, 3) = (3, 2). $$
@fig:coord-centroid shows the three medians.
:::

::: figure fig:coord-centroid {fig=s23-coord-centroid width=0.6}
The triangle with $A = (0, 0)$, $B = (6, 1)$ and $C = (3, 5)$, its three medians, and the centroid $G = (3, 2)$, the average of the vertices.
:::

::: example ex:coord-diagonals
Prove with coordinates that the diagonals of a parallelogram bisect each other.

Let $ABCD$ be a parallelogram. Then $\overrightarrow{AB} = \overrightarrow{DC}$, so $\mathbf{b} - \mathbf{a} = \mathbf{c} - \mathbf{d}$, and $\mathbf{a} + \mathbf{c} = \mathbf{b} + \mathbf{d}$. Divide by 2: $\tfrac{1}{2}(\mathbf{a} + \mathbf{c}) = \tfrac{1}{2}(\mathbf{b} + \mathbf{d})$. The left side is the midpoint of $AC$, and the right side is the midpoint of $BD$. So the two diagonals have the same midpoint.
:::

The proof in @ex:coord-diagonals never used the numbers of the coordinates. It works with position vectors, and it is valid for each parallelogram. This is the usual pattern: write the facts as equations of position vectors, compute, and read the result as a fact of geometry.

::: check chk:coord-dividing
1. Find the midpoint of the segment from $(-2, 5)$ to $(4, -1)$.
2. Find the point $P$ of the segment from $A = (0, 3)$ to $B = (8, -1)$ with $AP : PB = 3 : 1$.
3. Find the centroid of the triangle with vertices $(1, 2)$, $(5, -1)$ and $(-3, 8)$.
4. For which $t$ is the point $(1 - t)\mathbf{a} + t\mathbf{b}$ the midpoint of $AB$?
:::
