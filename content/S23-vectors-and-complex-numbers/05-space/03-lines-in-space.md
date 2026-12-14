---
title: Lines in space
---

A plane takes off and climbs in a straight line. A controller on the ground knows its place now and its velocity, and wants to know where it will be in five minutes. This is the problem of the ship in Chapter 4, with a height added. The vector equation of a line answers it in space too. But in space two lines have more ways to lie, and an air route can pass over a road without meeting it.

## The vector equation in space

The vector equation of Chapter 4 does not mention the plane. So it works in space without change: the line through $A$ along a nonzero vector $\mathbf{d}$ is the set of the points with
$$ \mathbf{r} = \mathbf{a} + t\mathbf{d}, \qquad t \text{ a real number}, $$
now with vectors of three components. In components it gives three parametric equations:
$$ x = a_1 + t d_1, \qquad y = a_2 + t d_2, \qquad z = a_3 + t d_3. $$ {#eq:space-line}
The results of Section 1 of Chapter 4 hold with the same proofs. The line through $A$ and $B$ is $\mathbf{r} = \mathbf{a} + t(\mathbf{b} - \mathbf{a})$, and two equations describe the same line exactly as in @prop:line-same-line. The closest point of a line, @prop:line-foot, also holds in space; its proof uses only dot products and Pythagoras.

::: example ex:space-line-two-points
The line through $A = (3, 0, 1)$ and $B = (1, 4, 3)$ has the direction $\mathbf{d} = \mathbf{b} - \mathbf{a} = (-2, 4, 2)$, so
$$ \mathbf{r} = (3, 0, 1) + t(-2, 4, 2). $$
The value $t = \tfrac{1}{2}$ gives the midpoint $M = (2, 2, 2)$. Is the point $(5, -4, 0)$ on the line? From $x = 5$ we get $t = -1$, and then $y = -4$ and $z = -1$. The third number is not $0$, so the point is not on the line. In space, one equation fixes $t$, and the other two must both agree.
:::

@fig:space-line shows the line with its shadow on the floor. The shadow helps the eye: a point of the line is straight above its shadow, at the height $z$.

::: figure fig:space-line {fig=s23-space-line width=0.55}
The line through $A = (3, 0, 1)$ and $B = (1, 4, 3)$, with the midpoint $M = (2, 2, 2)$. Its shadow on the floor and the dashed vertical segments show the height of each point.
:::

A line in space has no equation of the form $n_1 x + n_2 y + n_3 z = c$. One such equation describes a plane, as @sec:planes shows, and a line needs two of them.

## Two lines in space

In a classroom, the edge where the front wall meets the ceiling and an edge in a back corner from the floor to the ceiling do not meet. They are not parallel either: one is level, and the other is vertical. Such lines do not exist in the plane.

::: definition def:skew-lines (Skew lines)
Two lines in space are **skew lines** when they are not parallel and have no common point.
:::

::: lean def:skew-lines
:::

::: theorem thm:space-two-lines (Two lines in space)
Let $\ell$ be the line $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ and $m$ the line $\mathbf{r} = \mathbf{b} + s\mathbf{e}$ in space. Exactly one of the following holds.

(a) The lines meet in exactly one point; then $\mathbf{d}$ and $\mathbf{e}$ are not parallel.

(b) The lines are parallel: $\mathbf{d}$ and $\mathbf{e}$ are parallel, and the lines are the same line or have no common point.

(c) The lines are skew.
:::

::: proof
If $\mathbf{d}$ and $\mathbf{e}$ are parallel, the proof of part (b) of @thm:lines-meet-plane works word for word, since it uses no components. This gives case (b).

Now let $\mathbf{d}$ and $\mathbf{e}$ be not parallel. Suppose the lines had two different common points $P$ and $Q$. Then $\overrightarrow{PQ}$ would be a multiple of $\mathbf{d}$, since $P$ and $Q$ are on $\ell$, and a multiple of $\mathbf{e}$, since they are on $m$. Two nonzero multiples of $\mathbf{d}$ and $\mathbf{e}$ that are equal would make $\mathbf{d}$ and $\mathbf{e}$ parallel. So the lines have at most one common point. If they have one, we are in case (a); if they have none, the lines are skew, case (c). The three cases exclude each other by their definitions.
:::

::: lean thm:space-two-lines
:::

The box above shows the theorem as the proof assistant Lean states it.

@fig:space-skew shows the three cases with edges of a cube. Skew lines are the normal case in space. If you choose two lines at random, they are almost always skew.

::: figure fig:space-skew {fig=s23-space-skew width=0.95}
The line $\ell$ along an edge of a cube, and a second line $m$ along another edge. (a) $m$ meets $\ell$ at a corner. (b) $m$ is parallel to $\ell$. (c) $m$ is not parallel to $\ell$ and does not meet it: the lines are skew.
:::

To decide which case holds, first compare the directions. If they are not parallel, solve $\mathbf{a} + t\mathbf{d} = \mathbf{b} + s\mathbf{e}$. This is three equations with two unknowns $t$ and $s$. Solve two of them, and check the third.

::: example ex:space-meet-or-skew
Let $\ell$ be $\mathbf{r} = (1, 2, 0) + t(1, -1, 2)$ and $m$ be $\mathbf{r} = (2, 0, 1) + s(0, 1, 1)$. The directions are not parallel. The equations are
$$ 1 + t = 2, \qquad 2 - t = s, \qquad 2t = 1 + s. $$
The first two give $t = 1$ and $s = 1$. The third equation holds: $2 = 2$. So the lines meet at $(2, 1, 2)$.

Now move $m$ down by one unit, to $\mathbf{r} = (2, 0, 0) + s(0, 1, 1)$. The first two equations give $t = 1$ and $s = 1$ again, but the third reads $2 = 1$. So the lines have no common point, and they are skew.
:::

::: pitfall pit:space-not-parallel (Lines that do not meet need not be parallel)
In the plane, two lines without a common point are parallel. In space this is false, as @fig:space-skew (c) shows. To prove that two lines in space are parallel, show that their direction vectors are parallel. To prove that they meet, find the common point and check it in all three equations.
:::

::: check chk:lines-in-space
1. Write a vector equation of the line through $(1, 0, 2)$ and $(3, 1, -1)$. Is $(7, 3, -7)$ on it?
2. Are the lines $\mathbf{r} = t(1, 2, 3)$ and $\mathbf{r} = (1, 0, 0) + s(-2, -4, -6)$ the same, parallel, meeting or skew?
3. Name two edges of the unit cube, by their end points, that lie on skew lines.
:::
