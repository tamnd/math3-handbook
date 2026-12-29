---
title: Inversion
---

A circle $\omega_2$ lies inside a circle $\omega_1$, and the two circles have no common point. Draw a circle $\gamma_1$ that touches $\omega_1$ from inside and $\omega_2$ from outside. Draw $\gamma_2$, which touches both circles in the same way and touches $\gamma_1$ from outside, then $\gamma_3$ next to $\gamma_2$, and so on around the ring. In @fig:ivc-opening the sixth circle touches the first one, and the chain closes. Start again with another first circle. Does the chain close again after six circles?

::: figure fig:ivc-opening {fig=g24-ivc-opening width=0.5}
A chain of six circles in the ring between $\omega_1$ and $\omega_2$. Each circle touches $\omega_1$ from inside, $\omega_2$ from outside, and its two neighbours. The chain starts with $\gamma_1$ and closes after six circles.
:::

If the two circles had one centre, the answer would be easy: a rotation about the centre takes a chain that closes to a chain that closes. This chapter makes a map of the plane, the inversion, that takes our two circles to two circles with one centre. It takes circles to circles or lines, and curves that touch go to curves that touch. So the hard picture becomes the easy one, and @thm:ivc-steiner answers the question in @sec:ivc-uses.

An inversion can take a circle to a line, so a problem with many circles through one point becomes a problem with lines. G2, Chapter 11 treats the inversion for the geometry of the disc.

## Goals

After this chapter you can:

1. compute the image of a point, of a distance and of an angle under an inversion;
2. find the image of each line and each circle, and say which point is missing;
3. use that an inversion keeps touching and right angles, and make two circles concentric;
4. use the inversion at a vertex of a triangle with the radius $\sqrt{bc}$;
5. choose the centre and the radius of an inversion in an olympiad problem, and see when inversion does not help.

## What you need

From S16 you need circles and tangents (@def:cir-tangent, @thm:cir-tangent-radius, @thm:cir-equal-tangents, @cor:cir-semicircle, @lem:cir-inside), similar triangles (@thm:smr-aa, @thm:smr-sas, @thm:smr-sss, @thm:smr-angle-bisector, @thm:pyt-similar) and the triangle inequality (@thm:iso-triangle-inequality, @prop:iso-apex-line). From S19 you need @thm:law-cosines and @thm:dha-double, and from S23 position vectors (@def:coord-position-vector). From Chapter 1 you need directed angles and orientation (@prop:dan-laws, @prop:dan-signed, @prop:dan-reflection, @prop:dan-isosceles, @prop:dan-triangle-sum, @lem:dan-orientation). From Chapter 2 you need the mirror images of the orthocentre (@thm:cyq-reflect-orthocentre). From Chapter 3 you need the power of a point (@prop:rax-power, @thm:rax-radical-axis, @prop:rax-tangent-converse, @ex:rax-orthocentre), orthogonal circles (@def:rax-orthogonal, @prop:rax-orthogonal) and coaxal sets (@def:rax-coaxal, @prop:rax-limit-points, @prop:rax-orthogonal-family). From Chapter 5 you need the excircles (@prop:tcc-tangent-lengths, @prop:tcc-exradius), the nine-point circle (@thm:tcc-nine-point) and @prop:tcc-pedal-sides. From Chapter 6 you need homotheties (@prop:hmt-image) and circles that touch (@prop:hmt-tangent-circles). Chapter 7 is used only for a remark on Ptolemy's inequality.

::: note {for=teachers}
@sec:ivc-map and @sec:ivc-circles fit one meeting, and @sec:ivc-angles needs one meeting of its own. @sec:ivc-uses, @sec:ivc-vertex and @sec:ivc-olympiad fit one meeting each. Ask the students to draw the image of each figure before they prove anything about it. Most errors with inversion come from the centre of the image circle and from the point that is missing.
:::
