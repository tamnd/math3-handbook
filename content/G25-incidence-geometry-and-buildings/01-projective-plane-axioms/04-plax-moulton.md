---
title: Moulton's plane at last
---

G2 described the plane of Moulton and showed that a figure of Desargues stays open in it. It did not prove that the plane satisfies the axioms. We do this now. The points are those of $\mathbb{R}^2$. The lines are the vertical lines, the usual lines of slope $m \ge 0$, and for each $m < 0$ and each $a$ the bent line
$$ y = m (x - a) \ \text{ for } y \ge 0, \qquad y = \tfrac{m}{2} (x - a) \ \text{ for } y \le 0 . $$ {#eq:plax-bent}
We call $m$ the slope of the bent line. It is the slope of its upper half. The two halves meet in the point $(a, 0)$ of the $x$-axis.

Two points on the same side of the $x$-axis have a line through them as in the usual plane. The other case is a point above the axis and a point below it, with the upper one on the left. The line must bend somewhere between them, and we do not know where. One map settles all cases together.

::: theorem thm:plax-moulton (Moulton's plane is a plane) {lean="none: this library has not defined the plane of Moulton yet"}
1. The points and lines of Moulton's plane form an affine plane.
2. Its extended plane is a projective plane. In this projective plane the theorem of Desargues fails.
:::

::: proof
The plan: a map $\varphi$ of $\mathbb{R}^2$ stretches the lower half plane by the factor $2$. It turns the bent lines into usual lines. So the bent lines can be handled as usual lines.

Let $\psi(y) = y$ for $y \ge 0$ and $\psi(y) = 2y$ for $y \le 0$. This is a strictly increasing bijection of $\mathbb{R}$. Let $\varphi(x, y) = (x, \psi(y))$. A point $(x, y)$ is on the bent line @eq:plax-bent if and only if $\psi(y) = m(x - a)$. So $\varphi$ maps the bent lines onto the usual lines of negative slope, with the same $m$ and $a$, and it is a bijection between these two sets of lines.

*Two points.* Let $P = (x_1, y_1)$ and $Q = (x_2, y_2)$ be different points with $x_1 \le x_2$. If $x_1 = x_2$, then the vertical line is the only line through both, since each other line is the graph of a function. Let $x_1 < x_2$. The lines of slope $m \ge 0$ are graphs of functions that do not decrease, and the bent lines are graphs of strictly decreasing functions. If $y_1 \le y_2$, then no bent line contains both points, and exactly one usual line of slope $m \ge 0$ does. If $y_1 > y_2$, then only a bent line can contain both. We have $\psi(y_1) > \psi(y_2)$, so exactly one usual line through $\varphi(P)$ and $\varphi(Q)$ exists, and its slope is negative. So exactly one bent line contains $P$ and $Q$.

*Points on lines.* Each line has two points. The points $(0, 0)$, $(1, 0)$ and $(0, 1)$ are not on one line, since the line through the first two is $y = 0$.

*Parallels.* Let us give the vertical lines the slope $\infty$. Through a given point there is exactly one line of each slope. For a slope $m < 0$ we see this with $\varphi$. We show that two different lines have a common point if and only if their slopes are different. Then for a point $P$ not on a line $L$, the line through $P$ with the slope of $L$ is the only line through $P$ that misses $L$, and this is the parallel axiom.

Two different lines of the same slope miss each other. For $m < 0$ this follows with $\varphi$. Two lines with different slopes in $[0, \infty)$ meet, and so do two bent lines with different slopes, again with $\varphi$. A vertical line meets each other line, since each other line is the graph of a function on $\mathbb{R}$. The case of a line $y = f(x)$ of slope $m \ge 0$ and a bent line $y = g(x)$ is left. The function $f - g$ is continuous and strictly increasing, it tends to $-\infty$ for $x \to -\infty$ and to $\infty$ for $x \to \infty$. So it has a zero, and the lines meet.

*Part 2.* The extended plane is a projective plane by @thm:rpp-affine-completion. @exr:plax-moulton-desargues gives two triangles that are in perspective from a point. Its solution shows with exact numbers that the three common points of their sides do not lie on a line. So the theorem of Desargues fails in this plane, as @thm:rpp-moulton states.
:::

The proof also gives a formula. Let $x_1 < x_2$ and $y_1 > 0 > y_2$. The conditions $y_1 = m(x_1 - a)$ and $2 y_2 = m(x_2 - a)$ give
$$ a = \frac{y_1 x_2 - 2 y_2 x_1}{y_1 - 2 y_2} . $$ {#eq:plax-bend}
This is a weighted mean of $x_2$ and $x_1$ with the positive weights $y_1$ and $-2 y_2$. So the bend lies between the two points, as it must.

::: example ex:plax-moulton-lines (Three bent lines)
The points $(-1, 0)$ and $(1, -1)$: the first one is on the axis, so $a = -1$. From $-2 = m(1 + 1)$ we get $m = -1$. The line is $y = -(x + 1)$ for $y \ge 0$ and $y = -\frac12 (x + 1)$ for $y \le 0$.

The points $(0, 2)$ and $(3, -1)$: @eq:plax-bend gives $a = \frac{2 \cdot 3 + 2 \cdot 0}{2 + 2} = \frac32$. From $2 = m(0 - \frac32)$ we get $m = -\frac43$. The line is $y = -\frac43 (x - \frac32)$ above the axis and $y = -\frac23 (x - \frac32)$ below it. At $x = 3$ this gives $-\frac23 \cdot \frac32 = -1$. The usual line through the two points meets the axis at $x = 2$.

The points $(0, 2)$ and $(2, 1)$ are both above the axis. They lie on the usual line $y = 2 - \frac{x}{2}$ with $m = -\frac12$ and $a = 4$. Below the axis the line goes on with the slope $-\frac14$. @fig:plax-moulton shows the three lines.
:::

::: figure fig:plax-moulton {fig=g25-plax-moulton width=0.8}
Three lines of Moulton's plane, each through two marked points. Each has half of its slope below the $x$-axis. The two white dots are bends, and the first line bends at its marked point $(-1, 0)$. The dashed line is the usual line through $(0, 2)$ and $(3, -1)$, and it meets the axis at another point. The grey line has a positive slope and is not bent.
:::

Each step of the proof uses the order of $\mathbb{R}$: increasing functions, and a zero of a continuous function. And no field gives this plane, since the theorem of Desargues holds in $\mathbf{P}^2(F)$ for each field $F$ (@thm:rpp-desargues). The plane shows that the theorem of Desargues does not follow from the axioms P1, P2 and P3. In fact much more is true. In Moulton's plane some figures of Desargues close and some do not. The next section builds a plane in which none closes.

::: check chk:plax-moulton
1. Find the line of Moulton's plane through $(-1, 1)$ and $(1, -1)$.
2. Find the line through $(0, 0)$ that is parallel to the line through $(0, 2)$ and $(3, -1)$.
3. Replace the factor $\frac12$ in @eq:plax-bent by $0$, so that each line of negative slope is horizontal below the axis. Which axiom fails?
:::
