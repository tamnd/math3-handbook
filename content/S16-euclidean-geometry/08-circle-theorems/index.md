---
title: "Circles: chords, tangents and the inscribed angle"
---

Draw a circle and mark two points $A$ and $B$ on it. Choose a point $C$ on the circle above the line $AB$ and measure the angle $\angle ACB$. Then move $C$ to another place above the line and measure again. @fig:cir-opening shows three tries: each time the angle is $50^\circ$. Now put the point below the line, at $D$. The angle $\angle ADB$ is $130^\circ$, and it does not change either when $D$ moves below the line. Note that $50 + 130 = 180$.

::: figure fig:cir-opening {fig=s16-cir-opening width=0.6}
Three points $C_1$, $C_2$, $C_3$ of the circle above the chord $AB$ see it at the same angle, $50^\circ$. The point $D$ below the chord sees it at $130^\circ$.
:::

Why does the angle stay the same, and why do the two values add up to $180^\circ$? The answer is the inscribed angle theorem of @sec:cir-inscribed: an angle with its vertex on the circle is half of the angle at the centre on the same arc. Before we prove it, we need the basic facts about chords and tangents. After it, we use it for quadrilaterals whose vertices lie on a circle, and with similar triangles for chords and secants that cross.

S7 named the parts of a circle and measured its circumference and area. This chapter proves the facts about circles from the axioms of Chapters 1 to 3 and the theorems built on them. No new axiom is needed.

## Goals

After this chapter you can:

1. prove that the perpendicular from the centre to a chord bisects the chord, and find the centre of a circle from three of its points;
2. prove that a tangent is perpendicular to the radius at its point of contact, and that the two tangents from a point outside a circle are equal;
3. prove the inscribed angle theorem in each of its cases, and use it to find angles;
4. prove that the angle in a semicircle is a right angle, and its converse;
5. prove that the opposite angles of a cyclic quadrilateral add up to $180^\circ$, and the converse;
6. find lengths with the products of the pieces of crossing chords, of secants and of a tangent.

## What you need

From Chapter 1 you need the axioms of the ruler, of the two sides of a line and of the protractor, and the fact that a ray from a line stays on one side (@lem:prf-ray-one-side). From Chapter 2 you need SAS and the base angles of an isosceles triangle (@thm:cgr-base-angles). From Chapter 3 you need the exterior angle inequality (@thm:pll-exterior-inequality), the angle sum (@thm:pll-angle-sum) and the exterior angle theorem (@cor:pll-exterior-angle). From Chapter 4 you need the larger side theorem (@thm:iso-larger-side), the shortest segment (@thm:iso-shortest), RHS (@thm:iso-rhs) and the perpendicular bisector (@thm:iso-perp-bisector). From Chapter 5 you need the diagonals of a convex quadrilateral (@lem:pgm-diagonals) and of a rectangle (@thm:pgm-rectangle-rhombus). @sec:cir-power uses the test AA (@thm:smr-aa) of Chapter 6, and some examples use the theorem of Pythagoras of Chapter 7. From S7, Chapter 8, you need the words centre, radius, diameter and semicircle.

::: note {for=teachers}
The chapter follows Book III of Euclid's *Elements* [@heath1908, Volume 2], with the facts of position proved where Euclid takes them from the figure. The main result is the inscribed angle theorem (@thm:cir-inscribed). Its proof has three cases, according to where the centre lies, and a class should see all three: a proof that covers only the case with the centre inside the angle is incomplete, as @pit:cir-one-case explains. A short way into it is the opening experiment, with a large circle on the board and a protractor. @lem:cir-inside, on the points of a chord, carries most of the facts of position. A class can accept it and read its proof later. Sections 1 and 2 fit two lessons, Section 3 two, Section 4 one and Section 5 one or two. @exr:cir-all-isosceles finishes the false proof of @pit:cgr-all-isosceles from Chapter 2.
:::
