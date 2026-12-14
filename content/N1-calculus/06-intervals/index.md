---
title: Continuous functions on intervals
---

At school a root of an equation is found from a change of sign. The polynomial $x^3 - x - 1$ is $-1$ at $x = 1$ and $5$ at $x = 2$, so "the graph must cross the axis" somewhere between 1 and 2. In the same way a continuous function on a closed interval "has a largest value", and the school method finds it by setting a derivative to zero. @fig:int-ivt shows the first picture: a graph that starts below a horizontal line and ends above it, and that crosses the line on the way.

::: figure fig:int-ivt {fig=n1-ivt width=0.8}
A continuous function on $[a, b]$ with $f(a) < y < f(b)$. The graph crosses the level line at height $y$ at the three points $c_1$, $c_2$ and $c_3$. The intermediate value theorem promises at least one such point; it does not say how many there are or where they lie.
:::

Chapter 5 made "continuous" precise at one point at a time. This chapter proves what continuity on a whole interval gives, and each proof uses the completeness of $\mathbb{R}$ from Chapter 1. The intermediate value theorem comes first, with a proof by bisection that is also an algorithm. It gives roots of odd-degree polynomials and fixed points. The extreme value theorem follows, with a proof through the Bolzano-Weierstrass theorem of Chapter 3. Then uniform continuity asks for one $\delta$ that works at all points at once. The chapter ends with the inverse of a continuous strictly increasing function, which is again continuous; this gives the continuity of $n$-th roots, and in Chapter 16 the continuity of the logarithm.

## Goals

After this chapter you can:

- prove that an equation has a root in a given interval, and find the root to a given accuracy by bisection, with a proved bound on the error and on the number of steps;
- prove that each polynomial of odd degree has a real root, and that each continuous map of $[a, b]$ into itself has a fixed point;
- state the extreme value theorem, and show with examples that each of its hypotheses is needed;
- decide whether a function is uniformly continuous, with a $\delta$ that works for all points or with two sequences that show that no such $\delta$ exists;
- prove that a continuous injective function on an interval is strictly monotone, and that its inverse is continuous.

## Prerequisites

You need continuity at a point (@def:continuous-at), its form with sequences (@cor:cont-sequential), and the fact that a continuous function keeps its sign near a point (@prop:cont-sign), all from Chapter 5. From Chapter 1 you need intervals (@def:reals-interval), the nested interval property (@prop:reals-nested-intervals), the supremum (@def:reals-supremum) and its approximation property (@prop:reals-sup-approx). From Chapters 2 and 3 you need limits of sequences (@def:sequence-limit), the fact that limits keep non-strict inequalities (@prop:limit-preserves-le), and the Bolzano-Weierstrass theorem (@thm:bolzano-weierstrass). Injective functions and inverse functions are those of F1, Chapter 5. The functions $\exp$, $\ln$ and $\sin$ appear only in examples and exercises; Chapter 16 defines them.
