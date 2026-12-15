---
title: The midpoint of a segment
---

In Chapter 3 you found the [[midpoint]] of a segment with ruler and compasses (@sec:ruc-bisectors). In the coordinate plane, you can find it with arithmetic.

## On a number line

Start on a number line. The midpoint of the numbers 3 and 11 is 7, because $7 - 3 = 4$ and $11 - 7 = 4$. The number 7 is the mean of 3 and 11: $\frac{3 + 11}{2} = 7$. In the same way, the midpoint of $-5$ and $1$ is $\frac{-5 + 1}{2} = -2$. For any two numbers $p$ and $q$, the mean $m = \frac{p + q}{2}$ has the distance $\frac{|q - p|}{2}$ from each of them.

## In the plane

In the plane, take the mean of the first coordinates and the mean of the second coordinates. @fig:dist-midpoint shows why this gives the midpoint.

::: figure fig:dist-midpoint {fig=s12-dist-midpoint width=0.55}
The points $A(1, 1)$, $B(7, 5)$ and $M(4, 3)$. The right triangles $AKM$ and $MLB$ have the same legs 3 and 2, so $AM = MB$.
:::

::: theorem thm:dist-midpoint (The midpoint formula)
The midpoint of the segment from $A(x_1, y_1)$ to $B(x_2, y_2)$ is the point
$$
M\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right) .
$$
:::

::: proof
Write $d = AB$. From $A$ to $M$, the first coordinate changes by
$$
\frac{x_1 + x_2}{2} - x_1 = \frac{x_2 - x_1}{2} ,
$$
and the second coordinate changes by $\frac{y_2 - y_1}{2}$. Both differences are half of the differences from $A$ to $B$. So by @thm:dist-formula,
$$
AM = \sqrt{\frac{(x_2 - x_1)^2}{4} + \frac{(y_2 - y_1)^2}{4}} = \frac{1}{2}\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} = \frac{d}{2} .
$$
In the same way, $MB = \frac{d}{2}$. So $AM = MB$ and $AM + MB = d = AB$.

It remains to show that $M$ is on the segment $AB$. Suppose that $M$ is not on the line $AB$. Then $AMB$ is a triangle, and the triangle inequality (@thm:ruc-triangle-inequality) gives $AB < AM + MB$. This is false, because $AM + MB = AB$. Suppose that $M$ is on the line $AB$ but outside the segment. Then one of the points $A$ and $B$ is between $M$ and the other point, so $AM$ or $MB$ is longer than $AB$. This is false too, because both are $\frac{d}{2}$. So $M$ is on the segment $AB$, and $AM = MB$: it is the midpoint.
:::

The statement of @thm:dist-midpoint is the **midpoint formula**. In words: the midpoint has the mean of the two first coordinates and the mean of the two second coordinates.

::: example ex:dist-mid-first (Midpoint and length)
Find the midpoint and the length of the segment from $A(1, -2)$ to $B(4, 2)$.

Solution. The midpoint is
$$
M\left(\frac{1 + 4}{2}, \frac{-2 + 2}{2}\right) = M(2.5, 0) .
$$
It is on the $x$-axis, as @fig:dist-mid-example shows. The length is $AB = \sqrt{(4 - 1)^2 + (2 - (-2))^2} = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$.
:::

::: figure fig:dist-mid-example {fig=s12-dist-mid-example width=0.4}
The segment from $A(1, -2)$ to $B(4, 2)$ has the length 5 and the midpoint $M(2.5, 0)$ on the $x$-axis.
:::

The midpoint formula also works backwards. If you know one end and the midpoint, you can find the other end.

::: example ex:dist-other-end (The other end)
The segment $AB$ has the end $A(-3, 5)$ and the midpoint $M(1, 2)$. Find the end $B$.

Solution. Write $B(x, y)$. The midpoint formula gives $\frac{-3 + x}{2} = 1$ and $\frac{5 + y}{2} = 2$. So $-3 + x = 2$ and $5 + y = 4$, and $B = (5, -1)$. There is a shorter way to think about it. From $A$ to $M$, you go 4 to the right and 3 down. From $M$ to $B$, you go the same way again: $B = (1 + 4, 2 - 3) = (5, -1)$.
:::

In general, $B = (2m_1 - x_1, 2m_2 - y_1)$ when $A(x_1, y_1)$ is one end and $M(m_1, m_2)$ is the midpoint.

::: pitfall pit:dist-mid-subtract (Add, do not subtract)
A learner finds the midpoint of $(2, 8)$ and $(6, 2)$ as $\left(\frac{6 - 2}{2}, \frac{8 - 2}{2}\right) = (2, 3)$. This is half of the differences, which is a part of the length, not a point. The midpoint uses the sums: $\left(\frac{2 + 6}{2}, \frac{8 + 2}{2}\right) = (4, 5)$. Check that the answer is between the two ends in both coordinates.
:::

::: check chk:dist-midpoint
1. Find the midpoint of the segment from $(-4, 7)$ to $(10, -1)$.
2. Find the midpoint of the segment from $(0.5, 3)$ to $(2, -3)$.
3. The midpoint of $PQ$ is $(0, 0)$, and $P = (3, -7)$. Find $Q$.
:::
