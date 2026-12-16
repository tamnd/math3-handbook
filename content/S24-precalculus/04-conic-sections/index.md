---
title: "Slicing a cone: circles, ellipses, parabolas and hyperbolas"
---

Shine a torch straight at a wall and the patch of light is a round disc. Tilt the torch a little and the disc stretches into an oval. Tilt it further and the oval opens up: one end runs off across the wall and never comes back. The beam of the torch is a cone of light, and the wall is a flat plane that cuts it. How many different curves can a plane cut out of a cone, and what are their equations?

::: figure fig:con-opening {fig=s24-con-opening width=0.95}
A double cone seen from the side, cut by a plane seen edge-on (the thick line). (a) A plane at right angles to the axis cuts a circle. (b) A plane tilted less than the sides of the cone cuts a closed oval, an ellipse. (c) A plane parallel to one side cuts a parabola. (d) A steeper plane cuts both halves of the cone, in the two branches of a hyperbola.
:::

@fig:con-opening shows the answer that the Greeks found more than two thousand years ago. Apart from a few cuts through the tip of the cone, there are exactly four kinds of curve: the circle, the ellipse, the parabola and the hyperbola. This chapter proves it, gives each curve a definition with distances in the plane, and finds its equation. In the end every equation of the second degree in $x$ and $y$ without an $xy$ term turns out to be one of these curves, or a broken piece of one.

::: note {for=teachers}
@sec:con-slices cuts a cone by a plane and finds the equation of the cut in the coordinates of the plane, with one sign that decides the kind of curve. @sec:con-ellipse defines the ellipse by the sum of the distances to two foci, finds its equation, and proves with Dandelin's spheres that the slices of @sec:con-slices are ellipses in this sense. @sec:con-hyperbola does the same for the difference of the distances, and finds the asymptotes. @sec:con-parabola shows that every parabola has the same shape and that the parabola is the limit of ellipses with one end fixed. @sec:con-general sorts the equations $Ax^2 + Cy^2 + Dx + Ey + F = 0$ by completing squares. The usual mistakes are the signs: students write $c^2 = a^2 + b^2$ for an ellipse and $c^2 = a^2 - b^2$ for a hyperbola. Students also take the larger denominator under $y^2$ for the $x$-direction, and forget that a completed square changes the constant. The focus and directrix of each curve wait for Chapter 5.
:::

## Goals

After this chapter you can:

1. say what kind of curve a plane cuts from a cone, from the tilt of the plane, and name the cuts through the tip;
2. define the ellipse and the hyperbola by distances to two foci, and derive their equations $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ and $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$;
3. find the vertices, the foci, the axes and the asymptotes from an equation, and sketch the curve;
4. explain why all parabolas have the same shape, and how a parabola is the limit of ellipses;
5. complete squares in $Ax^2 + Cy^2 + Dx + Ey + F = 0$, decide which curve it is, and find its centre or vertex.

## What you need

From S1 you need the [[cone|cone]] and the [[sphere|sphere]]. From S12 you need the [[distance-formula|distance formula]], the [[equation-of-circle|equation of a circle]], the [[pythagorean-theorem|theorem of Pythagoras]] and [[similar-figures|similar figures]]. From S15 you need [[completing-the-square|completing the square]], the [[parabola|parabola]] $y = ax^2$ with its [[axis-of-symmetry|axis of symmetry]], and the [[vertex-form|vertex form]]. From S16 you need [[tangent-to-circle|tangents to a circle]] and @thm:cir-equal-tangents, and from S17 the [[slant-asymptote|slant asymptotes]] of a graph. From @sec:new-from-old you need the shifts and stretches of a graph in @sec:nfo-transformations.
