---
title: Perspective drawing
---

A painter looks at a flat floor through a window. Each point $X$ of the floor is drawn at the point where the ray from the eye to $X$ crosses the window. This rule maps a line $\ell$ of the floor to a line of the window. The rays from the eye to the points of $\ell$ fill a plane, and this plane cuts the window in a line.

Two parallel lines $\ell$ and $m$ of the floor give two planes through the eye. These planes meet in a line through the eye, and this line is parallel to $\ell$ and $m$. It is horizontal, so it crosses the window at the height of the eye. That point is drawn, but no point of the floor maps to it. It is the vanishing point of the class of lines parallel to $\ell$. The vanishing points of all the classes of parallels lie on one line of the window, the horizon, as in @fig:rpp-opening.

## Points at infinity

We add the vanishing points to the plane itself. Recall from @sec:hax-incidence that two lines of a plane are parallel when they are equal or have no common point. In an affine plane this relation is an equivalence relation, as the proof of @prop:hax-finite-affine-counts shows.

::: definition def:rpp-point-at-infinity (Point at infinity)
Let $A$ be an affine plane. A **point at infinity** of $A$ is a class of parallel lines of $A$. The **line at infinity** is the set of all the points at infinity. The extended plane $\bar{A}$ has as points the points of $A$ and the points at infinity. Its lines are the line at infinity and, for each line $\ell$ of $A$, the set $\bar{\ell}$ of the points of $\ell$ together with the class of $\ell$.
:::

So each line $\ell$ of $A$ gets one new point, its direction, and parallel lines get the same new point. Two lines $\bar{\ell}$ and $\bar{m}$ that were parallel now meet at their common point at infinity. Two lines that met at a point of $A$ have different directions, so they still meet in exactly one point. Each line $\bar{\ell}$ meets the line at infinity at the class of $\ell$. In $\bar{A}$ any two distinct lines meet in exactly one point. We prove this with the axioms in @thm:rpp-affine-completion.

::: example ex:rpp-slope (The point at infinity of a line)
In $\mathbb{R}^2$ a class of parallel lines is fixed by a slope $m$, or by the vertical direction. The lines $y = 2x + 1$ and $y = 2x - 3$ share the point at infinity of slope $2$. The line at infinity of $\mathbb{R}^2$ has one point for each real number $m$ and one more point for the vertical lines.
:::

## Lines through the origin

The window gives a model of the extended plane. Put the eye at the origin $O$ of $\mathbb{R}^3$, and let the window be the plane $z = 1$, as in @fig:rpp-lines-through-origin. Each point $(x, y)$ of $\mathbb{R}^2$ sits at the point $(x, y, 1)$ of the window, and the line through $O$ and $(x, y, 1)$ determines it. A line $ax + by + c = 0$ of the window lies in the plane $ax + by + cz = 0$ through $O$.

::: figure fig:rpp-lines-through-origin {fig=g2-rpp-lines-through-origin width=0.6}
The lines through $O$ that meet the plane $z = 1$ match its points, such as $P$ and $Q$. The plane through $O$, $P$ and $Q$ cuts $z = 1$ in the line $PQ$. The horizontal line through $O$, drawn dashed, meets $z = 1$ nowhere. It stands for a point at infinity.
:::

The lines through $O$ that lie in the plane $z = 0$ meet the window nowhere. The line through $O$ in the direction $(u, v, 0)$ lies in each plane $ax + by + cz = 0$ with $au + bv = 0$. These planes, other than $z = 0$, cut the window in the lines with the direction $(u, v)$. So the horizontal line through $O$ in the direction $(u, v, 0)$ behaves as the point at infinity of the lines with this direction. The plane $z = 0$ holds all the horizontal lines, and it behaves as the line at infinity.

So the extended plane of $\mathbb{R}^2$ is the set of the lines through $O$ in $\mathbb{R}^3$, with the planes through $O$ as its lines. @sec:rpp-homogeneous builds this model over each field.

::: check chk:rpp-perspective
1. Which point at infinity lies on the line $3x - y = 7$ of $\mathbb{R}^2$? Which lines of the form $y = mx + b$ pass through it?
2. Which line through $O$ in $\mathbb{R}^3$ matches the point $(2, -1)$ of $\mathbb{R}^2$? Which plane through $O$ matches the line $x + y = 1$?
3. In the model of lines through $O$, which point is common to the lines $x = 0$ and $x = 1$ of $\mathbb{R}^2$?
:::
