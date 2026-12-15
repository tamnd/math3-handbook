---
title: Green's theorem
---

The fundamental theorem of calculus says that $\int_a^b f'(x) \, dx = f(b) - f(a)$. The integral of a derivative over an interval depends only on the values of the function at the two end points, which form the boundary of the interval. Green's theorem is the same statement one dimension higher. The double integral of a combination of partial derivatives over a region of the plane depends only on the values of the field on the boundary curve of the region:
$$ \int_{\partial D} P \, dx + Q \, dy = \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA . $$

@fig:green-circulation-cells shows the idea. Cut the region into small squares and go around each square counterclockwise. Each inner edge is used twice, once in each direction, so its contributions cancel. Only the edges on the boundary of the region remain. For each small square the line integral around it is close to its area times the number $\partial Q / \partial x - \partial P / \partial y$ at its centre, and the sum of these terms is a Riemann sum of the double integral.

::: figure fig:green-circulation-cells {fig=n2-circulation-cells width=0.8}
A region cut into the squares of a grid of side $1/2$. Each square carries a small counterclockwise circle of arrows. On an edge that two squares share, the two arrows point in opposite directions and their line integrals cancel. The bold curve is the boundary of the union of the squares, with the arrows that remain.
:::

We prove the theorem first for a rectangle, where it follows from Fubini's theorem and the fundamental theorem of calculus. Then we prove it for the regions of Chapter 10 that are bounded by two graphs in both directions, and for the regions that we can cut into finitely many such pieces. This includes regions with holes, such as an annulus. The general theorem for a region bounded by a piecewise $C^1$ simple closed curve needs the Jordan curve theorem, and we state it without proof. Then we use the theorem to compute areas by line integrals, which is how a planimeter and the shoelace formula for polygons work. At the end we read the theorem a second time, as a statement about the flux of a field across a curve.

## Goals

After this chapter you can:

- state Green's theorem and orient the boundary of a region, also when the region has holes;
- prove the theorem for a rectangle and for an elementary region, and explain why the inner edges cancel;
- use the theorem in both directions, to compute line integrals by double integrals and double integrals by line integrals;
- compute the area of a region by a line integral, and the area of a polygon by the shoelace formula;
- compute the circulation of a field around a curve and its flux across the curve, and relate them to the scalar curl and the divergence.

## Prerequisites

From N1 you need the fundamental theorem of calculus and the substitution rule (@thm:ftc-second, @thm:substitution). From Chapter 4 you need partial derivatives (@def:partial-derivative).

From Chapter 10 you need the double integral over a box and over a region, Fubini's theorem for both, and the additivity of the integral (@def:riemann-integral-box, @def:integral-over-region, @thm:fubini-box, @thm:fubini-region, @prop:volume-additive). From Chapter 12 you need vector fields and their line integrals along piecewise $C^1$ curves (@def:vector-field, @def:line-integral-vector), the effect of a reparametrization and of a change of direction (@thm:line-integral-reparametrization), and the winding number (@def:winding-number).
