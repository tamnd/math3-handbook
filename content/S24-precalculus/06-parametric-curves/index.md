---
title: "Curves drawn in time: parametric equations"
---

A bicycle rides along a straight road at night, and a small reflector is fixed to the rim of its front wheel. A camera on a tripod keeps its shutter open as the bicycle passes. The wheel has the radius 0.35 metres. What shape does the reflector draw on the photograph? How far apart are the points where it touches the road, and how high does it rise? When the bicycle rides at a steady speed, does the reflector move at a steady speed too?

::: figure fig:pmc-opening {fig=s24-pmc-opening width=0.95}
A wheel of radius 1 rolls to the right without slipping, shown after it has turned through a quarter, a half, three quarters and a whole turn. The reflector on its rim starts at the bottom and draws one arch, of width $2\pi$ and height 2.
:::

@fig:pmc-opening shows the path. It is not a graph of any of the twelve functions of @sec:twelve-functions, and it is not a conic. Yet it is easy to describe if we say where the reflector is at each moment. The centre of the wheel moves along a line, the reflector turns about the centre, and the position at time $t$ is a sum of the two motions. The curve is a cycloid. This chapter describes curves in this way, by two coordinates that are both functions of one number $t$. Many curves that have no equation $y = f(x)$ become simple in this form, and the motion along the curve has a speed that we can compute. At the end of the chapter we answer all three questions. The last answer is a surprise: the top of the wheel moves twice as fast as the bicycle, and the bottom does not move at all.

::: note {for=teachers}
@sec:pmc-motion defines a parametric curve as a pair of functions of $t$, plots one from a table, and stresses that a curve is more than its path. @sec:pmc-eliminate turns parametric equations into one equation in $x$ and $y$, and shows how this can lose the part of the curve that is traced. @sec:pmc-cycloid derives the cycloid from the rolling condition and looks at the points inside and outside the rim. @sec:pmc-lissajous studies the curves $x = \sin(at + \varphi)$, $y = \sin(bt)$ and explains when they close. @sec:pmc-speed computes velocities by shrinking the time step, for the circle, the thrown ball and the rolling wheel, without the word derivative. The usual mistakes are to treat $t$ as an angle on the picture, to forget the range of $x$ and $y$ after eliminating $t$, and to work in degrees where the rolling condition needs radians. Graphing software that plots parametric curves helps a great deal in this chapter.
:::

## Goals

After this chapter you can:

1. plot a curve given by $x = f(t)$, $y = g(t)$ from a table, with its direction, and find the times at which it passes a given point;
2. eliminate the parameter to find an equation in $x$ and $y$, and state which part of that curve is traced;
3. write parametric equations for lines, segments, circles and ellipses, and derive the cycloid $x = r(t - \sin t)$, $y = r(1 - \cos t)$;
4. decide when a Lissajous curve closes, and read the ratio of its two frequencies from the picture;
5. find the velocity and the speed of a moving point from shrinking time steps, for a circle, a thrown ball and a rolling wheel.

## What you need

From S9 you need [[speed|speed]] and [[average-speed|average speed]]. From S15 you need the [[quadratic-function|quadratic function]] and its parabola. From S19 you need [[radian|radians]], the [[unit-circle|unit circle]], the [[trigonometric-function|sine and cosine of a real number]], the [[pythagorean-identity|Pythagorean identity]], the [[addition-formulas|addition formulas]], the [[double-angle-formulas|double-angle formulas]], [[periodic-function|periodic functions]] and @prop:rad-arc-sector on the length of an arc. From S23 you need [[position-vector|position vectors]] and the [[parametric-equations|parametric equations]] of a line. From this book you need $\frac{\sin x}{x}$ near 0 from @thm:nfo-sinc, and the ellipse and the hyperbola of @sec:con-ellipse and @sec:con-hyperbola.
