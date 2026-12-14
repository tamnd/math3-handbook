---
title: Where two lines meet
---

Two roads cross at a junction, and a map maker needs the place of the junction. Two railway tracks run side by side and never cross. A road and a footpath may share the same strip for a while. In the plane, two lines show only these three cases: one common point, no common point, or all points common. In this section we prove this with vectors, and we find the common point.

## Three cases

A point lies on both lines $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ and $\mathbf{r} = \mathbf{b} + s\mathbf{e}$ when its position vector is $\mathbf{a} + t\mathbf{d}$ for some $t$ and also $\mathbf{b} + s\mathbf{e}$ for some $s$. So we must solve
$$ \mathbf{a} + t\mathbf{d} = \mathbf{b} + s\mathbf{e} $$ {#eq:lines-meet}
for the two numbers $t$ and $s$. Each solution gives a common point.

::: theorem thm:lines-meet-plane (Two lines in the plane)
Let $\ell$ be the line $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ and $m$ the line $\mathbf{r} = \mathbf{b} + s\mathbf{e}$ in the plane.

(a) If $\mathbf{d}$ and $\mathbf{e}$ are not parallel, the lines meet in exactly one point.

(b) If $\mathbf{d}$ and $\mathbf{e}$ are parallel, the lines are the same line or they have no common point.
:::

::: proof
(a) Write @eq:lines-meet as $t\mathbf{d} + (-s)\mathbf{e} = \mathbf{b} - \mathbf{a}$. By @thm:two-directions, there are unique numbers $t$ and $-s$ with this property, because $\mathbf{d}$ and $\mathbf{e}$ are not parallel. So there is exactly one solution $(t, s)$, and the two lines have exactly one common point.

(b) If $B$ lies on $\ell$, the two lines are the same by @prop:line-same-line. Suppose that $B$ is not on $\ell$, and that $\mathbf{e} = k\mathbf{d}$. If a solution $(t, s)$ of @eq:lines-meet existed, then $\mathbf{b} = \mathbf{a} + t\mathbf{d} - sk\mathbf{d} = \mathbf{a} + (t - sk)\mathbf{d}$, and $B$ would be on $\ell$. So there is no solution, and the lines have no common point.
:::

::: lean thm:lines-meet-plane
:::

The box above shows the theorem as the proof assistant Lean states it, in the library of this book that a computer has checked. You do not need it to read on.

@fig:line-three-cases shows the three cases. In case (b) we call the lines parallel, whether they are the same line or not.

::: figure fig:line-three-cases {fig=s23-line-three-cases width=0.95}
Two lines in the plane. (a) The directions are not parallel, and the lines meet in one point. (b) The directions are parallel, and the lines have no common point. (c) The directions are parallel, and the two equations give one line.
:::

## Finding the meeting point

In components, @eq:lines-meet is two equations, one for $x$ and one for $y$, with the two unknowns $t$ and $s$. Solve them as in the algebra volumes. Then put $t$ into the first line, and check with $s$ in the second line.

::: example ex:line-meet
Find the meeting point of the lines $\ell_1$: $\mathbf{r} = (1, 1) + t(2, 1)$ and $\ell_2$: $\mathbf{r} = (7, 1) + s(-1, 1)$.

The directions $(2, 1)$ and $(-1, 1)$ are not parallel, so the lines meet in one point. Equation @eq:lines-meet in components is
$$ 1 + 2t = 7 - s, \qquad 1 + t = 1 + s. $$
The second equation gives $s = t$. Then the first gives $1 + 2t = 7 - t$, so $t = 2$ and $s = 2$. The point is $(1, 1) + 2(2, 1) = (5, 3)$. Check: $(7, 1) + 2(-1, 1) = (5, 3)$. @fig:line-meet shows the two lines; both reach the meeting point with the parameter value 2.
:::

::: figure fig:line-meet {fig=s23-line-meet width=0.55}
The lines $\ell_1$ and $\ell_2$ meet at $(5, 3)$. Each line reaches this point with the parameter value $t = s = 2$.
:::

When one line has a vector equation and the other has an equation $n_1 x + n_2 y = c$, the work is shorter. Put the parametric equations of the first line into the equation of the second. You get one equation with one unknown.

::: example ex:line-meet-normal
Where does the path of the ship, $\mathbf{r} = (1, 1) + t(2, 1)$, meet the line $3x + 4y = 12$? Put $x = 1 + 2t$ and $y = 1 + t$ into the equation:
$$ 3(1 + 2t) + 4(1 + t) = 12, \qquad 7 + 10t = 12, \qquad t = \tfrac{1}{2}. $$
The meeting point is $(1, 1) + \tfrac{1}{2}(2, 1) = (2, 1.5)$, the point of @fig:line-normal-equation. If the ship starts at 12:00, it crosses this line at 12:05.

If the equation for $t$ has no solution, the lines do not meet. For example, the same path and the line $x - 2y = 3$ give $(1 + 2t) - 2(1 + t) = 3$, that is, $-1 = 3$. No value of $t$ solves it, so the lines are parallel and different. If the equation holds for every $t$, the path lies on the line.
:::

::: pitfall pit:line-same-parameter (Use two letters for two lines)
Two lines need two parameters with different names. With the lines of @ex:line-meet, if you write both with $t$, you must solve $1 + 2t = 7 - t$ and $1 + t = 1 + t$. The first equation gives $t = 2$, and here you are lucky. With the line $\mathbf{r} = (7, 1) + t(-1, 2)$ instead, the same mistake gives $1 + 2t = 7 - t$ and $1 + t = 1 + 2t$, so $t = 2$ and $t = 0$, and you would wrongly decide that the lines do not meet. The two parameters belong to two different lines and may have different values at the common point.
:::

For two ships, the same letter does make sense: there $t$ is the time for both. Two paths can cross although the ships never meet, because they pass the crossing at different times. @exr:line-two-ships asks for such a case.

::: check chk:intersections
1. Find the meeting point of $\mathbf{r} = (0, 0) + t(1, 1)$ and $\mathbf{r} = (4, 0) + s(-1, 1)$.
2. Do the lines $\mathbf{r} = (1, 0) + t(2, -1)$ and $\mathbf{r} = (0, 3) + s(-4, 2)$ meet?
3. Where does the line $\mathbf{r} = (0, 2) + t(1, 1)$ meet the line $x + 3y = 10$?
:::
