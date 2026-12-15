---
title: "Distances: metric spaces from examples"
---

A delivery robot in a city of square blocks drives along the streets. For the robot, the distance from one corner to another is the number of blocks it must drive, not the length of the straight line between them. A spell checker compares the word "metric" with "matrix" and asks how many letters it must change. A number theorist calls two integers close when their difference is divisible by a high power of 2. Each of these is a way to measure how far apart two things are. They agree on a few rules, and those rules are enough to define limits, continuity and much of the analysis of N1.

::: figure fig:ms-opening {fig=n3-ms-opening width=0.75}
The points of the plane at distance at most 1 from the origin, for three ways to measure the distance from $(x, y)$ to $(0, 0)$. The ways are the sum $|x| + |y|$ (the square on its corner, $d_1$), the length $\sqrt{x^2 + y^2}$ (the disc, $d_2$) and the maximum $\max(|x|, |y|)$ (the square, $d_\infty$). The point $q = (0.6, 0.6)$ is within distance 1 of the origin in the second and the third way, and not in the first.
:::

So the question "which points are near this one?" has no single answer. It depends on the distance we choose, and @fig:ms-opening shows three answers for the plane. In N1 the distance between two real numbers was $|x - y|$, and every definition of a limit used it. This chapter collects many other distances, between points of the plane, points of a sphere, sequences, functions, words and rational numbers. It then extracts the three rules that all of them obey. A set with a function that obeys these rules is a metric space, and the rest of the volume does analysis in metric spaces.

## Goals

After this chapter you can:

- check the three rules of a metric for a given function, and prove the triangle inequality with the Cauchy-Schwarz inequality or with a short case analysis;
- compute distances in the plane with the taxicab, Euclidean and maximum distances, in the sequence spaces $\ell^1$, $\ell^2$ and $\ell^\infty$, and between functions in the uniform and the $L^1$ distance;
- compute Hamming distances, edit distances by a table, and $p$-adic absolute values of rational numbers;
- use the ultrametric inequality, and prove that two balls of an ultrametric space are nested or disjoint;
- draw balls in several metrics, and compute diameters and the distance from a point to a set;
- recognise isometries, and compare the product metrics on $X \times Y$.

## Prerequisites

From N1 you need the absolute value and the triangle inequality (@def:reals-absolute-value, @thm:reals-triangle, @prop:reals-abs-rules), the supremum and the infimum (@def:reals-supremum, @def:reals-infimum), bounded sets of numbers (@def:reals-bounded), and limits of sequences (@def:sequence-limit). You also need series with nonnegative terms and the comparison test (@def:series-converges, @thm:comparison-test), the uniform norm of a bounded function (@def:uniform-norm, @prop:fs-norm-rules), and the integral of a continuous function with its rules (@thm:continuous-integrable, @thm:integral-properties, @prop:ri-positive-integral). From F1 you need functions and injective maps (@def:function, @def:injective), the Cartesian product (@def:cartesian-product), and prime numbers with the fundamental theorem of arithmetic (@def:prime, @thm:fundamental-theorem-arithmetic).
