---
title: Choosing the axes
---

Now we use coordinates to prove theorems. The work has two parts: put the figure on axes, then compute. A good choice of axes makes the computation short. A bad choice makes it long, or proves less than the theorem says.

::: definition def:cop-coordinate-proof (Coordinate proof)
A **coordinate proof** of a theorem chooses axes, gives the points of the figure coordinates with letters, and proves the statement by computing with the formulas of @sec:cop-axes and @sec:cop-lines.
:::

## We may choose the axes

In @def:cop-axes the $x$-axis, the point $O$ and the matchings on the axes were free choices. So in a proof we may put the origin at any point of the figure and the $x$-axis along any line through that point. We may also choose the side of $O$ on each axis that gets the positive numbers (@def:prf-axiom-ruler (c)). The theorems of this book speak about lengths, angles, parallel lines and midpoints, and none of these depends on the axes. The axes are a tool that we lay on the figure, as we lay a ruler along a segment where it suits us.

Four rules help:

1. Put the origin at a point where many conditions meet, such as a vertex or a midpoint, and put an axis along a line of the figure.
2. Give the coordinates as letters, not numbers. A proof with numbers proves the theorem for one figure only.
3. If the proof needs midpoints, write $2a$ in place of $a$. The midpoints then have coordinates without fractions.
4. Count the letters, as in @pit:cop-special-position below.

## Parallelograms and midpoints

::: example ex:cop-parallelogram (The diagonals of a parallelogram)
We prove with coordinates that the diagonals of a parallelogram bisect each other, as in @thm:pgm-properties. Let $ABCD$ be a parallelogram. Put $A$ at the origin and the $x$-axis along $AB$, with $B$ on the positive side, so that $A = (0, 0)$ and $B = (a, 0)$ with $a > 0$ (@fig:cop-placing (a)). Let $D = (b, c)$; then $c \ne 0$, since $D$ is not on the line $AB$. Let $C = (p, q)$.

The side $DC$ is parallel to $AB$, which is horizontal, so $DC$ is horizontal (@thm:cop-parallel), and $q = c$. The side $BC$ is parallel to $AD$. If $b \ne 0$, the line $AD$ has the slope $\frac{c}{b}$, and the line $BC$ has the slope $\frac{c}{p - a}$, so $p - a = b$. If $b = 0$, the line $AD$ is vertical, so $BC$ is vertical too, and $p = a = a + b$. In both cases
$$ C = (a + b,\ c) . $$
By @cor:cop-midpoint, the midpoint of $AC$ is $\left( \frac{a + b}{2}, \frac{c}{2} \right)$, and the midpoint of $BD$ is $\left( \frac{a + b}{2}, \frac{c}{2} \right)$ too. So the diagonals meet at their common midpoint, and they bisect each other. The distance formula gives the other properties at once: $AB = DC = a$ and $AD^2 = BC^2 = b^2 + c^2$.
:::

::: figure fig:cop-placing {fig=s16-cop-placing width=0.85}
(a) A parallelogram with the vertex $A$ at the origin and the side $AB$ on the $x$-axis. (b) A triangle with the vertex $B$ at the origin and the side $BC$ on the $x$-axis; the coordinates have the factor 2, so the midpoints $M$ and $N$ have no fractions.
:::

::: example ex:cop-midpoint-theorem (The midpoint theorem)
Let $M$ and $N$ be the midpoints of the sides $AB$ and $AC$ of a triangle $ABC$. We prove @thm:pgm-midpoint again: $MN \parallel BC$ and $MN = \frac12 BC$.

Put $B$ at the origin and the $x$-axis along $BC$, with $B = (0, 0)$, $C = (2c, 0)$ and $A = (2a, 2b)$, where $c > 0$ and $b \ne 0$ (@fig:cop-placing (b)). Then
$$ M = (a, b) , \qquad N = (a + c,\ b) . $$
Both points have the $y$-coordinate $b$, so $MN$ is horizontal, like $BC$, and $MN \parallel BC$ since $b \ne 0$. By @prop:cop-level-distance, $MN = (a + c) - a = c$, and $BC = 2c$.
:::

Compare this with the proof in Chapter 5, which needed a second parallelogram and a careful look at the sides of lines. Here the work went into @sec:cop-axes and @sec:cop-lines, and the proof itself is a few lines.

::: pitfall pit:cop-special-position (A choice of axes that loses cases)
A student proves a theorem about all triangles with the vertices $A = (0, a)$, $B = (-b, 0)$ and $C = (b, 0)$. The computation is short and correct. But in this triangle $AB = AC = \sqrt{a^2 + b^2}$, so it is isosceles, and the proof covers only isosceles triangles.

A count of letters finds the error. Up to the choice of axes, a triangle is fixed by three numbers, for example its three sides (@thm:cgr-sss). So a placement of a general triangle needs three letters. The placement of @ex:cop-midpoint-theorem has three, $a$, $b$ and $c$, but the placement above has only two. In general, $n$ points have $2n$ coordinates, and the choice of axes can fix three of them: two for the origin and one for the direction of the $x$-axis. So a figure of $n$ free points needs $2n - 3$ letters. A parallelogram is fixed by three of its vertices, so it needs $2 \cdot 3 - 3 = 3$ letters, as in @ex:cop-parallelogram. A quadrilateral needs 5.
:::

## Varignon's theorem for every quadrilateral

The next lemma says when four points make a parallelogram. It looks at the steps from one point to the next: the changes in the two coordinates.

::: lemma lem:cop-same-steps (Equal steps give a parallelogram)
Let $P$, $Q$, $R$, $S$ be points such that $P$, $Q$, $R$ are not on one line, and
$$ x_Q - x_P = x_R - x_S , \qquad y_Q - y_P = y_R - y_S . $$
Then $PQRS$ is a parallelogram, with $PQ = SR$.
:::

::: proof
The equations give $x_P + x_R = x_Q + x_S$ and $y_P + y_R = y_Q + y_S$. By @cor:cop-midpoint, the segments $PR$ and $QS$ have the same midpoint $M$. The point $Q$ is not on the line $PR$, so the two diagonals are different segments, and they bisect each other at $M$. By test (c) of @thm:pgm-tests, $PQRS$ is a parallelogram. By @eq:cop-distance, $PQ^2 = (x_Q - x_P)^2 + (y_Q - y_P)^2 = SR^2$.
:::

::: theorem thm:cop-varignon (Varignon's theorem with coordinates)
Let $A$, $B$, $C$, $D$ be four points, and let $P$, $Q$, $R$, $S$ be the midpoints of $AB$, $BC$, $CD$, $DA$. If $P$, $Q$, $R$ are not on one line, then $PQRS$ is a parallelogram. Its sides $PQ$ and $SR$ have the same slope as $AC$ or are vertical like $AC$, and $PQ = SR = \frac12 AC$.
:::

::: proof
By @cor:cop-midpoint,
$$ x_Q - x_P = \frac{x_B + x_C}{2} - \frac{x_A + x_B}{2} = \frac{x_C - x_A}{2} , \qquad x_R - x_S = \frac{x_C + x_D}{2} - \frac{x_D + x_A}{2} = \frac{x_C - x_A}{2} , $$
and the same holds for the $y$-coordinates. By @lem:cop-same-steps, $PQRS$ is a parallelogram. The step from $P$ to $Q$ is half the step from $A$ to $C$, so the two lines have the same slope or are both vertical, and $PQ^2 = \frac14 AC^2$ by @eq:cop-distance.
:::

Chapter 5 proved Varignon's theorem (@thm:pgm-varignon) for a convex quadrilateral, and the proof used the sides of lines with care. The coordinate proof needs no such care: it holds for a dart and for a crossed quadrilateral as well (@fig:cop-varignon). The condition on $P$, $Q$, $R$ fails only in a special case, which @exr:cop-varignon-line finds. This is a strength of coordinates: a computation does not depend on the order of the points on a line or on the sides of a line. @sec:cop-compare shows that the same fact can also hide cases.

::: figure fig:cop-varignon {fig=s16-cop-varignon width=0.8}
The midpoints $P$, $Q$, $R$, $S$ of the sides of (a) a dart, a quadrilateral with an angle larger than $180^\circ$ at $C$, and (b) a crossed quadrilateral. In both, $PQRS$ is a parallelogram with sides parallel to the dashed diagonals $AC$ and $BD$.
:::

## The length of a median

::: theorem thm:cop-apollonius (Apollonius' theorem)
Let $D$ be the midpoint of the side $BC$ of a triangle $ABC$. Then
$$ AB^2 + AC^2 = 2\,AD^2 + 2\,BD^2 . $$
:::

::: proof
Put $D$ at the origin and the $x$-axis along $BC$: $B = (-d, 0)$, $C = (d, 0)$ with $d > 0$, and $A = (p, q)$ with $q \ne 0$. These are three letters, as a triangle needs. By @eq:cop-distance,
$$ AB^2 + AC^2 = (p + d)^2 + q^2 + (p - d)^2 + q^2 = 2(p^2 + q^2) + 2d^2 = 2\,AD^2 + 2\,BD^2 . $$
:::

With the sides $a = BC$, $b = CA$ and $c = AB$, the theorem gives the length of the median: $BD = \frac{a}{2}$, so
$$ AD^2 = \frac{2b^2 + 2c^2 - a^2}{4} . $$ {#eq:cop-median}

::: example ex:cop-median (A median from the sides)
A triangle has the sides $AB = 5$, $AC = 7$ and $BC = 6$. By @eq:cop-median, the median from $A$ has $AD^2 = \frac{50 + 98 - 36}{4} = 28$, so $AD = 2\sqrt7 \approx 5.29$.
:::

## Area from coordinates

This part uses the formula $\frac12 \cdot \text{base} \cdot \text{height}$ for the area of a triangle, which Chapter 10 proves from the axiom of area.

::: proposition prop:cop-triangle-area (The area of a triangle from its vertices)
Let $A = (x_A, y_A)$, $B = (x_B, y_B)$ and $C = (x_C, y_C)$ be the vertices of a triangle. Write $p = x_B - x_A$, $q = y_B - y_A$, $u = x_C - x_A$ and $v = y_C - y_A$. Then
$$ \operatorname{area}(ABC) = \tfrac12\,|pv - qu| . $$ {#eq:cop-triangle-area}
:::

::: proof
The line $AB$ has the equation $qx - py = q x_A - p y_A$. The point $A$ satisfies it, and so does $B$, because $q(x_A + p) - p(y_A + q) = q x_A - p y_A$. By @exr:cop-distance-line (b), the height from $C$ is
$$ h = \frac{|q x_C - p y_C - q x_A + p y_A|}{\sqrt{p^2 + q^2}} = \frac{|qu - pv|}{\sqrt{p^2 + q^2}} , $$
and the base is $AB = \sqrt{p^2 + q^2}$. So the area is $\frac12 \cdot AB \cdot h = \frac12 |pv - qu|$.
:::

If we multiply out $pv - qu$, we get
$$ (x_A y_B - x_B y_A) + (x_B y_C - x_C y_B) + (x_C y_A - x_A y_C) . $$
The same pattern gives the area of a polygon $P_1 P_2 \dots P_n$ whose sides do not cross: it is $\frac12$ of the absolute value of the sum of the numbers $x_i y_{i+1} - x_{i+1} y_i$, where $P_{n+1}$ means $P_1$. This is the shoelace formula. We do not prove it here for $n > 3$; @exr:cop-shoelace checks it on an example of Chapter 10.

::: check chk:cop-choosing
1. How many letters does a placement of a general rectangle need? Of a square?
2. A student proves a fact about all parallelograms with $A = (0, 0)$, $B = (a, 0)$, $C = (a, c)$ and $D = (0, c)$. What has the student proved?
3. A triangle has the sides $AB = 4$, $AC = 6$ and $BC = 8$. Find the length of the median from $A$.
4. Find the area of the triangle with the vertices $(1, 1)$, $(5, 2)$ and $(2, 4)$.
:::
