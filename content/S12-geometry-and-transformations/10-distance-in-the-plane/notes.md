---
title: Notes
---

## History

The idea to name a point by two numbers is old. Greek writers such as Apollonius described curves by lengths measured from fixed lines [@stillwell2010]. But the method of this chapter, which turns a figure into an equation, comes from France in the 1630s. Pierre de Fermat wrote about lines and curves with two unknown lengths in the 1630s, but his work was printed only after his death [@oconnor2002f]. René Descartes published *La Géométrie* in 1637, as an appendix to his *Discourse on the Method* [@oconnor1997d]. The name "Cartesian coordinates" comes from the Latin form of his name, Cartesius.

Neither Fermat nor Descartes drew the axes as we do. They used one line and measured the second length at an angle to it. Negative coordinates and two axes at a right angle came later. Stillwell [@stillwell2010] tells how the new method joined algebra and geometry, so that a problem on circles could become a problem on equations.

::: note {for=history}
Did you know? The first sentence of *La Géométrie* says that every problem of geometry can be reduced to the lengths of some straight lines. Descartes then used his method on an old problem of Pappus about lines, which the Greek geometers had left open [@oconnor1997d].
:::

## Where this leads

S14 uses the squares of distances to test for right angles and to find points at equal distances. S15 meets the circle $x^2 + y^2 = 13$ and finds where it crosses a parabola, with the distance from the origin $\sqrt{x^2 + y^2}$ of @prop:dist-origin. S16 proves theorems of geometry with coordinates and the distance formula. In S23, a vector from $(x_1, y_1)$ to $(x_2, y_2)$ has the length of @thm:dist-formula, and in space the length of a vector has three squares, as in @thm:dist-space-diagonal. A later book on trigonometry writes the points of the circle $x^2 + y^2 = r^2$ as $(r\cos t, r\sin t)$.

In the Lean library Mathlib, the plane of this chapter is `EuclideanSpace ℝ (Fin 2)`. The theorem `EuclideanSpace.dist_eq` says that the distance is the root of the sum of the squares of the differences of the coordinates, which is @thm:dist-formula. The point `midpoint ℝ A B` is the midpoint, and `Metric.sphere C r` is the circle with the centre $C$ and the radius $r$ [@mathlib2026]. Mathlib also has the product `ℝ × ℝ`, but its distance is the larger of the two differences, not the distance of this chapter.

## Other books

Gelfand, Glagoleva and Kirillov [@gelfand1990] wrote a short book on the method of coordinates for school students, with distances, circles and points in space. Kodaira [@kodaira1996] gives the distance formula, the midpoint and the equation of a circle in the Japanese grade 10. Jacobs [@jacobs2003] has a chapter on coordinate geometry with many problems on the distance and the midpoint.
