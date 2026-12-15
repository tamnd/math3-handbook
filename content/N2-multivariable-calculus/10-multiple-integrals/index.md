---
title: Multiple integrals
---

A tent stands on a square of ground, and its roof is the graph of a function $f(x, y)$ over the square. How much air is inside? In N1 the area under a graph came from thin rectangles. Here the volume under a graph comes from thin columns. Cut the square into small squares, put on each a column whose height is a value of $f$ there, and add the volumes of the columns. @fig:mult-riemann-boxes shows sixteen columns under a curved roof. As the squares get smaller, the sum of the volumes of the columns approaches one number, the integral of $f$ over the square.

::: figure fig:mult-riemann-boxes {fig=n2-riemann-boxes width=0.6}
The lower sum of $f(x, y) = 2.2 - (x^2 + y^2)/4$ on $[0, 2] \times [0, 2]$ for the partition into 16 equal squares. Over each square the column has the smallest value of $f$ on the square as its height, which is the value at the corner farthest from the origin. The columns lie under the graph. Their total volume is $L(f, P) = 5.05$, and the integral is $8.8 - 8/3 \approx 6.133$.
:::

The definition is a copy of the definition of N1, Chapter 10, with boxes in place of intervals. The new work is in two places. First, a region of the plane such as a disc is not a box, and its edge is curved. To integrate over it we extend the function by 0 to a box, and we must show that the jumps on the edge do no harm. They do none when the edge is small in a precise sense: it has content zero. Second, a definition by sums is no way to compute. Fubini's theorem computes a double integral as two integrals in one variable, one after the other, and then the fundamental theorem of calculus applies to each.

This chapter defines the integral over a box and proves that continuous functions are integrable. It defines sets of content zero and the integral over a region whose edge has content zero. It proves Fubini's theorem on a box with full details, and it extends the theorem to regions between two graphs, where the order of integration becomes a choice. It then computes areas, volumes, masses and centres of mass. Two short sections show how a computer finds a multiple integral, by product rules and by random points, and what happens when the region or the function is not bounded. The chapter ends with what the integral of Lebesgue changes.

## Goals

After this chapter you can:

- define the integral of a bounded function over a box by lower and upper sums, and prove that continuous functions are integrable;
- show that a set has content zero, and integrate over a region whose edge has content zero;
- prove Fubini's theorem on a box, and compute double and triple integrals as iterated integrals;
- describe a region by inequalities in two orders, and change the order of integration;
- compute areas, volumes, masses, centres of mass and moments of inertia;
- estimate a multiple integral by a product rule and by random points, and compare their errors;
- explain why the two iterated integrals of an unbounded function can differ.

## Prerequisites

From N1 you need the integral of Riemann by lower and upper sums (@def:lower-sum, @def:upper-sum, @def:riemann-integral, @thm:riemann-criterion), the fundamental theorem of calculus (@thm:ftc-second), improper integrals (@def:improper-integral) and the Gaussian integral (@thm:gaussian-integral). From this volume you need compact sets (@thm:heine-borel), the extreme value theorem (@thm:extreme-value-rn), uniform continuity (@thm:uniform-continuity-rn) and the boundary of a set (@def:boundary). For @sec:mult-cubature you need the variance of a random variable from P1 (@def:variance).
