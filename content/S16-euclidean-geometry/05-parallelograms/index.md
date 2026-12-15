---
title: Parallelograms and the midpoint theorem
---

Draw any four points on a sheet of paper and join them one after another to make a quadrilateral. Mark the midpoint of each side, and join the four midpoints in order. @fig:pgm-opening shows two tries. The new quadrilateral is a parallelogram each time. Try a long thin quadrilateral, or one with a dent. The result is still a parallelogram.

::: figure fig:pgm-opening {fig=s16-pgm-opening width=0.83}
Two quadrilaterals $ABCD$ and the quadrilaterals $PQRS$ of the midpoints of their sides. (a) A convex quadrilateral. (b) A quadrilateral with a dent at $D$. In both, $PQRS$ looks like a parallelogram.
:::

A drawing cannot show why this is so, and it cannot show that it happens for every quadrilateral. So we need a proof. The proof is short, but it needs two tools that we do not have yet. The first is a set of tests that tell when a quadrilateral is a parallelogram. The second is the midpoint theorem: the segment that joins the midpoints of two sides of a triangle is parallel to the third side and is half as long. The chapter builds the two tools and proves the result in @sec:pgm-intercepts.

S7 met the parallelogram, the rectangle, the rhombus and the square, and it measured their sides and angles. Here we prove their properties from the axioms, and we test each converse. Some converses are true and some are false, and a proof must know which.

## Goals

After this chapter you can:

1. prove that a parallelogram has equal opposite sides, equal opposite angles and diagonals that bisect each other;
2. prove that a quadrilateral is a parallelogram with one of four tests;
3. tell a rectangle, a rhombus and a square by their diagonals, and give a counterexample for each false converse;
4. prove the midpoint theorem and its converse, and use them to find lengths;
5. prove that parallel lines which cut equal pieces from one transversal cut equal pieces from every transversal, and use this to divide a segment into equal parts;
6. prove that the midpoints of the sides of a quadrilateral form a parallelogram.

## What you need

From Chapter 1 you need the axioms of plane separation and of the protractor (@def:prf-axiom-plane and @def:prf-axiom-protractor). From Chapter 2 you need the tests SAS, ASA and SSS. From Chapter 3 you need the tests for parallel lines (@thm:pll-alternate-parallel and @cor:pll-corresponding-parallel) and the fact that parallel lines make equal alternate angles (@thm:pll-parallel-alternate). You also need Axiom 6 (@def:pll-axiom-parallel), convex polygons (@def:pll-convex) and the angle sum of a quadrilateral (@thm:pll-polygon-sum). From S7, Chapter 3, you need the names of the special quadrilaterals.

::: note {for=teachers}
The chapter is about converses. Each property of a parallelogram has a converse that is a test, and each test of a rectangle or a rhombus has false relatives that students guess from pictures. @pit:pgm-false-converses collects the counterexamples, and @exr:pgm-true-false practises them. The proofs also need care with sides of lines. A figure shows that the diagonals of a parallelogram cross, but a proof must show it, and @lem:pgm-diagonals does this with the protractor axiom. A class can accept the lemma and read its proof later. The midpoint theorem (@thm:pgm-midpoint) has the longest proof of the chapter; it is worth doing in two columns on the board. Sections 1 and 2 fit two lessons, Section 3 one, Section 4 one and Section 5 one or two. Chapter 6 uses the equal intercepts theorem (@thm:pgm-equal-intercepts) to start the theory of similar triangles.
:::
