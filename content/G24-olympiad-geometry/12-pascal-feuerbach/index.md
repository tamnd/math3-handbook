---
title: Pascal, Brianchon and Feuerbach
---

Mark six points on a circle, and name them $A$, $B$, $C$, $D$, $E$, $F$ in any order. Join them in this order to a closed path with six sides; the path may cross itself. The sides $AB$ and $DE$ are opposite, and so are $BC$ and $EF$, and $CD$ and $FA$. In @fig:pbf-opening the three pairs of opposite sides meet at three points of one line, for two orders of the same six points. Is this true each time? In a regular hexagon the opposite sides are parallel, and then something else must be said.

::: figure fig:pbf-opening {fig=g24-pbf-opening width=0.95}
The same six points of a circle, joined in two orders. In each panel the three pairs of opposite sides meet at three points $X$, $Y$, $Z$, and these lie on one line.
:::

In Chapter 5 we drew the incircle, the three excircles and the nine-point circle of a triangle. In every figure the nine-point circle seemed to touch the four other circles, but no figure can show that there is no small gap. This chapter proves both facts. The first one is Pascal's theorem, which we prove with the cross ratio of Chapter 11. With poles and polars it gives Brianchon's theorem on six tangents. The second fact is Feuerbach's theorem, the milestone of the volume. We prove it twice, with an inversion and with barycentric coordinates. The last section solves olympiad problems that need several tools of the volume.

## Goals

After this chapter you can:

1. show that three points lie on a line with Pascal's theorem, also when two points come together or the circle is replaced by two lines;
2. show that three lines pass through one point with Brianchon's theorem, and find the centre of the incircle of a quadrilateral;
3. prove Feuerbach's theorem by an inversion, and say from which side each circle touches;
4. find the Feuerbach point in barycentric coordinates;
5. solve one problem with several tools, and choose the shortest way.

## What you need

From S16 you need the bisector and tangent theorems (@thm:smr-angle-bisector, @thm:cir-equal-tangents). From Chapter 1 you need directed angles (@prop:dan-laws, @prop:dan-isosceles, @thm:dan-concyclic, @prop:dan-tangent, @prop:dan-reflection), and from Chapter 2 the arc midpoint (@thm:cyq-arc-midpoint). From Chapter 3 you need the power of a point (@prop:rax-power) and radical axes (@thm:rax-radical-axis, @thm:rax-radical-centre). From Chapter 4 you need signed areas (@lem:cev-signed-rules) and the Newton line (@thm:cev-newton-line). From Chapter 5 you need the nine-point circle (@thm:tcc-nine-point), the touch points (@prop:tcc-tangent-lengths, @prop:tcc-touch-points), the excentres (@prop:tcc-excentres, @cor:tcc-incentre-excentre) and Euler's relation (@thm:tcc-euler-relation). From Chapter 6 you need circles that touch (@prop:hmt-tangent-circles) and triangles with parallel sides (@thm:hmt-parallel-triangles). From Chapter 9 you need the circles in coordinates (@thm:bry-circle, @cor:bry-circles-named, @prop:bry-incircle-nine-point). From Chapter 10 you need the images of curves (@thm:ivc-line-circle, @prop:ivc-tangent, @prop:ivc-power-circle). From Chapter 11 you need the cross ratio (@def:plh-cross-ratio, @thm:plh-perspectivity, @prop:plh-circle, @lem:plh-fourth-point) and La Hire's theorem (@prop:plh-la-hire).

::: note {for=teachers}
@sec:pbf-pascal and @sec:pbf-brianchon fit one meeting together. @sec:pbf-feuerbach is the milestone and needs one meeting of its own; ask the students to draw the inversion of @fig:pbf-inversion before they read the proof. @sec:pbf-coordinates is for students who did Chapter 9. In @sec:pbf-olympiad, give the problem first, and compare the three solutions only after the students have tried it.
:::
