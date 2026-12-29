---
title: Poles, polars and harmonic division
---

A circle is drawn on a sheet of paper, but its centre is not marked. A point $P$ lies outside the circle. You have a ruler with no marks on it, and no compass. Draw the two tangents from $P$ to the circle. The ruler draws the line through two points that you have, and you may use each point where two drawn lines meet. The usual construction needs the centre, so it is closed to you.

@fig:plh-opening shows a construction that works. Draw two lines through $P$ that cut the circle, at $A$, $B$ and at $C$, $D$. Join $A$ to $D$ and $B$ to $C$, and let these lines meet at $X$. Join $A$ to $C$ and $B$ to $D$, and let these lines meet at $Y$. Then the line $XY$ cuts the circle at the two points of contact $U$ and $V$.

::: figure fig:plh-opening {fig=g24-plh-opening width=0.7}
(a) The tangents from $P$ with a ruler only. Two lines through $P$ cut the circle at $A$, $B$ and at $C$, $D$. The lines $AD$ and $BC$ meet at $X$, and the lines $AC$ and $BD$ meet at $Y$. The line $XY$ (coloured) cuts the circle at $U$ and $V$, and $PU$ and $PV$ are the two tangents. (b) The polar of $P$ (coloured) passes through the inverse point $P'$ and is perpendicular to $OP$. A point $Q$ of this polar has a polar (grey) through $P$.
:::

Why does the line $XY$ pass through the points of contact, and what can you do when two of the lines are parallel? The answer uses the cross ratio, a number for four points on a line that a projection from a point does not change. Four points with the cross ratio $-1$ are harmonic. @sec:plh-polar proves the construction and turns it into an algorithm.

## Goals

After this chapter you can:

1. compute the cross ratio of four points of a line, of four lines through a point and of four points of a circle, with its sign;
2. use that a projection from a point keeps the cross ratio, also when one of the lines is parallel;
3. find harmonic points at the bisectors of an angle, in a complete quadrilateral and on a circle of Apollonius;
4. use harmonic quadrilaterals, their tangents and their symmedians;
5. find the polar of a point, use La Hire's theorem, and draw tangents with a ruler only;
6. prove Brocard's theorem, and use the triangle of the three meeting points of a cyclic quadrilateral;
7. solve olympiad problems with poles, polars and harmonic points.

## What you need

From Chapter 1 you need directed angles (@def:dan-directed-angle, @lem:dan-direction, @prop:dan-laws, @prop:dan-signed, @prop:dan-triangle-sum), four points on a circle (@thm:dan-concyclic) and the tangent (@prop:dan-tangent). From Chapter 3 you need directed lengths (@def:rax-directed-length, @lem:rax-directed-rules), the signed ratio (@prop:rax-signed-ratio), the power of a point (@prop:rax-power) and orthogonal circles (@prop:rax-orthogonal). From Chapter 4 you need Ceva's theorem (@thm:cev-ceva) and Menelaus's theorem (@thm:cev-menelaus). From Chapter 6 you need homotheties (@def:hmt-homothety, @prop:hmt-image). From Chapter 7 you need pairs of points that separate each other (@sec:lgt-ptolemy), Ptolemy's theorem (@thm:lgt-ptolemy) and the symmedian (@prop:lgt-symmedian-tangents). From Chapter 10 you need the inversion (@def:ivc-inversion, @lem:ivc-similar). From S16 you need the circle (@prop:cir-three-points, @cor:cir-line-twice, @cor:cir-semicircle), the tangent (@def:cir-tangent, @thm:cir-tangent-radius, @thm:cir-equal-tangents), the bisector theorem (@thm:smr-angle-bisector) and the test SAS (@thm:smr-sas). From S19 you need the angle of inclination (@def:uci-inclination) and the law of sines (@thm:law-sines, @thm:law-sines-circle), and from S23 vectors and the dot product (@def:coord-position-vector, @prop:dot-rules, @cor:dot-perpendicular, @thm:dot-cosine).

::: note {for=teachers}
@sec:plh-cross-ratio fits one meeting, @sec:plh-harmonic one meeting, @sec:plh-quadrilateral and @sec:plh-polar one meeting, and @sec:plh-brocard and @sec:plh-olympiad one meeting. Let the students draw the opening construction with a ruler before the first meeting. They find that the line $XY$ does not depend on the two lines through $P$.
:::
