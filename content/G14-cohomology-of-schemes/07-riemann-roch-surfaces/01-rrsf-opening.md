---
title: A curve that cannot move
---

## Lines in the plane and on a cubic surface

Two different lines in the plane meet in one point. We can turn a line $L$ into another line $L'$, and the number of points in $L \cap L'$ is always $1$. So it is natural to say that $L$ meets itself once, and to write $L \cdot L = 1$.

Let $S$ be a smooth cubic surface in $\mathbb{P}^3$ over an algebraically closed field. It contains exactly $27$ lines (@thm:cubs-27). A family of lines on $S$ would contain infinitely many, so no line on $S$ moves. Can we still give a value to $L \cdot L$?

Let us suppose that there is a number $C \cdot D$ for any two curves on $S$, with three properties. It counts the common points when $C$ and $D$ cross without contact. It is additive in $C$ and in $D$. And it does not change when we replace a plane section by another one.

Let $H$ be the section of $S$ by a plane that does not contain $L$. The plane meets $L$ in one point, so $H \cdot L = 1$. Some plane through $L$ cuts $S$ in three different lines $L$, $L'$ and $L''$ (@thm:cubs-five-planes). Each of $L'$ and $L''$ meets $L$ in one point (@fig:rrsf-triangle). So
$$ 1 = H \cdot L = L \cdot L + L' \cdot L + L'' \cdot L = L \cdot L + 1 + 1 , $$
and $L \cdot L = -1$.

::: figure fig:rrsf-triangle {fig=g14-rrsf-triangle width=0.95}
A plane that cuts a smooth cubic surface in three lines. A second plane meets the first one in the dashed line, and its section $H$ meets each of the three lines in one point. The three numbers in the row of $L$ add up to $H \cdot L = 1$.
:::

How can a curve meet itself in $-1$ points? No set of points has $-1$ elements. But an Euler characteristic can be negative, and this is the way out. For two curves without a common component the number of common points is an Euler characteristic. The formula for it makes sense for any two line bundles, also for a line bundle and itself.

The sign has a meaning too. If $L$ could move on $S$ to another curve $L_1$, then $L \cdot L = L \cdot L_1$ would count points and would not be negative. So $L \cdot L = -1$ proves that $L$ is rigid, and @cor:blw-negative says the same for the plane with some points blown up.

::: check chk:rrsf-opening

1. A plane through a line $L \subset S$ cuts $S$ in $L$ and a smooth conic $Q$. With the three properties, find $L \cdot Q$ and $Q \cdot Q$. Does $Q$ move?
2. The tangent plane at a point of a smooth quadric surface cuts it in two lines $L$ and $M$. Find $L \cdot L$.
3. Suppose that a plane section of a smooth surface of degree $d$ in $\mathbb{P}^3$ consists of $d$ different lines, and that no three of them have a common point. What is $L \cdot L$ for such a line?
:::
