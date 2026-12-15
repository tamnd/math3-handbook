---
title: The distance between two points
---

In S10 you found the distance between two points on one grid line (@prop:quad-distance). The points $(a, b)$ and $(c, b)$ are on one horizontal line, and their distance is $|a - c|$. The points $(a, b)$ and $(a, d)$ are on one vertical line, and their distance is $|b - d|$. Now the two points can be anywhere in the plane.

## A right triangle on the grid

Take two points $A(x_1, y_1)$ and $B(x_2, y_2)$. The small numbers 1 and 2 under the letters tell which point the coordinate belongs to. Go from $A$ along the horizontal line until you are under or over $B$. You stop at the corner $C(x_2, y_1)$, as in @fig:dist-legs.

::: figure fig:dist-legs {fig=s12-dist-legs width=0.55}
The points $A(x_1, y_1)$ and $B(x_2, y_2)$, and the corner $C(x_2, y_1)$. The leg $AC$ is horizontal and the leg $CB$ is vertical, so the angle at $C$ is a right angle.
:::

The segment $AC$ is horizontal and the segment $CB$ is vertical. So the triangle $ACB$ has a right angle at $C$, and $AB$ is its hypotenuse. By @prop:quad-distance, the legs are
$$
AC = |x_2 - x_1|, \qquad CB = |y_2 - y_1| .
$$
The Pythagorean theorem gives $AB^2 = AC^2 + CB^2$. The square of a number and the square of its absolute value are the same, so we can drop the bars.

::: theorem thm:dist-formula (The distance formula)
The distance between the points $A(x_1, y_1)$ and $B(x_2, y_2)$ is
$$
AB = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} .
$$
:::

::: proof
If $x_1 = x_2$ or $y_1 = y_2$, the two points are on one grid line. Then one of the two squares is 0, and the formula gives $|y_2 - y_1|$ or $|x_2 - x_1|$, as in @prop:quad-distance.

In the other case, the corner $C(x_2, y_1)$ is different from $A$ and from $B$. The segment $AC$ is on the horizontal line $y = y_1$, and the segment $CB$ is on the vertical line $x = x_2$. These lines are perpendicular, so the triangle $ACB$ has a right angle at $C$. By @prop:quad-distance, $AC = |x_2 - x_1|$ and $CB = |y_2 - y_1|$. By @thm:pyth-theorem,
$$
AB^2 = |x_2 - x_1|^2 + |y_2 - y_1|^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2 .
$$
The length $AB$ is positive, so it is the positive root of this number.
:::

The formula is the **distance formula**. In words: subtract the first coordinates, subtract the second coordinates, square the two differences, add, and take the root. The order of the points does not matter. For example, $(x_1 - x_2)^2 = (x_2 - x_1)^2$, because a number and its opposite have the same square.

::: example ex:dist-first (The first distances)
Find the distance between the points.

1. $O(0, 0)$ and $P(3, 4)$
2. $A(-4, -3)$ and $B(1, 9)$
3. $K(2, -1)$ and $L(4, 2)$

Solution.

1. $OP = \sqrt{(3 - 0)^2 + (4 - 0)^2} = \sqrt{9 + 16} = \sqrt{25} = 5$. This answers the question of S10: the point $(3, 4)$ is 5 units from the origin.
2. The differences are $1 - (-4) = 5$ and $9 - (-3) = 12$. So $AB = \sqrt{25 + 144} = \sqrt{169} = 13$. @fig:dist-example shows the right triangle.
3. The differences are $4 - 2 = 2$ and $2 - (-1) = 3$. So $KL = \sqrt{4 + 9} = \sqrt{13} \approx 3.61$. The exact answer is $\sqrt{13}$, a number that is not a fraction.
:::

::: figure fig:dist-example {fig=s12-dist-example width=0.5}
The points $A(-4, -3)$ and $B(1, 9)$, with the corner $C(1, -3)$. The legs are 5 and 12, and the hypotenuse is 13.
:::

Now the question of the chapter has an answer. For $H(-3, 1)$ and $S(9, 6)$, the differences are $9 - (-3) = 12$ and $6 - 1 = 5$. So $HS = \sqrt{144 + 25} = \sqrt{169} = 13$, and the boat goes 13 km.

::: pitfall pit:dist-signs (The square of a negative difference)
A learner finds the distance between $(-2, 5)$ and $(3, -7)$ and writes $(3 - 2)^2 + (-7 - 5)^2$. The first difference is wrong: $3 - (-2) = 5$, not 1. Put each negative coordinate in brackets before you subtract. The second difference is $-12$, and its square is $(-12)^2 = 144$, not $-144$. A squared difference is never negative. The right answer is $\sqrt{25 + 144} = 13$.
:::

## The distance from the origin

When one of the points is the origin $O(0, 0)$, the formula becomes shorter. @fig:dist-origin shows the point $P(x, y)$ and its foot $F(x, 0)$ on the $x$-axis.

::: figure fig:dist-origin {fig=s12-dist-origin width=0.45}
The point $P(x, y)$, the origin $O$ and the foot $F(x, 0)$. The right triangle $OFP$ has the legs $|x|$ and $|y|$, so $OP = \sqrt{x^2 + y^2}$.
:::

::: proposition prop:dist-origin (Distance from the origin)
The distance from the origin $O(0, 0)$ to the point $P(x, y)$ is
$$
OP = \sqrt{x^2 + y^2} .
$$
:::

::: proof
Put $A = O$ and $B = P$ in @thm:dist-formula: $OP = \sqrt{(x - 0)^2 + (y - 0)^2} = \sqrt{x^2 + y^2}$.
:::

For example, the point $(-5, 12)$ has the distance $\sqrt{25 + 144} = 13$ from the origin. The point $(1, 1)$ has the distance $\sqrt{2}$, the diagonal of a square with the side 1 from Chapter 8.

::: check chk:dist-two-points
1. Find the distance between $(1, 2)$ and $(9, 17)$.
2. Find the distance between $(-3, 4)$ and $(2, -8)$.
3. Find the distance from the origin to $(-6, -8)$ and to $(2, 3)$. Give exact answers.
4. A learner says that the distance between $(0, 0)$ and $(2, 2)$ is 4. Explain the error.
:::
