---
title: Which proof is better? A look back
---

We now have two ways to prove a theorem of plane geometry. A synthetic proof works with the figure: congruent triangles, similar triangles, parallel lines and circles. A coordinate proof puts the figure on axes and computes. Both rest on the same axioms, so both give true theorems. The question is which one is shorter and clearer for a given theorem.

## When coordinates are the better tool

Coordinates do well when the statement is about midpoints, ratios on a line, parallel lines, perpendicular lines and lengths. These facts become short formulas: the midpoint is an average, parallel lines have equal slopes, and perpendicular slopes have the product $-1$. The proofs of the midpoint theorem (@ex:cop-midpoint-theorem), Varignon's theorem (@thm:cop-varignon) and Apollonius' theorem (@thm:cop-apollonius) are a few lines each.

Coordinates also remove cases. A synthetic proof often depends on the order of points on a line or on the sides of a line, and then it must look at each case. The proof of the Euler line in Chapter 9 needed a separate argument when $O$ is on a median, and the proof of Varignon's theorem in Chapter 5 was only for convex quadrilaterals. The coordinate proofs (@thm:cop-euler-line and @thm:cop-varignon) hold for all the cases at once.

Coordinates give a method, and the method needs no idea for each new problem. To find the orthocentre we did not need the large triangle of Chapter 9; we wrote two equations and solved them.

## When a synthetic proof is the better tool

A synthetic proof does well when the statement is about angles. The inscribed angle theorem (@thm:cir-inscribed) says that all inscribed angles on one arc are equal. With coordinates, an angle is hard to write down: in this book we can only say whether it is a right angle. The synthetic proof of Chapter 8 uses isosceles triangles and the angle sum, and it is short.

Square roots make computations long. The incentre of a triangle is on the bisectors of the angles. Its coordinates contain the lengths of the sides, and these are square roots (@exr:cop-incentre). The proof of @thm:ctr-incentre in Chapter 9 uses only congruent triangles.

A synthetic proof often shows why a theorem is true. The proof of the Euler line in Chapter 9 shows the triangles $GAH$ and $GDO$ with the ratio 2, and this explains the number 2 in $GH = 2\,OG$. The coordinate proof shows that the number 2 is correct, but the algebra does not show where it comes from.

The bad choice of axes in @pit:cop-special-position is a risk of the method. A synthetic proof has its own risk: a figure that shows one case only, such as an acute triangle when the theorem also covers obtuse ones.

::: remark rem:cop-both (Use both)
Many good proofs use both tools. They choose the axes with a synthetic idea, for example the altitude from $A$ as the $y$-axis in @sec:cop-centres. Or they find a fact by a computation and then look for a short synthetic reason. A result found with coordinates often suggests the synthetic proof, and a figure often suggests the good axes.
:::

## Coordinates and the axioms

In @sec:cop-axes we built axes from the axioms of Chapters 1 to 3. Each point got one pair of numbers (@thm:cop-coordinates), and the distance of two points is given by the distance formula (@eq:cop-distance). So a plane that satisfies our axioms is a copy of the set of all pairs of real numbers, with the distance formula as its distance.

The converse also holds. Take the pairs of real numbers as the points, the sets of solutions of the equations $px + qy = r$ as the lines, and the distance formula as the distance. With some work, which we do not do here, one can check that this model satisfies all eight axioms of this book. Hilbert used such a model to show that his axioms for geometry do not contradict each other, if the real numbers do not [@hilbert1902]. So the axioms describe exactly one plane, up to the choice of axes, and the coordinate plane of S10 is that plane.

## A look back

This book started with eight axioms. Chapter 1 gave the points and lines, the ruler, the two sides of a line and the protractor. Chapter 2 added the axiom SAS and proved the tests ASA and SSS. Chapter 3 added the parallel axiom, and with it the angle sum of a triangle. From these, Chapter 4 proved the facts on isosceles triangles, the perpendicular bisector and the triangle inequality, and Chapter 5 the properties and tests of a parallelogram and the midpoint theorem.

Chapter 6 used the intercept theorem to prove the tests for similar triangles, and Chapter 7 proved the theorem of Pythagoras in three ways, with the distance formula as a consequence. Chapter 8 proved the theorems on circles, and Chapter 9 found the four centres of a triangle and the Euler line. Chapter 10 gave area its own axiom and proved the area formulas. Chapter 11 added the axiom that two circles meet, and asked which figures a ruler and a compass can draw. This chapter turned the axioms into coordinates, and so joined the geometry of this book to the algebra of S14 and S15.

Each theorem of this book is a link in a chain that goes back to the axioms. The facts about shapes that earlier volumes found by measurement are now proved.

## Where the ideas go next

Coordinates are the base of the next volumes. In S17 the graphs of functions live in the coordinate plane. In S23 a point becomes an arrow from the origin, and the dot product of two arrows gives a short test for perpendicular lines that also measures angles. This answers the weakness of coordinates with angles. In calculus the tangent to a curve is found from its equation, as we found the tangent to a circle in @sec:cop-circles. In linear algebra the axes can have any number of dimensions.

::: check chk:cop-compare
1. Name one theorem of this book for which you think a coordinate proof is better, and one for which a synthetic proof is better. Give a reason for each.
2. Why is it hard to prove the inscribed angle theorem with the tools of this chapter?
3. Which chapter added the parallel axiom, and where did this chapter use it?
:::
