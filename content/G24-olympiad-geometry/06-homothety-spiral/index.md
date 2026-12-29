---
title: Homothety and spiral similarity
---

A small circle $\omega$ lies inside a big circle $\Gamma$ and touches it at one point $T$. A chord $AB$ of $\Gamma$ touches $\omega$ at a point $P$ (@fig:hmt-opening). Draw the line $TP$ to its second point $M$ on $\Gamma$. In every drawing, $M$ seems to be the midpoint of the arc $AB$ that does not contain $T$. Why does the line $TP$ cut this arc into two equal parts?

::: figure fig:hmt-opening {fig=g24-hmt-opening width=0.55}
The circle $\omega$ touches $\Gamma$ from inside at $T$ and touches the chord $AB$ at $P$. The line $TP$ meets $\Gamma$ again at $M$, and the arcs $AM$ and $MB$ look equal. The dashed tangent to $\Gamma$ at $M$ is parallel to $AB$.
:::

Imagine that $\omega$ grows from $T$, as a picture grows from a projector lamp. Every distance from $T$ grows by the factor $R/r$ of the two radii, and $\omega$ becomes $\Gamma$. The point $P$ travels along the line $TP$ to $M$, and the tangent $AB$ at $P$ becomes the tangent at $M$, parallel to $AB$. So $M$ is the point of $\Gamma$ where the tangent is parallel to the chord, and that is the midpoint of an arc. @prop:hmt-arc-midpoint turns this picture into a proof.

The map that grows the plane from a point is a homothety. S12 uses it with a positive factor; here the factor can be negative. It keeps the direction of every line, so it is the tool for parallel lines and two circles. With a rotation about the same centre it becomes a spiral similarity, the tool for two segments that are not parallel.

## Goals

After this chapter you can:

1. compute with homotheties, and find the one that joins two triangles with parallel sides;
2. find the centres of similitude of two circles, and use them for tangents, touching circles and Monge's theorem;
3. find the homotheties of the nine-point circle and of the incircle and an excircle;
4. find the centre of the spiral similarity that takes one segment to another;
5. solve olympiad problems that hide a homothety or a spiral similarity.

## What you need

From S12 you need the enlargement and its formula (@def:simf-enlargement, @prop:simf-any-centre). From S23 you need position vectors (@def:coord-position-vector) and the argument, the quotient and the rotation of complex numbers (@prop:polar-equal, @prop:polar-quotient, @prop:polar-rotate-about). From S16 you need tangents and chords (@thm:cir-tangent-radius, @prop:cir-line-distance, @cor:cir-line-twice, @thm:cir-chord-perp, @cor:cir-semicircle), similar triangles (@thm:smr-sss, @thm:smr-sas, @thm:smr-angle-bisector) and isosceles triangles (@prop:iso-apex-line). From Chapter 1 you need directed angles (@prop:dan-laws, @lem:dan-direction, @lem:dan-orientation, @cor:dan-collinear, @thm:dan-concyclic, @prop:dan-tangent). From Chapter 2 you need the arc midpoint and the Miquel point (@thm:cyq-arc-midpoint, @thm:cyq-miquel). From Chapter 3 you need directed lengths, the power of a point and the radical axis (@def:rax-directed-length, @prop:rax-power, @thm:rax-radical-axis). From Chapter 4 you need ratios as areas and Menelaus's theorem (@lem:cev-area-ratio, @thm:cev-menelaus). From Chapter 5 you need the medial triangle, the nine-point circle, the excircles, the Nagel point and Euler's relation (@def:tcc-medial, @prop:tcc-ah-om, @thm:tcc-nine-point, @def:tcc-excircle, @prop:tcc-tangent-lengths, @prop:tcc-exradius, @prop:tcc-touch-points, @def:tcc-nagel, @thm:tcc-euler-relation).

::: note {for=teachers}
@sec:hmt-homothety and @sec:hmt-two-circles fit one meeting. @sec:hmt-triangle, @sec:hmt-spiral with @sec:hmt-same-sense, and @sec:hmt-olympiad fit one meeting each.
:::
