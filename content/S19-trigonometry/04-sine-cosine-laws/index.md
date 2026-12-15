---
title: "The law of sines and the law of cosines"
---

Two points $A$ and $B$ lie on the shore of a lake (@fig:law-opening). How far apart are they? You cannot measure across the water. But you can walk to a point $C$ on the land, measure the distances $CA$ and $CB$, and measure the angle at $C$. These three numbers fix the triangle $ABC$, by the test SAS of S16. So they also fix the length $AB$. The question is how to compute it.

::: figure fig:law-opening {fig=s19-law-opening width=0.6}
A lake between $A$ and $B$. On the land we can measure $a = CB$, $b = CA$ and the angle $C$, but not the distance $AB$ across the water.
:::

The triangle $ABC$ has no right angle, so the methods of Chapters 1 and 3 do not apply at once. This chapter gives two laws that hold in every triangle. The law of sines connects each side with the sine of the opposite angle. The law of cosines is the theorem of Pythagoras with a correction term. Together they solve every triangle that the congruence tests of S16 fix.

::: note {for=teachers}
Section 1 extends the sine, the cosine and the tangent to angles between $0^\circ$ and $180^\circ$, with a point on the second side of the angle. Chapter 5 extends them again to all angles, with the unit circle, and the two definitions agree. Section 2 proves the area formula $\frac12 ab \sin C$ and the law of sines, with the diameter $2R$ of the circumcircle. Section 3 proves the law of cosines with coordinates. Section 4 solves triangles in the four cases of the congruence tests, and treats the case of two sides and an angle opposite one of them, which can give two triangles. Ask the students to draw this case with a compass before they compute.
:::

## Goals

After this chapter you can:

1. find the sine, the cosine and the tangent of an obtuse angle, and use $\sin(180^\circ - \theta) = \sin \theta$ and $\cos(180^\circ - \theta) = -\cos \theta$;
2. find the area of a triangle from two sides and the angle between them;
3. state and prove the law of sines and the law of cosines;
4. choose the right law to solve a triangle from three of its parts;
5. decide how many triangles have two given sides and a given angle opposite one of them.

## What you need

From Chapter 1 you need the three ratios (@def:rtt-trig) and the identity $\sin^2 A + \cos^2 A = 1$ (@prop:rtt-basic). From Chapter 2 you need the exact values of the special angles (@prop:spa-values). From S16 you need the congruence tests (@thm:cgr-sss, @thm:cgr-asa), the area of a triangle (@thm:ara-triangle), the distance formula (@cor:pyt-distance), the circumcircle (@def:ctr-circumcentre) and the theorems on angles in a circle (@thm:cir-inscribed, @cor:cir-semicircle, @thm:cir-cyclic).
