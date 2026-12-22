---
title: Bézout's theorem
---

A parabola and a circle are drawn five times in @fig:bzt-opening. They have four common points, or three, or two, or only one. But one count gives $4$ in every picture. How must we count common points, so that curves of degrees $d$ and $e$ always have $de$ of them?

::: figure fig:bzt-opening {fig=g7-bzt-opening width=0.98}
The parabola $y = x^2$ and five circles. The number at a common point is the order of the zero $t$ after the substitution of $(t, t^2)$ into the equation of the circle. In each picture the numbers add up to $4$.
:::

The points of the parabola are $(t, t^2)$. If we put them into the equation of a circle, we get a polynomial of degree $4$ in $t$. It has four roots, if we count multiple roots and allow complex ones. In the last picture the polynomial is $t^4$.

Most curves have no such parametrization. So we first define a number for each common point, as the dimension of a small ring. Seven rules compute it. Then we prove that the numbers add up to $de$, for every pair of curves without a common component.

The theorem bounds the number of singular points of a curve and counts its flexes. A more exact form tells us which curves pass through all common points of two others, and Pascal's theorem on hexagons is a special case. At the end we define the degree of a projective variety of any dimension and extend the count to it.

## Goals

After this chapter you can:

- compute the intersection number of two curves at a point, by rules or with a basis of monomials;
- state and prove Bézout's theorem, and find all common points with a resultant;
- bound the singular points and count the flexes of a curve;
- decide with Noether's theorem when a form is $AF + BG$;
- find the dimension and the degree of a projective variety from its Hilbert polynomial;
- count the intersection of a variety with a hypersurface with multiplicities.

## Prerequisites

From this book you need the projective Nullstellensatz (Chapter 2), local rings of points and the Segre and Veronese embeddings (Chapter 3), the dimension of hypersurface sections (Chapter 4), and tangent spaces (Chapter 5). You also need multiplicities, orders and the Hessian (Chapter 6).

From algebra you need the [[resultant|resultant]] and the Smith normal form, and from A7 the [[local-ring|local rings]], [[artinian-ring|Artinian rings]] and the [[hilbert-polynomial|Hilbert polynomial]] of a graded module (Chapter 9).
