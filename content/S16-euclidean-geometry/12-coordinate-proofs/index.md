---
title: "Coordinates prove it too"
---

Draw axes on squared paper and mark the triangle with the vertices $A = (0, 6)$, $B = (-2, 0)$ and $C = (3, 0)$ (@fig:cop-opening). Chapter 9 gave this triangle three centres: the circumcentre $O$, the centroid $G$ and the orthocentre $H$. Here they are $O = (\tfrac12, \tfrac52)$, $G = (\tfrac13, 2)$ and $H = (0, 1)$. From $H$ to $G$ the coordinates grow by $\tfrac13$ and $1$, and from $G$ to $O$ by $\tfrac16$ and $\tfrac12$, which is half as much in the same direction. So the three points lie on one line, and $GH = 2\,OG$. This is the Euler line of Chapter 9, found with fractions and no similar triangles.

::: figure fig:cop-opening {fig=s16-cop-opening width=0.5}
The triangle with the vertices $A = (0, 6)$, $B = (-2, 0)$ and $C = (3, 0)$. Its circumcentre $O$, its centroid $G$ and its orthocentre $H$ lie on one line, the dashed line.
:::

One triangle with numbers proves nothing about other triangles. But if we write letters in place of the numbers, the same computation works for every triangle. Can algebra prove the theorems of this book in this way? And is a proof with algebra as good as a proof with congruent triangles?

This chapter answers both questions. First it builds the axes from our axioms, so that the coordinates of a point and the distance formula of Chapter 7 rest on the same base as the rest of the book. Then it describes lines by equations and proves the tests for parallel and perpendicular lines with slopes. With these tools we prove theorems from Chapters 5 to 9 again: the diagonals of a parallelogram, the midpoint theorem, Varignon's theorem, the centroid, the orthocentre and the Euler line. The equation of a circle gives tangents and the angle in a semicircle. The last section compares the two kinds of proof and looks back over the book.

## Goals

After this chapter you can:

1. explain how axes and coordinates come from the axioms, and use the distance, midpoint and section formulas;
2. write the equation of a line, and decide from the slopes whether two lines are parallel or perpendicular, with a proof of the test;
3. choose axes that make a coordinate proof short without losing cases, and count the letters that a general figure needs;
4. prove theorems on parallelograms, midpoints and the centres of a triangle with coordinates;
5. find the centre and the radius of a circle from its equation, and the tangent at a point of it;
6. decide for a given theorem whether a proof with coordinates or a proof with congruent and similar triangles is the better tool.

## What you need

From Chapter 1 you need the ruler axiom (@def:prf-axiom-ruler), betweenness (@def:prf-between) and the perpendicular at a point (@thm:prf-perpendicular-unique). From Chapter 3 you need the perpendicular from a point (@thm:pll-perpendicular-exists) and the facts on parallel and perpendicular lines (@cor:pll-corresponding-parallel and @cor:pll-perp-to-parallel). From Chapters 4 and 5 you need the triangle inequality (@thm:iso-triangle-inequality), the perpendicular bisector theorem (@thm:iso-perp-bisector) and the properties and tests of a parallelogram (@thm:pgm-properties and @thm:pgm-tests). From Chapter 7 you need the theorem of Pythagoras, its converse and the distance formula (@thm:pyt-similar, @thm:pyt-converse and @cor:pyt-distance). From the earlier volumes you need the slope of a line and the equation $y = mx + k$ (S14, Chapters 2 to 5). You also need completing the square, the discriminant and the product of the roots of a quadratic equation (S15, Chapters 7, 8 and 11).

Sections 1 to 3 and Section 6 need only Chapters 1 to 7, except the last part of Section 3, on area, which uses Chapter 10. Section 4 proves the facts of Chapter 9 again and uses its names, and Section 5 uses the tangent and the power of a point from Chapter 8. A reader who comes here right after Chapter 7 can read Sections 4 and 5 with the definitions of those chapters at hand.

::: note {for=teachers}
The chapter has two aims. The first is to close a gap: earlier volumes took coordinates as given, and Chapter 7 used them for the distance formula. @sec:cop-axes builds them from the axioms of Chapters 1 to 3, and @sec:cop-lines proves the equation of a line and the slope tests from them. A class can read these two sections quickly, but the slope test for perpendicular lines (@thm:cop-perpendicular) deserves a full lesson, because it ties the theorem of Pythagoras to the algebra of S14. The second aim is the method itself, in @sec:cop-choosing and @sec:cop-centres. The rule of counting letters in @pit:cop-special-position helps students to see when a choice of axes loses cases. The proofs of the orthocentre and the Euler line in @sec:cop-centres are good to set side by side with the proofs of Chapter 9: let students say which one they find more convincing and why. @sec:cop-compare is a discussion lesson. Sections 1 and 2 fit two lessons, Sections 3 and 4 two lessons, Section 5 one lesson and Section 6 one lesson.
:::
