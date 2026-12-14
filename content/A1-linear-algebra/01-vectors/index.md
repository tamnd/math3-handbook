---
title: Vectors
---

::: figure fig:vectors-opening {fig=a1-vectors-opening width=0.85}
One vector, two views. The arrow says "3 east and 2 north", and the column on the right holds the same two numbers. The grey arrows have the same length and direction, so they are the same vector drawn from other starting points.
:::

A robot on a grid can make two kinds of moves. Move $\mathbf{u}$ takes it 2 squares east and 1 north; move $\mathbf{v}$ takes it 1 square east and 3 north. It may also make a move backwards, or a part of a move. Can the robot get from the origin to the point $(8, 9)$? Which points can it reach with whole moves, and which with parts of moves? The question needs two ideas at once: an arrow that you can draw, and a list of numbers that you can compute with. A vector is both.

This chapter builds the two views side by side. In the plane and in space you can draw every idea before you prove it. The sum of two arrows is the diagonal of a parallelogram. The dot product is a length times a shadow. A plane is fixed by one arrow that stands at right angles to it. The algebra then works with any number of entries, where pictures stop, and there linear algebra does most of its work. @sec:linear-combinations answers the robot question.

## Goals

After this chapter you can:

- compute sums, multiples, linear combinations, dot products, lengths, angles and cross products of vectors;
- decide whether a vector lies in the span of other vectors in $\mathbb{R}^2$ and $\mathbb{R}^3$, and describe the span as a line, a plane or all of space;
- prove the Cauchy-Schwarz inequality and the triangle inequality, and explain them with a picture;
- write the equations of lines and planes, and find the distance from a point to a plane;
- explain which facts about vectors hold in $\mathbb{R}^n$ for every $n$ and which hold only in $\mathbb{R}^3$.

## Prerequisites

You need the school algebra of coordinates in the plane, the theorem of Pythagoras, the cosine rule for a triangle, and the solution of two [[linear-equation>|linear equations]] in two unknowns. From the companion volume on proofs, this chapter uses the language of [[set>|sets]], as $\{\, x \mid \dots \,\}$, and a vector with $n$ entries is read once as a [[function>]] on $\{1, \dots, n\}$.
