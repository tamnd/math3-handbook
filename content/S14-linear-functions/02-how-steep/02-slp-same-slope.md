---
title: The same slope everywhere
---

Draw a straight line through the points $(0, -2)$ and $(2, 1)$. With a ruler, it also passes through $(4, 4)$ and $(6, 7)$. Let us find the slope between several pairs of these points.

| From | To | Run | Rise | Slope |
|---|---|---|---|---|
| $(0, -2)$ | $(2, 1)$ | 2 | 3 | $\tfrac{3}{2}$ |
| $(2, 1)$ | $(6, 7)$ | 4 | 6 | $\tfrac{6}{4} = \tfrac{3}{2}$ |
| $(0, -2)$ | $(6, 7)$ | 6 | 9 | $\tfrac{9}{6} = \tfrac{3}{2}$ |
| $(6, 7)$ | $(4, 4)$ | $-2$ | $-3$ | $\tfrac{-3}{-2} = \tfrac{3}{2}$ |

The runs and the rises are different, but the slope is $\tfrac{3}{2}$ every time. Is this an accident of these four points? The answer is no. In this section we prove that every pair of points on a line gives the same slope. The tool is the similar triangles of S12.

## Two facts from S12

We use two facts that S12 proved.

1. When a line crosses two parallel lines, the corresponding angles are equal (S12, Chapter 1).
2. When two angles of one triangle are equal to two angles of another triangle, the triangles are similar, and their sides are in proportion (S12, Chapter 6).

In the second fact, "in proportion" means this. If the sides of the first triangle are $a$, $b$ and $c$, and the sides of the second triangle across the equal angles are $a'$, $b'$ and $c'$, then $\tfrac{a'}{a} = \tfrac{b'}{b} = \tfrac{c'}{c}$. From $\tfrac{a'}{a} = \tfrac{b'}{b}$ we also get $\tfrac{b}{a} = \tfrac{b'}{a'}$: the quotient of two sides of one triangle is equal to the quotient of the matching sides of the other.

We also use a fact about lines. Two different lines that are not parallel meet at exactly one point. So a line that is not vertical meets each vertical line at exactly one point. In particular, two different points of a line that is not vertical have different first coordinates. Then the run between them is not 0, and the slope between them exists.

## The theorem

::: theorem thm:slp-same (Every pair of points gives the same slope)
Let $L$ be a line that is not vertical. Let $A$ and $B$ be two different points of $L$, and let $C$ and $D$ also be two different points of $L$. Then the slope from $A$ to $B$ is equal to the slope from $C$ to $D$.
:::

::: proof
First suppose that $L$ is horizontal. Then all its points have the same second coordinate, so every rise is 0, and both slopes are 0.

Now suppose that $L$ is not horizontal. The runs are not 0, because $L$ is not vertical. By @prop:slp-order we may swap the names of $A$ and $B$, and of $C$ and $D$. So we may assume that $B$ is to the right of $A$ and $D$ is to the right of $C$. Then both runs are positive.

Draw the slope triangle of $A$ and $B$, as in @fig:slp-similar. Its third corner is $E$, the point at the height of $A$ and straight above or below $B$. The side $AE$ is horizontal, and its length is the run from $A$ to $B$. The side $EB$ is vertical, and its length is the rise without its sign. The angle at $E$ is a right angle. In the same way, draw the slope triangle $C F D$ of $C$ and $D$.

If $A$ and $C$ are the same point, the two triangles have the same angle at this point. If $A$ and $C$ are different points, the sides $AE$ and $CF$ lie on two different horizontal lines, because $L$ is not horizontal. These two lines are parallel, and $L$ crosses both of them. The angle at $A$ between the horizontal ray to the right and the ray along $L$ to the right, toward $B$, is a corresponding angle of the angle at $C$. By fact 1 the two angles are equal. So in both cases the triangles $AEB$ and $CFD$ have two equal angles: the right angles at $E$ and $F$, and the angles at $A$ and $C$. By fact 2 the triangles are similar, and
$$\frac{EB}{AE} = \frac{FD}{CF}.$$
The left side is the rise from $A$ to $B$ divided by the run, without the sign of the rise. The right side is the same for $C$ and $D$.

It remains to check the signs. The points $B$ and $D$ lie on $L$ to the right of $A$ and $C$. If $L$ goes up to the right, both rises are positive. If $L$ goes down to the right, both rises are negative. In both cases the two slopes have the same sign and the same size. So they are equal.
:::

::: figure fig:slp-similar {fig=s14-slp-similar width=0.6}
Two slope triangles on the same line. The small one, from $A$ to $B$, has the run 2 and the rise 1. The large one, from $C$ to $D$, has the run 6 and the rise 3. The marked angles at $A$ and $C$ are equal, so the triangles are similar, and $\tfrac{1}{2} = \tfrac{3}{6}$.
:::

The theorem lets us speak of the slope of a line, not only of the slope between two points. To find it, we may take any two points of the line. A line that is horizontal has the slope 0. A vertical line has no slope, because each run on it is 0.

The theorem is the place where the geometry of S12 enters this book. Without it, a line could in principle climb fast near one point and slowly near another. The similar triangles rule this out. A straight line has the same steepness everywhere.

::: example ex:slp-line (Any two points will do)
A line passes through the points $(-1, 4)$ and $(3, -4)$. Its slope is $\frac{(-4) - 4}{3 - (-1)} = \frac{-8}{4} = -2$. The point $(1, 0)$ is also on this line. With it we get the same answer: from $(-1, 4)$ to $(1, 0)$ the slope is $\frac{0 - 4}{1 - (-1)} = \frac{-4}{2} = -2$.
:::

## A test for three points

The theorem also gives a test. When are three points on one line?

::: proposition prop:slp-test (A point on a line)
Let $L$ be a line that is not vertical, with the slope $m$, and let $A$ be a point of $L$. Let $C$ be a point with a first coordinate different from the first coordinate of $A$. Then $C$ is on $L$ exactly when the slope from $A$ to $C$ is $m$.
:::

::: proof
If $C$ is on $L$, then the slope from $A$ to $C$ is $m$ by @thm:slp-same.

Now suppose that the slope from $A$ to $C$ is $m$. Let $C = (x, y)$ and $A = (x_1, y_1)$. The line $L$ is not vertical, so it meets the vertical line through $C$ at one point $C' = (x, y')$. The point $C'$ is on $L$, so the slope from $A$ to $C'$ is $m$. So
$$y - y_1 = m \times (x - x_1) \quad \text{and} \quad y' - y_1 = m \times (x - x_1).$$
The right sides are equal, so $y - y_1 = y' - y_1$, and $y = y'$. So $C = C'$, and $C$ is on $L$.
:::

::: example ex:slp-three (Three points)
1. Are $A = (1, 1)$, $B = (3, 5)$ and $C = (6, 11)$ on one line? The slope from $A$ to $B$ is $\tfrac{4}{2} = 2$. The slope from $A$ to $C$ is $\tfrac{10}{5} = 2$. The slopes are equal, so $C$ is on the line $AB$ by @prop:slp-test.
2. Are $A = (0, 0)$, $B = (2, 2)$ and $C = (5, 6)$ on one line? The slope from $A$ to $B$ is 1, and the slope from $A$ to $C$ is $\tfrac{6}{5}$. The slopes differ, so the three points are not on one line. On squared paper the difference is small, and a quick drawing could fool us. The slopes decide.
:::

The second case shows why we prove things and do not trust a drawing by itself. A ruler and a pencil have a width. At $x = 5$ the line $AB$ passes through $(5, 5)$, so $C$ is only one square above the line. Next to a line five squares long, that is easy to miss by eye.

::: example ex:slp-find-point (Using the test)
The line through $A = (2, -1)$ with the slope $\tfrac{2}{3}$ passes through a point with the first coordinate 8. Find its second coordinate $y$.

Step 1. The run from $A$ to the new point is $8 - 2 = 6$.

Step 2. The slope is $\tfrac{2}{3}$, so the rise is $\tfrac{2}{3} \times 6 = 4$.

Step 3. The second coordinate is $(-1) + 4 = 3$. The point is $(8, 3)$.

Step 4. Check: the slope from $(2, -1)$ to $(8, 3)$ is $\tfrac{4}{6} = \tfrac{2}{3}$.
:::

::: pitfall pit:slp-longer (A longer line is not steeper)
Leo draws the line through $(0, 0)$ and $(2, 3)$, and the line through $(0, 0)$ and $(8, 12)$. He says that the second line is steeper, because it climbs 12 and the first climbs only 3. But the slopes are $\tfrac{3}{2}$ and $\tfrac{12}{8} = \tfrac{3}{2}$. The two points of the first line are also on the second line, so it is the same line. The size of the rise by itself says nothing about the steepness. Only the quotient of the rise and the run does.
:::

::: check chk:slp-same
1. A line passes through $(1, 2)$ and $(4, 11)$. Find its slope. Then check that $(2, 5)$ gives the same slope with $(1, 2)$.
2. Are $(0, 5)$, $(2, 1)$ and $(5, -5)$ on one line?
3. The line through $(-2, 3)$ with the slope $-\tfrac{1}{2}$ passes through a point with the first coordinate 4. Find the point.
4. In the proof of @thm:slp-same, why can we assume that both runs are positive?
:::
