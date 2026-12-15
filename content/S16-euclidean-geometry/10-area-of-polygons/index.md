---
title: Area from rectangles to any polygon
---

Three unit squares, glued along their sides, make an L-shaped figure with the area 3. A square with the side $\sqrt3$ should have the area 3 too (@fig:ara-opening). Two questions hide in this sentence. First, what does it mean that a square with the side $\sqrt3$ has the area 3? No unit square, and no part of one with a side that is a fraction of the unit, fits a whole number of times along its side, so we cannot count squares. Second, can we cut the L into pieces and lay the pieces out again as the square? Equal areas suggest that we can, but a suggestion is not a proof.

::: figure fig:ara-opening {fig=s16-ara-opening width=0.6}
(a) Three unit squares make an L with the area 3. (b) A square with the side $\sqrt3 \approx 1.73$. Can the L be cut into pieces that make the square?
:::

In S3 you measured area by counting squares, and in S7, Chapter 7, you found the areas of a parallelogram, a triangle and a trapezoid by cutting and moving pieces. Chapters 6 and 7 of this book used those formulas. This chapter puts them on axioms. Axiom 7 lists four properties of area, and from them we prove the formulas, the old facts about triangles between parallel lines, and new results. At the end we answer the second question. Two polygons with the same area can always be cut into the same pieces. This is the theorem of Bolyai and Gerwien, and it fails in space, as Max Dehn showed in 1900 [@oconnor2014d].

## Goals

After this chapter you can:

1. state the axioms of area and say why the area of a rectangle is taken as an axiom;
2. prove the area formulas for the parallelogram, the triangle and the trapezoid from the axioms, without similar triangles;
3. prove that triangles on the same base between the same parallels have equal areas, and use the converse;
4. prove facts about lengths and areas with areas, such as the fact that a median halves a triangle;
5. find the area of any polygon by cutting it into triangles;
6. cut a triangle into pieces that make a rectangle, and explain the theorem of Bolyai and Gerwien.

## What you need

From this book you need the congruence tests (@def:cgr-axiom-sas, @thm:cgr-asa, @thm:cgr-sss and the test RHS, @thm:iso-rhs) and the distance from a point to a line (@def:iso-distance-to-line). You also need the properties and tests of a parallelogram (@thm:pgm-properties and @thm:pgm-tests), the fact that parallel lines are equally far apart (@cor:pgm-parallel-segments) and the midpoint theorem (@thm:pgm-midpoint). From S7, Chapter 7, you need the area formulas as facts, and from S12, Chapter 7, square roots.

::: note {for=teachers}
Chapter 6 proved the intercept theorem with the triangle formula, and Chapter 7 used it in the proofs of Euclid and Garfield. Both chapters promised that this chapter proves the formula from the area axioms without them. Keep the promise in class. The proofs in @sec:ara-formulas use Chapters 1 to 5 only, and @sec:ara-same-base uses only these proofs. After that, similar triangles and the theorem of Pythagoras are free to use again. Sections 1 and 2 need a lesson each. Sections 3 and 4 fit one lesson, and so does Section 5. @sec:ara-bolyai is for strong groups: the step from a triangle to a rectangle is a good paper-cutting lesson for everyone, and the rest of the proof can be told rather than written.
:::
