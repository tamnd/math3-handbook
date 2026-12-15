---
title: Axes from the axioms
---

In S8 and S10 you met coordinates on squared paper, where the grid was given. In Chapter 7 we used them for the distance formula. There we took two facts from the earlier volumes: on a horizontal line the distance is the difference of the $x$-coordinates, and horizontal lines are perpendicular to vertical lines. This section builds the axes from our axioms and proves these facts. After that, every proof with coordinates rests on the axioms of Chapters 1 to 3.

## Coordinates of a point

::: definition def:cop-axes (Axes and coordinates)
Choose a line and call it the $x$-axis. Choose a point $O$ on it, and let the $y$-axis be the line through $O$ perpendicular to the $x$-axis (@thm:prf-perpendicular-unique). On each axis choose a matching with the real numbers as in the ruler axiom (@def:prf-axiom-ruler), with the number 0 at $O$.

Let $P$ be a point. Let $X$ be the foot of the perpendicular from $P$ to the $x$-axis (@thm:pll-perpendicular-exists), with $X = P$ if $P$ is on the $x$-axis. Let $Y$ be the foot of the perpendicular from $P$ to the $y$-axis in the same way. The number of $X$ on the $x$-axis is the $x$-coordinate of $P$, and the number of $Y$ on the $y$-axis is its $y$-coordinate. We write $P = (x, y)$ (@fig:cop-axes).

A line perpendicular to the $x$-axis is vertical, and a line perpendicular to the $y$-axis is horizontal.
:::

::: figure fig:cop-axes {fig=s16-cop-axes width=0.45}
The coordinates of $P$. The feet of the perpendiculars from $P$ to the axes are $X$ and $Y$. The number of $X$ on the $x$-axis is $x$, and the number of $Y$ on the $y$-axis is $y$.
:::

@fig:cop-axes shows the definition. The $y$-axis itself is vertical and the $x$-axis is horizontal. Each point has exactly one foot on each axis, so each point has exactly one pair of coordinates. The next two results show that each pair of numbers belongs to exactly one point.

::: lemma lem:cop-vertical (Vertical and horizontal lines)
Let $a$ be a number, and let $X_a$ be the point of the $x$-axis with the number $a$. The points with the $x$-coordinate $a$ are exactly the points of the vertical line $v_a$ through $X_a$. In the same way, the points with the $y$-coordinate $b$ are exactly the points of the horizontal line $h_b$ through the point $Y_b$ of the $y$-axis with the number $b$.
:::

::: proof
Let $P$ be a point of $v_a$. If $P = X_a$, its foot on the $x$-axis is $X_a$. If $P \ne X_a$, the line $P X_a$ is $v_a$, which is perpendicular to the $x$-axis, so the foot of $P$ is $X_a$ again. In both cases $P$ has the $x$-coordinate $a$.

Conversely, let $P$ have the $x$-coordinate $a$, so that its foot is $X_a$. Either $P = X_a$, which lies on $v_a$, or the line $P X_a$ is perpendicular to the $x$-axis at $X_a$. There is only one such line (@thm:prf-perpendicular-unique), so it is $v_a$, and $P$ lies on $v_a$. The proof for $h_b$ is the same.
:::

::: theorem thm:cop-coordinates (Each pair belongs to one point)
For any numbers $a$ and $b$ there is exactly one point with the coordinates $(a, b)$. It is the common point of the vertical line $v_a$ and the horizontal line $h_b$, and these two lines are perpendicular.
:::

::: proof
The lines $v_a$ and the $y$-axis are both perpendicular to the $x$-axis. So either $v_a$ is the $y$-axis (when $a = 0$), or the two lines are parallel (@cor:pll-corresponding-parallel). The line $h_b$ is perpendicular to the $y$-axis. In the first case $h_b$ is perpendicular to $v_a$ by its definition. In the second case $h_b$ meets $v_a$ and is perpendicular to it, by @cor:pll-perp-to-parallel, which uses the parallel axiom. The two lines are different, so they meet at exactly one point $P$ (@thm:prf-lines-meet-once). By @lem:cop-vertical, $P$ has the coordinates $(a, b)$, and each point with these coordinates lies on both lines, so it is $P$.
:::

So the coordinates match the points of the plane with the pairs of real numbers, each point with one pair and each pair with one point. The theorem also gives the second fact that Chapter 7 borrowed: each horizontal line is perpendicular to each vertical line.

## Distances

::: proposition prop:cop-level-distance (Distance along a horizontal line)
If $P = (x_1, b)$ and $Q = (x_2, b)$ lie on one horizontal line, then $PQ = |x_2 - x_1|$. If $P = (a, y_1)$ and $Q = (a, y_2)$ lie on one vertical line, then $PQ = |y_2 - y_1|$.
:::

::: proof
Take the horizontal case with $x_1 \ne x_2$; if $x_1 = x_2$, then $P = Q$ and both sides are 0. Let $X_1$ and $X_2$ be the feet of $P$ and $Q$ on the $x$-axis. If $b = 0$, then $P = X_1$ and $Q = X_2$, and the ruler axiom gives $PQ = |x_2 - x_1|$.

Let $b \ne 0$. The lines $P X_1$ and $Q X_2$ are different vertical lines, so they are parallel (@cor:pll-corresponding-parallel). The line $PQ$ is $h_b$, and the $x$-axis is $h_0$. Both are perpendicular to the $y$-axis and they are different, so they are parallel too. So the quadrilateral $X_1 X_2 Q P$ has both pairs of opposite sides parallel, and it is a parallelogram. Its opposite sides are equal (@thm:pgm-properties), so $PQ = X_1 X_2 = |x_2 - x_1|$ by the ruler axiom. The vertical case is the same.
:::

The proof of the distance formula in Chapter 7 (@cor:pyt-distance) used only @prop:cop-level-distance, the right angle between horizontal and vertical lines and the theorem of Pythagoras. All three now rest on the axioms. So for any points $P = (x_1, y_1)$ and $Q = (x_2, y_2)$,
$$ PQ^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2 . $$ {#eq:cop-distance}
We use the formula in this squared form, because it has no square root.

## Points between two points

::: proposition prop:cop-section (The point at a given fraction of a segment)
Let $A = (x_1, y_1)$ and $B = (x_2, y_2)$ be different points, and let $0 < t < 1$. The point
$$ P = \bigl( x_1 + t(x_2 - x_1),\ y_1 + t(y_2 - y_1) \bigr) $$
lies on the segment $AB$, with $AP = t \cdot AB$ and $PB = (1 - t) \cdot AB$. It is the only point of the segment $AB$ with $AP = t \cdot AB$.
:::

::: proof
Write $d^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2$, so that $AB = d$ by @eq:cop-distance. The same formula gives
$$ AP^2 = t^2 (x_2 - x_1)^2 + t^2 (y_2 - y_1)^2 = t^2 d^2 , \qquad PB^2 = (1 - t)^2 d^2 , $$
so $AP = t d$ and $PB = (1 - t) d$, since $t$ and $1 - t$ are positive. Then $AP + PB = d = AB$.

If $A$, $P$ and $B$ were not on one line, they would form a triangle, and the triangle inequality (@thm:iso-triangle-inequality) would give $AP + PB > AB$. So they are collinear. They are also three different points, since $AP > 0$ and $PB > 0$. By the definition of betweenness (@def:prf-between), $P$ is between $A$ and $B$. On the ray $AB$ there is only one point at the distance $t d$ from $A$ (@def:prf-axiom-ruler), so $P$ is the only such point of the segment.
:::

A point $P$ of the segment $AB$ divides it in the ratio $m : n$ if $AP : PB = m : n$, with $m, n > 0$. Then $AP = \frac{m}{m + n} AB$, so $t = \frac{m}{m + n}$, and $x_1 + t(x_2 - x_1) = \frac{n x_1 + m x_2}{m + n}$. This gives the **section formula**: the point that divides $AB$ in the ratio $m : n$ is
$$ P = \left( \frac{n x_1 + m x_2}{m + n},\ \frac{n y_1 + m y_2}{m + n} \right) . $$ {#eq:cop-section}
Look at the order in @fig:cop-section: the number $m$, which belongs to the piece next to $A$, multiplies the coordinates of $B$. The point is nearer to $A$ when $m$ is smaller, so $A$ must get the larger weight $n$.

::: corollary cor:cop-midpoint (The midpoint formula)
The midpoint of the segment from $(x_1, y_1)$ to $(x_2, y_2)$ is $\left( \frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2} \right)$.
:::

::: proof
The midpoint divides the segment in the ratio $1 : 1$. Take $m = n = 1$ in @eq:cop-section.
:::

::: figure fig:cop-section {fig=s16-cop-section width=0.55}
The point $P$ divides the segment $AB$ in the ratio $m : n = 1 : 2$. Its $x$-coordinate divides the segment from $x_1$ to $x_2$ on the $x$-axis in the same ratio.
:::

::: example ex:cop-section-numbers (A point one third of the way)
Let $A = (1, 1)$ and $B = (7, 4)$, as in @fig:cop-section. The point $P$ with $AP : PB = 1 : 2$ is
$$ P = \left( \frac{2 \cdot 1 + 1 \cdot 7}{3},\ \frac{2 \cdot 1 + 1 \cdot 4}{3} \right) = (3, 2) . $$
Check with @eq:cop-distance: $AP^2 = 4 + 1 = 5$ and $PB^2 = 16 + 4 = 20$, so $PB = 2 \sqrt5 = 2\,AP$. The midpoint of $AB$ is $(4, 2.5)$.
:::

For $t > 1$ or $t < 0$ the same formula gives the points of the line $AB$ outside the segment (@exr:cop-outside). For example, $t = 2$ gives the point $C$ with $B$ as the midpoint of $AC$.

::: check chk:cop-axes
1. Find the midpoint of the segment from $(-3, 5)$ to $(7, -1)$.
2. Find the point that divides the segment from $(0, 0)$ to $(9, 6)$ in the ratio $2 : 1$.
3. Which theorem gives the feet $X$ and $Y$ in @def:cop-axes, and where does the proof of @thm:cop-coordinates use the parallel axiom?
:::
