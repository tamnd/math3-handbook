---
title: Chow groups and first Chern classes
---

Two conics in the plane meet in four points. In how many points does a conic $C$ meet itself? We move one copy a little, and four points appear on $C$. Another move gives four other points (@fig:chgr-moves). So the answer is not a set of points. It is a class of sums of points.

::: figure fig:chgr-moves {fig=g14-chgr-moves width=0.95}
A circle $C$ and two moves of it to an ellipse. Each move marks four points on $C$, and they stay the same if the move gets smaller.
:::

This chapter defines such classes in every dimension, on every separated scheme of finite type over a field. Formal sums of subvarieties are cycles, and divisors of rational functions count as zero. The quotients are the Chow groups. Proper maps push classes forward, and flat maps of a constant relative dimension pull them back.

A line bundle cuts a class of dimension $k$ down to dimension $k - 1$: we take the zeros and poles of a rational section. The main theorem says that two such cuts commute.

## Goals

After this chapter you can:

- find the cycle of a scheme and the order of a function at a singular point;
- compute push-forwards, flat pull-backs and degrees of cycles;
- compute simple Chow groups by excision, affine bundles and degrees;
- cut a class with a line bundle, and compare the degree with the intersection numbers of Chapter 9.

## Prerequisites

From A5 you need the norm of a field extension (@def:fext-norm-trace, @prop:fext-norm-multiplicative), and from A6 length (@thm:flen-length-additive). From A7 you need Artinian rings (@thm:nart-structure), Krull's principal ideal theorem (@thm:kpit-principal), going down (@thm:flt-going-down) and discrete valuation rings (@thm:dede-dvr).

From G13 you need dimension and normalization (@prop:mph-dimension, @thm:mph-normalization), fibres of flat morphisms (@cor:flm-equal-dimension), divisors (@def:lbd-class-group, @thm:lbd-cartier-pic, @thm:lbd-factorial) and blow-ups (@prop:prj-blow-up-pieces, @thm:lbd-blow-up).

From this volume you need finite morphisms (@cor:cohb-finite), filtrations of sheaves (@lem:sfin-devissage), Hilbert polynomials (@def:hpol-polynomial) and intersection numbers (@def:hpol-intersection, @prop:hpol-intersection, @eq:hpol-two-ideals, @def:rrsf-intersection). Examples and exercises use @prop:rrcv-genus-one, @thm:rrcv-singular-picard and @thm:rrsf-factorial.
