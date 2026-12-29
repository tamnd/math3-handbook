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

From S12 you need the enlargement (@def:simf-enlargement) and its formula (@prop:simf-any-centre). From S23 you need vectors and position vectors (@def:coord-position-vector), and for @sec:hmt-spiral the complex numbers and their rotations (@prop:polar-rotate-about). From S16 you need tangents (@thm:cir-tangent-radius, @thm:cir-equal-tangents) and similar triangles (@thm:smr-aa, @thm:smr-sas). From this volume you need directed angles (@thm:dan-concyclic, @prop:dan-tangent), directed lengths (@def:rax-directed-length), Menelaus's theorem (@thm:cev-menelaus), the Miquel point (@thm:cyq-miquel), and the nine-point circle and the excircles of Chapter 5 (@thm:tcc-nine-point, @prop:tcc-touch-points).

::: note {for=teachers}
Look for a homothety when a figure has parallel lines or two circles, and for a spiral similarity when two segments turn. @sec:hmt-homothety and @sec:hmt-two-circles fit one meeting. @sec:hmt-triangle, @sec:hmt-spiral with @sec:hmt-same-sense, and @sec:hmt-olympiad fit one meeting each.
:::
