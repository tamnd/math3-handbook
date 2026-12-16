---
title: "Focus and directrix: why a dish reflects to one point"
---

A satellite dish on a roof is 60 centimetres across, and its bottom is 9 centimetres below its rim. The signal from the satellite arrives as a bundle of parallel rays, and the dish has to send every one of them to a small receiver held on an arm in front of it. Where should the receiver go? Must the dish have a special shape for this to work at all, and why do torches, telescopes and car headlamps use the same shape?

@fig:fdx-opening shows the answer in a cross-section. The dish is a parabola, and every ray that comes in parallel to its axis bounces off to one point $F$, the focus. For the dish above, $F$ is 25 centimetres from the bottom, well beyond the rim. This chapter finds the point $F$ from the equation, proves that every ray goes there, and then gives the ellipse and the hyperbola a focus and a line of their own.

::: figure fig:fdx-opening {fig=s24-fdx-opening width=0.75}
The cross-section of a dish. Rays that come straight down, parallel to the axis (dashed), bounce off the dish and all pass through one point $F$, the focus.
:::

::: note {for=teachers}
@sec:fdx-parabola defines the parabola by a focus and a line, the directrix, and proves that the curve is $x^2 = 4fy$, the parabola of S15 and of Chapter 4. @sec:fdx-reflection proves that the tangent at a point $P$ is the perpendicular bisector of $F$ and the foot of $P$ on the directrix, and reads off the reflection property of the dish. The same idea with a mirror image gives the reflection property of the ellipse. @sec:fdx-eccentricity replaces "equal distances" by "distances in a fixed ratio $e$" and proves that the curves are ellipses for $e < 1$, parabolas for $e = 1$ and hyperbolas for $e > 1$. @sec:fdx-ellipse-hyperbola finds the directrices $x = \pm\frac{a}{e}$ of the ellipses and hyperbolas of Chapter 4, and @sec:fdx-orbits applies all this to planets, comets, whispering galleries and telescopes. There are three usual mistakes. Students measure the distance to the directrix along a slanted line instead of at right angles. They mix up the focal distance $f = \frac{1}{4a}$ of $y = ax^2$ with $a$ itself. And they place the directrices of an ellipse at $\pm ae$, the foci, instead of $\pm\frac{a}{e}$.
:::

## Goals

After this chapter you can:

1. find the focus and the directrix of a parabola from its equation, and the equation from a focus and a directrix;
2. prove that the tangent to a parabola makes equal angles with the axis and with the line to the focus, and use it to design a dish;
3. explain why a sound from one focus of an elliptical room reaches the other focus;
4. define a conic by a focus, a directrix and an eccentricity $e$, and decide from $e$ whether it is an ellipse, a parabola or a hyperbola;
5. find the eccentricity and the directrices of $\frac{x^2}{a^2} \pm \frac{y^2}{b^2} = 1$, and compute the nearest and farthest points of an orbit.

## What you need

From S12 you need the [[distance-formula|distance formula]], the [[perpendicular-bisector|perpendicular bisector]] of a segment, and the [[reflection-in-a-line|reflection in a line]]. From S7 you need the [[isosceles-triangle|isosceles triangle]], and from S16 the [[foot-of-perpendicular|foot of a perpendicular]] and the shortest path that bounces off a line, @exr:iso-heron-reflection. From S15 you need the [[parabola|parabola]] in [[vertex-form|vertex form]] and the [[tangent-to-parabola|tangent to a parabola]]. From Chapter 4, @sec:conic-sections, you need the [[ellipse|ellipse]] and the [[hyperbola|hyperbola]] with their [[focus-of-conic|foci]], the formulas of @thm:con-ellipse-equation and @thm:con-hyperbola-equation, and the focus of $y^2 = 4fx$ from @ex:con-parabola-family.
