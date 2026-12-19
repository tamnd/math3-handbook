---
title: Plane cubics and the chord-and-tangent rule
---

A problem in the Arithmetica of Diophantus asks for a square that becomes a cube when 2 is added to it. The answer $25 + 2 = 27$ gives the point $(3, 5)$ on the curve $y^2 = x^3 - 2$. Bachet printed the Greek text with a Latin translation in 1621, and his commentary found more rational points from this one [@bachet1621]. The tangent to the curve at $(3, 5)$ meets the curve in one more point, and that point is $(129/100, 383/1000)$. So
$$ \left( \frac{383}{1000} \right)^2 + 2 = \left( \frac{129}{100} \right)^3 , $$
as $146\,689 + 2\,000\,000 = 2\,146\,689 = 129^3$. @fig:cubc-opening shows the curve, the tangent and the new point.

::: figure fig:cubc-opening {fig=t4-cubc-opening width=0.8}
The real points of $y^2 = x^3 - 2$. The tangent at $(3, 5)$ has slope $27/10$ and meets the curve again at $(129/100, 383/1000)$. The reflection $(129/100, -383/1000)$ in the $x$-axis is also on the curve; @sec:cubc-chord-tangent calls it $(3, 5) + (3, 5)$.
:::

A line meets a cubic in three points, so two rational points, or one point and its tangent, give a third. This is the chord-and-tangent rule, which Chapter 2 makes a group law. Sections 1.2 and 1.3 set up points at infinity and multiplicity, Section 1.4 finds the cubics on which the rule fails, and Section 1.5 states it. Section 1.6 shows that $y^2 = x^3 - x$, unlike a conic with a rational point, has no parametrization by rational functions.

Four curves run through T4:

- $y^2 = x^3 - 2$, with the point $(3, 5)$ of Diophantus;
- $y^2 = x^3 + 1$, with the six rational points $O$, $(-1, 0)$, $(0, \pm 1)$, $(2, \pm 3)$;
- $y^2 = x^3 - x$, with only the rational points $O$, $(0, 0)$ and $(\pm 1, 0)$;
- $y^2 + y = x^3 - x$, on which the multiples $2P, 3P, \dots$ of $P = (0, 0)$ are $(1, 0)$, $(-1, -1)$, $(2, -3)$, $(1/4, -5/8)$, $(6, 14)$ and so on.

Here $O$ is the point at infinity.

## Goals

After this chapter you can:

- compute in the projective plane, and find intersection multiplicities, tangents and flexes;
- find singular points, and decide from the discriminant whether $y^2 = f(x)$ is nonsingular;
- compute $P * Q$ and $P + Q$ by hand and in Go;
- prove that $y^2 = x^3 - x$ has no rational parametrization.

## Prerequisites

From T1, Chapter 9, you need [[rational-point|rational points]] of a curve and the line through one point of a conic (@prop:dio-conic-line), the equation $y^2 = x^3 - 2$ (@prop:dio-mordell-minus-two), and Fermat's [[infinite-descent|infinite descent]]. Descent rules out $x^4 \pm y^4 = z^2$ (@thm:dio-fermat-four, @lem:dio-four-minus) and gives his right triangle theorem (@thm:dio-right-triangle). From A5 you need the [[formal-derivative|formal derivative]] (@def:sepn-formal-derivative) and [[multiple-root|multiple roots]] (@thm:sepn-multiple-root), the [[polynomial-discriminant|discriminant of a polynomial]] (@def:cgal-discriminant, @prop:cgal-cubic-formula), [[finite-field|finite fields]] (@def:ffld-finite-field), the [[algebraic-closure|algebraic closure]] (@def:aclo-closure) and [[purely-transcendental-extension|purely transcendental extensions]] with the circle and Lüroth's theorem (@def:aclo-pure, @prop:aclo-circle, @thm:aclo-luroth). From A1 you need [[homogeneous-coordinates|homogeneous coordinates]] (@def:homogeneous-coordinates) and the subspaces of $K^3$. The elliptic curves of N5, Chapter 13, appear only in the notes.
