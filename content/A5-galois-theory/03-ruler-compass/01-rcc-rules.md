---
title: The rules of the game
---

S16 set out the rules of ruler and compass (@sec:cns-rules). We start from some given points. Each step draws a line through two points we have, or a circle with a centre we have and a radius equal to the distance between two points we have. The new points are the points where two of the lines and circles drawn so far meet. The ruler has no marks, and a construction ends after finitely many steps.

## Points as complex numbers

To use algebra we put the plane in coordinates and identify the point $(x, y)$ with the complex number $x + iy$. We start from the two points 0 and 1. They fix a unit of length and a direction, and nothing else is given.

::: definition def:rcc-constructible-number (Constructible number)
A complex number $z$ is a **constructible number** when the point $z$ can be reached from the points 0 and 1 by finitely many steps with ruler and compass. A real number is constructible when it is constructible as a complex number.
:::

::: lean def:rcc-constructible-number
:::

The plane needs a second axis, and we can draw it. The line through 0 and 1 is the real axis, and its perpendicular at 0 is the imaginary axis (@prop:cns-perpendiculars). The circle with centre 0 through 1 meets the imaginary axis at $i$ and $-i$, so $i$ is a constructible number. From a point $z = x + iy$ we drop perpendiculars to the two axes. They give the points $x$ and $iy$, and the circle with centre 0 through $iy$ gives $y$ on the real axis. Back from $x$ and $y$ to $z$, we draw perpendiculars at $x$ and at $iy$ and take their meeting point. So:

::: proposition prop:rcc-coordinates (Coordinates) {lean="none: the proof rests on the link between the steps of ruler and compass and quadratic extensions, which is long and left to a later pass"}
A complex number $x + iy$ with $x, y \in \mathbb{R}$ is constructible exactly when the real numbers $x$ and $y$ are constructible. A positive real number is constructible exactly when it is a constructible length in the sense of S16 (@def:cns-constructible).
:::

The second sentence holds because the compass carries a length from any place to the segment from 0 along the real axis, and back. From now on "constructible" means @def:rcc-constructible-number, for real and complex numbers alike.

## What a step can make

@fig:rcc-moves shows the three ways to get a new point. Two lines meet in at most one point. A line and a circle meet in at most two points, and so do two circles. The next section turns each picture into an equation and finds its degree.

::: figure fig:rcc-moves {fig=a5-rcc-moves width=0.95}
The three ways to make a new point. Left: two lines meet in one point, which solves two linear equations. Middle: a line and a circle meet in up to two points, which solves a quadratic equation. Right: two circles meet in up to two points; subtracting their equations leaves the line through the two points, the common chord, so this case is the middle one again.
:::

## The three problems

With this language the three problems of the Greeks [@heath1921v1, Chapter VII] become questions about single numbers.

1. Doubling the cube. A cube of edge 1 has volume 1, and a cube of volume 2 has edge $\sqrt[3]{2}$. Is $\sqrt[3]{2}$ constructible?
2. Trisecting the angle. An angle $\theta$ is given by the points 0, 1 and $e^{i\theta}$. To trisect every angle we would have to construct $e^{i\theta/3}$ from 0, 1 and $e^{i\theta}$. For $\theta = 60^\circ$ the point $e^{i\pi/3} = \frac12 + \frac{\sqrt 3}{2}i$ is constructible. So is $e^{i\pi/9}$ constructible, that is, is $\cos 20^\circ$?
3. Squaring the circle. A circle of radius 1 has area $\pi$, and a square of side $s$ has area $s^2$. Is $\sqrt\pi$ constructible?

The questions are about the points that 0 and 1 generate. A general construction may start from more points, such as an angle $e^{i\theta}$. The theory of the next two sections works with any finite set of starting points, once we replace $\mathbb{Q}$ by the field the starting points generate (@exr:rcc-trisect-criterion).

::: pitfall pit:rcc-approximate (Close is not exact)
A construction that gives $\sqrt[3]{2}$ to six decimal places does not double the cube. The question is about exact constructions, and the answer is a theorem about exact numbers. Every real number is the limit of constructible numbers, since the rationals are constructible. So no measurement can tell an exact construction from a good approximation.
:::

::: check chk:rcc-rules
1. Show that $1 + i$ and $\frac12$ are constructible.
2. The point $z$ is constructible. Show that its complex conjugate $\bar z$ and $-z$ are constructible.
3. Two circles have the equations $x^2 + y^2 = 4$ and $(x - 2)^2 + y^2 = 4$. Subtract them and find the common chord. Where do the circles meet?
:::
