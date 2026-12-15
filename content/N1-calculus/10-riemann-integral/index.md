---
title: The Riemann integral
---

At school the integral of $x^2$ from 0 to 1 is $\tfrac13$, and the rule gives it in one line: an antiderivative of $x^2$ is $x^3/3$, and $\tfrac13 - 0 = \tfrac13$. The rule answers a question that it never asks: what number is "the area under the graph", and why does such a number exist? @fig:ri-area-problem shows the region. Its sides are not straight, so no formula for rectangles or triangles gives its area.

::: figure fig:ri-area-problem {fig=n1-area-problem width=1}
(a) The region between the graph of a positive function $f$ and the $x$-axis, over $[a, b]$. Its area $A$ is the number that this chapter defines. (b) For a function that changes sign, the integral counts the regions above the axis with the sign $+$ and the region below with the sign $-$.
:::

This chapter defines the integral without derivatives. The idea is old: Archimedes found the area of a segment of a parabola by enclosing it between figures made of triangles. We enclose the region between two staircases of rectangles, one inside and one outside. When the two staircases can be made as close as we like, exactly one number lies between all inner and all outer areas, and that number is the integral. This is the definition of Darboux, and the proofs use the completeness of $\mathbb{R}$ from Chapter 1 at each step. We prove that monotone functions and continuous functions are integrable, prove the rules of the integral, and show that the sums of Riemann, with one value of $f$ for each piece, give the same integral. The chapter ends with a function that has no integral. Chapter 11 then connects the integral with the derivative of Chapter 7.

## Goals

After this chapter you can:

- compute lower and upper sums of a function for a partition, and use them to find an integral from the definition, as for $x$ and $x^2$;
- prove that a bounded function is integrable with Riemann's criterion, by a partition whose upper and lower sums differ by less than $\varepsilon$;
- prove that monotone functions and continuous functions on $[a, b]$ are integrable;
- use linearity, additivity over intervals, the order of integrals and the mean value theorem for integrals to compute and to estimate integrals;
- compute a limit of sums as an integral with Riemann sums, and show that Dirichlet's function has no integral.

## Prerequisites

You need the supremum and the infimum (@def:reals-supremum) with the approximation property (@prop:reals-sup-approx), the Archimedean property (@thm:reals-archimedean) and the density of the rationals (@thm:reals-rationals-dense), all from Chapter 1. From Chapter 5 you need continuity (@def:continuous-on), from Chapter 6 the extreme value theorem (@thm:extreme-value), the intermediate value theorem (@thm:intermediate-value) and the Heine-Cantor theorem (@thm:heine-cantor). Sums with $\sum$ and proofs by induction are those of F1, Chapter 7. The chapter uses no derivatives.
