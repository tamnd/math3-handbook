---
title: "Why do three lines meet in one point? The centres of a triangle"
---

The front matter of this book asked a question. Cut a triangle out of paper. Fold it through one corner so that the opposite side falls along itself. Unfold it, and do the same at the other two corners. The three creases meet at one point (@fig:ctr-opening (a)). For a long thin triangle with an obtuse angle, the creases do not reach each other on the paper. The lines of the creases, drawn on the table, still meet at one point (@fig:ctr-opening (b)).

::: figure fig:ctr-opening {fig=s16-ctr-opening width=0.87}
The three folds of a paper triangle. Each fold goes through a corner and lies at right angles to the opposite side. The dotted segments extend a side beyond the paper. In each triangle the three folds meet at the point $H$.
:::

Two lines that are not parallel always meet. Three lines usually do not: two of them meet, and the third line misses that point. So the folds hide a reason. A drawing can show the point for one triangle, up to the width of a pencil line. It cannot show it for every triangle.

A triangle has four such points, and each answers a question of the same kind. The perpendicular bisectors of the three sides meet at one point, the angle bisectors meet at one point, and the lines from the vertices to the midpoints of the opposite sides meet at one point. The folds of the paper are the fourth case. Each proof uses a theorem from an earlier chapter: the loci of Chapter 4, the midpoint theorem of Chapter 5 and similar triangles of Chapter 6. In @sec:ctr-orthocentre we answer the question of the folds, and in @sec:ctr-euler-line we find that three of the four points always lie on one line.

## Goals

After this chapter you can:

1. say what it means for three lines to be concurrent, and prove it by finding the point on two of the lines and checking it on the third;
2. prove that the perpendicular bisectors of a triangle meet at the centre of the circle through the vertices, and find this point for acute, right and obtuse triangles;
3. prove that the angle bisectors meet at the centre of the circle that touches the three sides, and find its radius from the area;
4. prove that the medians meet at a point that divides each of them in the ratio $2 : 1$;
5. prove that the altitudes meet at one point, and explain the paper folds of the front matter;
6. prove that the circumcentre, the centroid and the orthocentre lie on the Euler line, with $GH = 2\,OG$.

## What you need

From Chapter 1 you need the theorem of Pasch (@exr:prf-pasch) and the sides of a line (@lem:prf-ray-one-side). From Chapter 3 you need the parallel axiom (@def:pll-axiom-parallel) and its corollaries on parallel and perpendicular lines. From Chapter 4 you need the perpendicular bisector theorem (@thm:iso-perp-bisector), the angle bisector theorem (@thm:iso-angle-bisector) and the shortest distance to a line (@thm:iso-shortest). From Chapter 5 you need the midpoint theorem (@thm:pgm-midpoint) and the properties of a parallelogram (@thm:pgm-properties), and from Chapter 6 the tests AA and SAS for similar triangles (@thm:smr-aa and @thm:smr-sas).

::: note {for=teachers}
The chapter has one method, stated in @rem:ctr-method: find the point on two of the lines, and show that it has the property that defines the third line. Each of the four main theorems uses it. The proofs are short because Chapters 4 to 6 did the work. @sec:ctr-concurrent adds two lemmas on lines that cross inside a triangle. They close a gap that most school books leave open, but a class can accept them and come back to the proofs later. The incentre proof checks the condition on the feet in @thm:iso-angle-bisector (b), as Chapter 4 promised. The orthocentre proof by a larger triangle (@thm:ctr-orthocentre) pleases most students; it is worth asking them first to try to prove the result directly. Paper, scissors and a set square are enough for the opening, and a class can fold all four kinds of lines (@exr:ctr-folds). Sections 1 and 2 fit one lesson each, Sections 3 to 5 one lesson each, and Section 6 one lesson with the nine-point circle as an extra.
:::
