---
title: Plane cubics and the chord-and-tangent rule
---

A problem in the Arithmetica of Diophantus asks for a square that becomes a cube when 2 is added to it. The answer $25 + 2 = 27$ gives the point $(3, 5)$ on the curve $y^2 = x^3 - 2$. Bachet printed the Greek text with a Latin translation in 1621, and his commentary found more rational points from this one [@bachet1621]. The tangent to the curve at $(3, 5)$ meets the curve in one more point, and that point is $(129/100, 383/1000)$. So
$$ \left( \frac{383}{1000} \right)^2 + 2 = \left( \frac{129}{100} \right)^3 , $$
as $146\,689 + 2\,000\,000 = 2\,146\,689 = 129^3$. @fig:cubc-opening shows the curve, the tangent and the new point.

::: figure fig:cubc-opening {fig=t4-cubc-opening width=0.8}
The real points of $y^2 = x^3 - 2$. The tangent at $(3, 5)$ has slope $27/10$ and meets the curve again at $(129/100, 383/1000)$. The reflection $(129/100, -383/1000)$ in the $x$-axis is also on the curve; @sec:cubc-chord-tangent calls it $(3, 5) + (3, 5)$.
:::

Lines through known points are the main tool of this book. A line meets a conic in two points, so one rational point of a conic gives all the others, as T1 showed. A line meets a cubic curve in three points. So two rational points, or one point and its tangent, give a third. This is the chord-and-tangent rule. Chapter 2 shows that it makes the points of a cubic into a group, and the rest of the book studies that group.

To make "three points" exact we need three things. Points at infinity: the vertical line through $(3, 5)$ and $(3, -5)$ meets the curve only twice in the plane, and its third point lies at infinity. Multiplicity: the tangent at $(3, 5)$ meets the curve there twice. And the algebraic closure: the line $y = 0$ meets $y^2 = x^3 - 2$ at $x = \sqrt[3]{2}$ and at two complex points. Sections 1.2 and 1.3 set up the projective plane over any field and the multiplicity of an intersection. Section 1.4 finds the cubics on which the rule fails, those with a singular point. Section 1.5 states the rule, with formulas. Section 1.6 shows that the nonsingular cubic $y^2 = x^3 - x$ cannot be parametrized by rational functions, unlike every conic.

Four curves run through this chapter and the whole of T4:

- $y^2 = x^3 - 2$, with the point $(3, 5)$ of Diophantus;
- $y^2 = x^3 + 1$, with the six rational points $O$, $(-1, 0)$, $(0, \pm 1)$, $(2, \pm 3)$;
- $y^2 = x^3 - x$, with only the rational points $O$, $(0, 0)$ and $(\pm 1, 0)$;
- $y^2 + y = x^3 - x$, on which the multiples of $(0, 0)$ are $(1, 0)$, $(-1, -1)$, $(2, -3)$, $(1/4, -5/8)$, $(6, 14)$ and so on.

Here $O$ is the point at infinity of Section 1.2.

## Goals

After this chapter you can:

- compute with homogeneous coordinates in the projective plane over any field, and count the points of $\mathbb{P}^2(\mathbb{F}_q)$;
- pass between an affine equation $f(x, y) = 0$ and its homogeneous form, and find the points at infinity of a curve;
- find the intersection multiplicity of a line and a curve at a point, the tangent at a point, and the flexes of a cubic;
- test a cubic for singular points with the gradient, and decide whether a singular point is a node or a cusp;
- decide whether $y^2 = f(x)$ is nonsingular from the discriminant of $f$;
- compute the third point $P * Q$ and the sum $P + Q$ on a cubic by the chord-and-tangent rule, by hand, by formula and with exact rationals in Go;
- parametrize a singular cubic by the lines through its singular point, and prove that $y^2 = x^3 - x$ has no rational parametrization.

## Prerequisites

From T1, Chapter 9, you need [[rational-point|rational points]] of a curve and the line through one point of a conic (@prop:dio-conic-line), the equation $y^2 = x^3 - 2$ (@prop:dio-mordell-minus-two), and Fermat's [[infinite-descent|infinite descent]] with his right triangle theorem (@thm:dio-right-triangle). From A5 you need the [[formal-derivative|formal derivative]] (@def:sepn-formal-derivative) and [[multiple-root|multiple roots]] (@thm:sepn-multiple-root), the [[polynomial-discriminant|discriminant of a polynomial]] (@def:cgal-discriminant), [[finite-field|finite fields]] (@def:ffld-finite-field), the [[algebraic-closure|algebraic closure]] (@def:aclo-closure) and [[purely-transcendental-extension|purely transcendental extensions]] (@def:aclo-pure). From A1 you need [[homogeneous-coordinates|homogeneous coordinates]] (@def:homogeneous-coordinates) and the subspaces of $K^3$. The elliptic curves of N5, Chapter 13, appear only in the notes.
