---
title: "Polar coordinates and polar curves"
---

A long-playing record turns $33\frac{1}{3}$ times a minute, and one side plays for 20 minutes. The stylus starts in the groove 146 mm from the centre and ends 60 mm from it. What curve is the groove? How far apart are its neighbouring turns? And how long is it, if we could pull it straight?

@fig:plr-opening suggests a way to describe the groove. Its points are not easy to give by $x$ and $y$, but each one is at some distance from the centre in some direction, and the distance changes steadily as the direction turns. Distance and direction are the polar coordinates of a point. In them, the groove has the equation $r = a\theta$, and many other curves have short equations: circles through the centre, hearts, flowers with three or eight petals, and the orbits of the planets. At the end of @sec:plr-curves we answer all three questions about the record. The turns are about 0.13 mm apart, and the groove is about 431 metres long.

::: figure fig:plr-opening {fig=s24-plr-opening width=0.45}
A groove that turns about the centre $O$ as it moves inward at a steady rate, drawn with only five turns. The point $P$ is given by its distance $r$ from $O$ and the angle $\theta$ of the ray $OP$. On every ray from $O$ the turns are equally spaced.
:::

::: note {for=teachers}
@sec:plr-coordinates converts with the argument of S23. @sec:plr-negative-radius allows a negative radius and sets the rule that a point lies on a curve when one of its names satisfies the equation. @sec:plr-roses counts the petals of a rose and finds their area from sector sums. @sec:plr-conics puts the focus of a conic at the pole. The usual mistakes are to plot a negative radius on the ray at $\theta$, and to take $\theta = \arctan\frac{y}{x}$ in every quadrant.
:::

## Goals

After this chapter you can:

1. convert between polar and Cartesian coordinates, and find the distance between two points given in polar coordinates;
2. list all the polar names of a point, with negative radii, and decide whether a point lies on a polar curve;
3. rewrite equations of circles and lines in polar form and back, and turn a polar curve about the pole;
4. sketch spirals, cardioids, limaçons and roses from a table and from their symmetries, and count the petals of a rose;
5. compute the area of a petal from sums of thin sectors;
6. write a conic with a focus at the pole as $r = \frac{ep}{1 - e\cos\theta}$, read off its kind and its vertices, and apply it to orbits.

## What you need

From S12 you need the [[distance-formula|distance formula]] and the [[equation-of-circle|equation of a circle]]. From S19 you need [[radian|radians]], the [[unit-circle|unit circle]], the [[trigonometric-function|sine and cosine of a real number]], the [[pythagorean-identity|Pythagorean identity]], the [[addition-formulas|addition formulas]], the [[double-angle-formulas|double-angle formulas]] and the [[law-of-cosines|law of cosines]]. You also need @prop:uci-point on the coordinates of a point at a given distance and angle, and @prop:rad-arc-sector on the area of a sector. From S23 you need the [[modulus|modulus]], the [[argument|argument]] and the [[polar-form|polar form]] of a complex number, the dot product test @cor:dot-perpendicular, and the sums of cosines of @thm:moivre-cos-sum. From this book you need the [[parametric-curve|parametric curves]] of @sec:pmc-motion and the cardioid of @exr:pmc-cardioid, the ellipse and the hyperbola of @sec:con-ellipse and @sec:con-hyperbola, and the focus, directrix and eccentricity of @sec:fdx-eccentricity.
