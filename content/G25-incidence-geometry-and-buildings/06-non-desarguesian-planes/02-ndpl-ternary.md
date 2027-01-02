---
title: Coordinates for each plane
---

In the plane of Section 6.1 the points off one line are pairs, and the other lines are graphs $y = m \circ x + b$. Each plane has coordinates of this kind. The price is that the sum and the product disappear as separate operations. What remains is one operation of three variables: $T(m, x, b)$ is the height of the line with slope $m$ and intercept $b$ above $x$.

## Reading coordinates from a plane

Let $\Pi$ be a projective plane. Choose four points $O$, $X$, $Y$, $J$ of which no three lie on one line. We think of $l_\infty = XY$ as the line at infinity, of $O$ as the origin, of $X$ and $Y$ as the directions of the two axes, and of $J$ as the point $(1, 1)$. The line $OJ$ meets $l_\infty$ in a point $U$. We have $U \ne X$, since otherwise $O$, $J$, $X$ lie on one line, and $U \ne Y$ in the same way.

*The set $R$.* Let $R$ be the set of the points of $OJ$ other than $U$. We write $0$ for $O$ and $1$ for $J$. So $R$ is a set with two different elements $0$ and $1$. Nothing in this set is a number yet.

*Points off $l_\infty$.* Let $P$ be a point that is not on $l_\infty$. The line $PY$ is not $l_\infty$, so it meets $OJ$ in one point. This point is not $U$, since a line through $U$ and $Y$ is $l_\infty$. We call it $a$. In the same way $PX$ meets $OJ$ in a point $b$ of $R$. We write $P = (a, b)$. Conversely, let $a, b \in R$. The line through $a$ and $Y$ and the line through $b$ and $X$ are different, since a line through $X$ and $Y$ is $l_\infty$. They meet in one point, and this point is not on $l_\infty$, since the two lines meet $l_\infty$ in $Y$ and in $X$. So $P \mapsto (a, b)$ is a bijection from the points off $l_\infty$ to $R^2$. The point $a$ of $OJ$ gets the coordinates $(a, a)$, so $O = (0, 0)$ and $J = (1, 1)$.

*Vertical lines.* A line $k \ne l_\infty$ through $Y$ meets $OJ$ in a point $c \in R$. Its points off $l_\infty$ are the points $(c, y)$ with $y \in R$. We write $[c]$ for this line and call it the line $x = c$.

*Points at infinity.* Let $P \ne Y$ be a point of $l_\infty$. The line $OP$ is not $[1]$, since $[1]$ meets $l_\infty$ in $Y$. So $OP$ meets $[1]$ in a point off $l_\infty$, and this point is $(1, m)$ for one $m \in R$. We write $P = (m)$, and $Y = (\infty)$. Conversely, for each $m \in R$ the line through $O$ and $(1, m)$ is not $[0]$, since $(1, m)$ is not on $[0]$. So it meets $l_\infty$ in a point other than $Y$. So $m \mapsto (m)$ is a bijection from $R$ to the points of $l_\infty$ other than $Y$. Each point $P \ne X$ of the line $OX$ has $PX = OX$, so its second coordinate is $0$. So $OX$ meets $[1]$ in $(1, 0)$, and $X = (0)$. The line $OU$ is $OJ$, and it meets $[1]$ in $J = (1, 1)$, so $U = (1)$.

*Other lines.* Let $k$ be a line that does not pass through $Y$. Then $k \ne l_\infty$. It meets $l_\infty$ in a point $(m)$, and it meets $[0]$ in a point $(0, b)$. The line $k$ is the line through these two points, and we write $k = [m, b]$. Conversely, for $m, b \in R$ the line through $(m)$ and $(0, b)$ does not pass through $Y$. So $(m, b) \mapsto [m, b]$ is a bijection from $R^2$ to the lines that do not pass through $Y$.

*The operation.* Let $m, x, b \in R$. The line $[m, b]$ meets $[x]$ in one point. This point is not $Y$, since $Y$ is not on $[m, b]$, and so it is not on $l_\infty$. So it is $(x, y)$ for one $y \in R$, and we define $T(m, x, b) = y$. Then
$$ [m, b] = \{ (x, T(m, x, b)) : x \in R \} \cup \{ (m) \} . $$ {#eq:ndpl-line}
@fig:ndpl-ternary shows how to read $T(m, x, b)$ from the plane.

::: figure fig:ndpl-ternary {fig=g25-ndpl-ternary width=0.8}
How $T(m, x, b)$ is read from a plane. The line $[m, b]$ joins the point $(m)$ at infinity to the point $(0, b)$ of the $y$-axis. It meets the vertical line $[x]$ in the point $(x, y)$, and $y = T(m, x, b)$. The line through $O$ and $(m)$ meets $[1]$ in $(1, m)$. The coordinates of a point are read on the line $OJ$ along the lines through $Y$ and through $X$.
:::

## Planar ternary rings

::: definition def:ndpl-ternary (Planar ternary ring) {lean="none: Mathlib has no ternary rings; the tie waits for Math3/G25/Ch06NonDesarguesianPlanes.lean"}
A **planar ternary ring** is a set $R$ with two different elements $0$ and $1$ and a map $T \colon R^3 \to R$ with the following five properties, for all elements named.

1. $T(0, x, b) = b$ and $T(m, 0, b) = b$.
2. $T(1, x, 0) = x$ and $T(m, 1, 0) = m$.
3. If $m \ne m'$, then for all $b$, $b'$ there is exactly one $x$ with $T(m, x, b) = T(m', x, b')$.
4. For all $m$, $x$, $y$ there is exactly one $b$ with $T(m, x, b) = y$.
5. If $x \ne x'$, then for all $y$, $y'$ there is exactly one pair $(m, b)$ with $T(m, x, b) = y$ and $T(m, x', b) = y'$.
:::

Rule 1 says that lines of slope $0$ are horizontal and that $b$ is the intercept. Rule 2 says that $[1, 0]$ is the diagonal $OJ$ and that $(m)$ is found on $[1]$. Rule 3 says that two lines of different slopes meet once. Rule 4 says that one line of a given slope passes through a given point, and rule 5 that two points with different $x$ have one line. For a division ring $D$ the map $T(m, x, b) = m x + b$ satisfies all five rules.

::: theorem thm:ndpl-ternary (Planes and planar ternary rings) {lean="none: this library has not stated it yet"}
1. Let $\Pi$ be a projective plane with four points $O$, $X$, $Y$, $J$ of which no three lie on one line. Then the set $R$ and the map $T$ defined above form a planar ternary ring, and the lines of $\Pi$ are the sets @eq:ndpl-line, the lines $[c]$ and $l_\infty$.
2. Let $(R, T)$ be a planar ternary ring. Take as points the pairs $(x, y) \in R^2$, the symbols $(m)$ for $m \in R$, and one symbol $(\infty)$. Take as lines the sets @eq:ndpl-line for $m, b \in R$, the sets $[c] = \{ (c, y) : y \in R \} \cup \{ (\infty) \}$ for $c \in R$, and $l_\infty = \{ (m) : m \in R \} \cup \{ (\infty) \}$. This is a projective plane $\Pi(R, T)$. With $O = (0, 0)$, $X = (0)$, $Y = (\infty)$ and $J = (1, 1)$, the construction of part 1 gives back $R$ and $T$.
:::

The proof has this plan.

1. Part 1: each rule is a statement on joins or meets in $\Pi$, read in coordinates.
2. Part 2, P1: two points lie on one line, in the four cases of their positions.
3. Part 2, P2: two lines meet once, in the cases of their types.
4. Part 2, P3 and the last claim: four points, and the construction read in $\Pi(R, T)$.

::: proof
*Part 1.* The description of the lines was shown above. We check the five rules.

Rule 1. The line $[0, b]$ passes through $X = (0)$ and through $(0, b)$. Each point $P$ on it has $PX = [0, b]$, and this line meets $OJ$ in the point $b$, since $(0, b)$ is on it. So each point of $[0, b]$ off $l_\infty$ has the second coordinate $b$, and $T(0, x, b) = b$. The line $[m, b]$ meets $[0]$ in $(0, b)$ by definition, so $T(m, 0, b) = b$.

Rule 2. The line $[1, 0]$ passes through $U = (1)$ and $O$, so it is $OJ$, and its points are the points $(x, x)$. So $T(1, x, 0) = x$. The line $[m, 0]$ is the line through $O$ and $(m)$, and it contains $(1, m)$ by the definition of $(m)$. So $T(m, 1, 0) = m$.

Rule 3. Let $m \ne m'$. The lines $[m, b]$ and $[m', b']$ are different, since they meet $l_\infty$ in $(m) \ne (m')$. They have exactly one common point, and it is not on $l_\infty$. An $x$ with $T(m, x, b) = T(m', x, b')$ gives the common point $(x, T(m, x, b))$. So there is exactly one such $x$.

Rule 4. The point $(x, y)$ and the point $(m)$ have one line. It does not pass through $Y$, since a line through $(m)$ and $Y$ is $l_\infty$, and $(x, y)$ is not on $l_\infty$. So it is $[m, b]$ for exactly one $b$, and $T(m, x, b) = y$ holds exactly for this $b$.

Rule 5. Let $x \ne x'$. The points $(x, y)$ and $(x', y')$ are different and have one line. It does not pass through $Y$, since the points of a line $[c]$ have the same first coordinate. So it is $[m, b]$ for exactly one pair, and the two equations hold exactly for this pair.

*Part 2, P1.* Each line $[m, b]$ has exactly one point with a given first coordinate, and exactly one point on $l_\infty$. Let $P \ne Q$ be points.

- $P = (x, y)$ and $Q = (x', y')$. If $x = x'$, then $[x]$ contains both, and no other line does: $l_\infty$ contains neither, $[c]$ with $c \ne x$ contains neither, and $[m, b]$ contains at most one of them. If $x \ne x'$, then no line $[c]$ and not $l_\infty$ contains both, and $[m, b]$ contains both for exactly one pair $(m, b)$ by rule 5.
- $P = (x, y)$ and $Q = (m)$. The lines $[c]$ and $l_\infty$ do not contain both. The line $[m', b]$ contains $(m)$ only if $m' = m$, and $[m, b]$ contains $(x, y)$ for exactly one $b$ by rule 4.
- $P = (x, y)$ and $Q = (\infty)$. Only $[x]$ contains both.
- $P$ and $Q$ both on $l_\infty$. Only $l_\infty$ contains both, since each other line has one point on $l_\infty$.

*Part 2, P2.* Let $k \ne k'$ be lines.

- $[m, b]$ and $[m', b']$ with $m \ne m'$. They have no common point on $l_\infty$, and exactly one common point $(x, y)$ by rule 3.
- $[m, b]$ and $[m, b']$ with $b \ne b'$. They have the common point $(m)$. A common point $(x, y)$ would give two values of $b$ with $T(m, x, b) = y$, against rule 4.
- $[m, b]$ and $[c]$. The common point is $(c, T(m, c, b))$. On $l_\infty$ they have $(m) \ne (\infty)$.
- $[c]$ and $[c']$ with $c \ne c'$: only $(\infty)$. $[m, b]$ and $l_\infty$: only $(m)$. $[c]$ and $l_\infty$: only $(\infty)$.

*Part 2, P3.* Take $(0, 0)$, $(1, 1)$, $(0)$ and $(\infty)$. By rules 1 and 2 the line through $(0, 0)$ and $(1, 1)$ is $[1, 0]$, the line through $(0, 0)$ and $(0)$ is $[0, 0]$, and the line through $(1, 1)$ and $(0)$ is $[0, 1]$. The lines through $(\infty)$ and one of the other points are $[0]$, $[1]$ and $l_\infty$. Since $0 \ne 1$, none of these six lines contains a third of the four points.

*Part 2, the construction.* The line through $(0, 0)$ and $(1, 1)$ is $[1, 0] = \{ (x, x) \} \cup \{ (1) \}$, and $U = (1)$. We name the point $(x, x)$ by $x$. Let $P = (a, b)$. The line $PY$ is $[a]$, and it meets $[1, 0]$ in $(a, a)$. The line $PX$ is $[0, b]$ by rule 1, and it meets $[1, 0]$ in $(b, b)$, since $T(0, b, b) = b$. So the coordinates of $P$ are $(a, b)$ again. The line through $O$ and $(m)$ is $[m, 0]$, and it meets $[1]$ in $(1, T(m, 1, 0)) = (1, m)$. So the point $(m)$ keeps its name. The line through $(m)$ and $(0, b)$ is $[m, b]$, since $T(m, 0, b) = b$, so the lines keep their names, and the new operation is $T$.
:::

So a plane is the same thing as a planar ternary ring, once four points are chosen. Different choices can give planar ternary rings that are not isomorphic, and their laws can differ. Section 6.9 sorts planes by properties that do not depend on such a choice.

For a division ring $D$ and $T(m, x, b) = m x + b$, the plane $\Pi(D, T)$ is $\mathbf{P}^2(D)$. The point $(x, y)$ is $[x : y : 1]$, the point $(m)$ is $[1 : m : 0]$, and $(\infty)$ is $[0 : 1 : 0]$. The line $[m, b]$ has the coordinate row $(m, -1, b)$, since the scalars of $D^3$ act on the right and $m x - y + b = 0$.

## Moulton's plane in coordinates

::: example ex:ndpl-moulton (The ternary operation of Moulton's plane)
Moulton's plane of Chapter 1 bends the lines of negative slope at the $x$-axis, by @eq:plax-bent. Exchange the two coordinates of each point. Then the lines are bent at the $y$-axis. The line $y = m(x - a)$ above the axis and $y = \frac{m}{2}(x - a)$ below it becomes $x = m(y - a)$ for $x \ge 0$ and $x = \frac{m}{2}(y - a)$ for $x \le 0$. With $s = 1/m < 0$ this is $y = s x + a$ for $x \ge 0$ and $y = 2 s x + a$ for $x \le 0$. The lines of slope $m \ge 0$ become the vertical lines and the lines of positive slope, and the vertical lines become the horizontal lines.

Take $O = (0, 0)$, $J = (1, 1)$, and the points at infinity of the horizontal and of the vertical lines as $X$ and $Y$. The line $OJ$ is $y = x$, the lines through $Y$ are vertical, and the lines through $X$ are horizontal. So the coordinates of a point are its usual coordinates. The line through $O$ in the direction $(m)$ meets $x = 1$ in $(1, m)$, so $m$ is the slope on the right of the $y$-axis. So
$$ T(m, x, b) = \begin{cases} 2 m x + b & \text{if } m < 0 \text{ and } x < 0, \\ m x + b & \text{otherwise}. \end{cases} $$ {#eq:ndpl-moulton}
Here $T(m, x, b) = T(m, x, 0) + b$ with the usual sum. With $m \circ x = T(m, x, 0)$ we get $(-1) \circ (1 + (-1)) = 0$, but $(-1) \circ 1 + (-1) \circ (-1) = -1 + 2 = 1$. So the left distributive law fails. @exr:ndpl-moulton-laws asks which other laws fail.
:::

The example shows a planar ternary ring in which $T(m, x, b)$ is the sum of a product and $b$. Such a ring is called linear. A linear ring need not give a plane in which the figure of Desargues closes, and Section 6.3 finds the laws that matter.

::: check chk:ndpl-ternary
1. In $\Pi(R, T)$, which line joins $(m)$ and $(\infty)$, and which point do $[m, b]$ and $[0]$ have in common?
2. In the proof of part 1, rule 5, why can the line through $(x, y)$ and $(x', y')$ not pass through $Y$?
3. In Moulton's plane with @eq:ndpl-moulton, find the line through $(-1, 0)$ and $(1, -3)$.
:::
