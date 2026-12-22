---
title: Plane curves and their singularities
---

Six curves of degree $3$ and $4$ are drawn in @fig:pcrv-opening, each with one marked point. At the first point the curve crosses itself, at the third it has a corner, and at the fourth two parts of it touch. The last curve looks smooth, but both partial derivatives of its equation vanish at the marked point. How can we tell such points apart without a picture, over any field?

::: figure fig:pcrv-opening {fig=g7-pcrv-opening width=0.95}
The real points of six curves. Each is singular at the marked point, the origin. Their equations are $y^2 = x^3 + x^2$, $y^2 = x^3 - x^2$ and $y^2 = x^3$ in the first row, and $y^2 - y^3 = x^4$, $(x^2 + y^2)^2 + 3x^2y = y^3$ and $y^3 = x^4$ in the second row.
:::

The first tool is simple. Move the point to the origin and keep only the terms of the lowest degree. For $y^2 = x^3 + x^2$ these terms are $y^2 - x^2 = (y - x)(y + x)$. The degree $2$ is the multiplicity of the point, and the two factors are its tangent lines.

The lowest terms cannot separate the third curve from the fourth: both have the terms $y^2$. There we complete a square, as for a quadratic equation, but with power series as coefficients. If the characteristic is not $2$, every double point looks like the origin on $y^2 = x^{n + 1}$ for exactly one $n$, or it lies on a component that is counted twice.

The determinant of the second derivatives finds the points where the tangent line fits too well. With one such point we bring every smooth cubic to the form $y^2 = x^3 + ax + b$, if the characteristic is not $2$ or $3$. At the end we count the curves of degree $d$ that have given multiplicities at given points.

## Goals

After this chapter you can:

- find the multiplicity and the tangent lines of a plane curve at a point, also at infinity;
- compute the order of a function at a smooth point of a curve;
- decide the type $A_n$ of a double point by completing a square with power series;
- find the flexes of a curve with its Hessian, and say when the method fails;
- bring an irreducible cubic to normal form and read off whether it is smooth, nodal or cuspidal;
- count the conditions that points with multiplicities impose on curves of degree $d$.

## Prerequisites

From this book you need projective space with its changes of coordinates (Chapter 2), the local ring of a point and rational varieties (Chapter 3), dimension (Chapter 4) and smooth points (Chapter 5).

From A7 you need the [[adic-completion|completion]] of a ring with Hensel's lemma (Chapter 8), [[discrete-valuation-ring|discrete valuation rings]] (Chapter 10) and [[regular-local-ring|regular local rings]] (Chapter 11). For one second proof you need the [[local-multiplicity|multiplicity of a local ring]] (Chapter 9).
