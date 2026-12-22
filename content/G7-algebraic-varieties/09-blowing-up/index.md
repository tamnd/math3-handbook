---
title: Blowing up
---

The curve $y^2 = x^3 + x^2$ crosses itself at the origin. The two branches meet there, although they go in different directions. How can we pull the crossing apart, so that the branches pass through two different points (@fig:blw-opening)? Everywhere else the curve must stay the same, and polynomials must describe it again.

::: figure fig:blw-opening {fig=g7-blw-opening width=0.95}
The node $y^2 = x^3 + x^2$, and the curve of the points $(x, y_1)$ with $y_1 = y/x$ the slope of the line through $(0, 0)$ and $(x, y)$. The origin of the first curve has two points above it, with the slopes $1$ and $-1$. The vertical line is the set of all slopes at the origin.
:::

The answer is to record a direction with every point. A point other than the origin lies on exactly one line through the origin, and nothing changes there. The origin lies on all these lines, so we replace it by the set of all of them, a projective line. This is the blow-up of the plane at the origin. Curves that meet in the origin with different tangents no longer meet.

One step is not always enough, but we prove that every plane curve without repeated components becomes smooth after finitely many blow-ups. The multiplicities of the points on the way give the intersection number of two curves at a point. They also correct the genus formula of Chapter 8 for curves with singular points.

In the last part we look at the new surfaces. The Cremona transformation of Chapter 3 becomes a morphism after three blow-ups. On a plane blown up at $r$ points a curve has a class, a row of $r + 1$ integers, and two such rows give the number of common points.

## Goals

After this chapter you can:

- write the blow-up of a point in charts, and find the strict transform of a curve in each chart;
- compute the tangent cone of a variety at a point, and see it on the exceptional curve;
- resolve the singular points of a plane curve step by step, and say why the process stops;
- find an intersection number and the genus of a singular curve from the multiplicities at the infinitely near points;
- describe the Cremona transformation and the projection of a quadric by blow-ups;
- compute the class of a curve on a blown-up plane and its self-intersection number.

## Prerequisites

From this book you need products, rational maps and complete varieties (Chapter 3), dimension (Chapter 4), local parameters (Chapter 5) and the multiplicity and the types $A_n$ of singular points (Chapter 6). Section 9.5 uses the intersection number, and Section 9.8 the theorem of Bézout (Chapter 7). Section 9.6 uses the genus and the differentials of a curve (Chapter 8).

From A7 you need the [[integral-closure|integral closure]] of a domain and its finiteness (Chapter 5), [[artinian-ring|Artinian rings]] (Chapter 3), and [[discrete-valuation-ring|discrete valuation rings]] (Chapter 10).
