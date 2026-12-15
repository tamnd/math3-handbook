---
title: Lines and slopes
---

In S14 a line got an equation $y = mx + b$, and its slope $m$ was the rise divided by the run. That volume showed with similar triangles that the slope does not depend on the two points we choose, and it found the slopes of perpendicular lines with a quarter turn. This section proves the same facts from @sec:cop-axes. We write the equation as $y = mx + k$, because later sections use the letter $b$ for a coordinate.

## The equation of a line

::: proposition prop:cop-line (The equation of a line)
(a) A vertical line is the set of the points $(x, y)$ with $x = a$, for one number $a$.

(b) Let $\ell$ be a line that is not vertical. Any two different points $(x_1, y_1)$ and $(x_2, y_2)$ of $\ell$ have $x_1 \ne x_2$, and the quotient
$$ m = \frac{y_2 - y_1}{x_2 - x_1} $$
is the same for all such pairs. It is the slope of $\ell$. There is a number $k$ such that $\ell$ is the set of the points with $y = mx + k$.

(c) Conversely, for any numbers $m$ and $k$, the points with $y = mx + k$ form a line that is not vertical.
:::

::: proof
Part (a) is @lem:cop-vertical.

(b) First we show that $\ell$ meets each vertical line $v$ at exactly one point. It meets $v$ at most once, since $\ell \ne v$ (@thm:prf-lines-meet-once). Suppose that $\ell$ and $v$ are parallel. The $x$-axis is perpendicular to $v$, so by @cor:pll-perp-to-parallel it meets $\ell$ and is perpendicular to it. Then $\ell$ is vertical, which is false. So $\ell$ meets $v$. Thus for each number $x$ the line $\ell$ has exactly one point with this $x$-coordinate, and two different points of $\ell$ have different $x$-coordinates.

Now take three different points $P_1$, $P_2$, $P_3$ of $\ell$. By the ruler axiom on $\ell$, one of them is between the other two; number them so that $P_2$ is between $P_1$ and $P_3$. With $t = P_1 P_2 / P_1 P_3$, @prop:cop-section gives $x_2 - x_1 = t(x_3 - x_1)$ and $y_2 - y_1 = t(y_3 - y_1)$, and also $x_3 - x_2 = (1 - t)(x_3 - x_1)$ and $y_3 - y_2 = (1 - t)(y_3 - y_1)$. So the pairs $P_1 P_2$, $P_2 P_3$ and $P_1 P_3$ give the same quotient. Now take any two pairs $PQ$ and $RS$ of points of $\ell$. The triples $P, Q, R$ and $Q, R, S$ show that $PQ$, $QR$ and $RS$ give the same quotient; if two of the points are the same, one triple is enough. So all pairs give the same number $m$.

Fix a point $(x_0, y_0)$ of $\ell$, and let $k = y_0 - m x_0$. Each point $(x, y)$ of $\ell$ has $y - y_0 = m(x - x_0)$, so $y = mx + k$. Conversely, let $y = mx + k$. The point of $\ell$ with the $x$-coordinate $x$ has the $y$-coordinate $mx + k = y$, so it is the point $(x, y)$, and $(x, y)$ lies on $\ell$.

(c) The points $(0, k)$ and $(1, m + k)$ lie on different vertical lines, so the line through them is not vertical. By (b) its slope is $\frac{(m + k) - k}{1 - 0} = m$, and its equation is $y = mx + k$, since it passes through $(0, k)$. So the points with $y = mx + k$ are the points of this line.
:::

A vertical line has no slope, because the run $x_2 - x_1$ is 0. Each line has an equation $px + qy = r$ with $p$ and $q$ not both 0: for $x = a$ take $p = 1$ and $q = 0$, and for $y = mx + k$ take $p = -m$ and $q = 1$.

## Parallel and perpendicular lines

::: theorem thm:cop-parallel (Parallel lines have equal slopes)
Two different lines that are not vertical are parallel exactly when they have the same slope. Two different vertical lines are parallel, and a vertical line meets each line that is not vertical.
:::

::: proof
Let the lines be $y = m_1 x + k_1$ and $y = m_2 x + k_2$. A common point has $m_1 x + k_1 = m_2 x + k_2$. If $m_1 = m_2$, then $k_1 \ne k_2$, because the lines are different, and the equation has no solution: the lines are parallel. If $m_1 \ne m_2$, the equation has the solution $x = \frac{k_2 - k_1}{m_1 - m_2}$, and the lines meet. The facts on vertical lines are in the proofs of @thm:cop-coordinates and @prop:cop-line.
:::

::: theorem thm:cop-perpendicular (Perpendicular lines)
Two lines that are not vertical, with the slopes $m_1$ and $m_2$, are perpendicular exactly when
$$ m_1 m_2 = -1 . $$
A vertical line is perpendicular exactly to the horizontal lines, the lines with the slope 0.
:::

::: proof
If $m_1 = m_2$, the lines are parallel or the same, so they are not perpendicular, and $m_1 m_2 = m_1^2 \ge 0$ is not $-1$. So let $m_1 \ne m_2$. By @thm:cop-parallel the lines meet at a point $P = (p, q)$. As in @fig:cop-slopes (b), let
$$ Q = (p + 1,\ q + m_1) , \qquad R = (p + 1,\ q + m_2) . $$
The point $Q$ lies on the first line, because it is one step to the right of $P$ and the slope is $m_1$, and $R$ lies on the second line. The points $Q$ and $R$ are on one vertical line, and $Q \ne R$. By @eq:cop-distance and @prop:cop-level-distance,
$$ PQ^2 = 1 + m_1^2 , \qquad PR^2 = 1 + m_2^2 , \qquad QR^2 = (m_1 - m_2)^2 = m_1^2 - 2 m_1 m_2 + m_2^2 . $$
So
$$ PQ^2 + PR^2 - QR^2 = 2 + 2 m_1 m_2 . $$
If $m_1 m_2 = -1$, this is 0, so $PQ^2 + PR^2 = QR^2$, and the angle $QPR$ is a right angle by the converse of Pythagoras (@thm:pyt-converse). If the lines are perpendicular, the angle $QPR$ is a right angle, so $PQ^2 + PR^2 = QR^2$ by the theorem of Pythagoras (@thm:pyt-similar), and $m_1 m_2 = -1$.

Let $v$ be a vertical line. Each horizontal line is perpendicular to it by @thm:cop-coordinates. Conversely, let $\ell \perp v$. The line $v$ is the $y$-axis or parallel to it, so $\ell$ is perpendicular to the $y$-axis (@cor:pll-perp-to-parallel), and $\ell$ is horizontal.
:::

::: figure fig:cop-slopes {fig=s16-cop-slopes width=0.8}
(a) Parallel lines with the slope $\tfrac12$: the slope triangles with the run 2 and the rise 1 are the same on both lines. (b) Lines through $P$ with the slopes $m_1$ and $m_2$. The points $Q$ and $R$ are one step to the right of $P$ on the two lines, and $QR$ is vertical, with the length $|m_1 - m_2|$.
:::

In S14 the number $-\frac{1}{m}$ was called the negative reciprocal of $m$, and the test was proved by turning a slope triangle through a right angle. Here the proof uses the theorem of Pythagoras and its converse. The two proofs rest on different facts and give the same test.

::: example ex:cop-foot (The distance from a point to a line)
Find the distance from the point $P = (6, 1)$ to the line $\ell$ with the equation $y = 2x - 1$.

The shortest segment from $P$ to $\ell$ is the perpendicular (@thm:iso-shortest). The line through $P$ perpendicular to $\ell$ has the slope $-\frac12$, so its equation is $y - 1 = -\frac12 (x - 6)$, or $x + 2y = 8$. The foot $F$ lies on both lines: $x + 2(2x - 1) = 8$ gives $x = 2$ and $y = 3$. So $F = (2, 3)$, and the distance is $PF = \sqrt{4^2 + 2^2} = 2\sqrt5 \approx 4.47$.
:::

## Enlargements

Chapter 6 studied similar triangles, and S12 made similar figures with an enlargement. With coordinates an enlargement is a short formula.

::: proposition prop:cop-enlargement (An enlargement in coordinates)
Let $k > 0$, and let the map $E$ take each point $(x, y)$ to $(kx, ky)$. Then $E(P) E(Q) = k \cdot PQ$ for all points $P$ and $Q$. So $E$ takes each triangle to a similar triangle with the ratio $k$, and each line to a parallel line or to the line itself.
:::

::: proof
By @eq:cop-distance, $E(P) E(Q)^2 = (k x_2 - k x_1)^2 + (k y_2 - k y_1)^2 = k^2 \cdot PQ^2$. A triangle $PQR$ goes to a triangle with the three sides $k$ times as long, so the two triangles are similar by the test SSS (@thm:smr-sss). The line $y = mx + c$ goes to the points $(kx, k(mx + c))$, which satisfy $Y = mX + kc$ with $X = kx$ and $Y = ky$: a line with the same slope. A vertical line $x = a$ goes to the vertical line $x = ka$.
:::

The point $O$ stays fixed, and each point $P$ moves along the ray $OP$ to $k$ times its distance from $O$. This is the enlargement with the centre $O$ and the factor $k$ of S12.

::: check chk:cop-lines
1. Find the slope and the equation of the line through $(-1, 4)$ and $(3, -4)$.
2. Are the lines $y = \frac23 x + 1$ and $3x + 2y = 5$ parallel, perpendicular or neither?
3. In the proof of @thm:cop-perpendicular, why do we need $m_1 \ne m_2$ before we choose $P$?
:::
