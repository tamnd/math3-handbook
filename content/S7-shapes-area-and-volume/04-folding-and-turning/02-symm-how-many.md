---
title: How many lines?
---

Some shapes have no line of symmetry, some have one, and some have many. In this section you count the lines of symmetry of the shapes you know.

## Rectangles, squares and triangles

Cut a [[rectangle]] from paper and fold it. A fold that puts the two short sides together is a line of symmetry. A fold that puts the two long sides together is a second one. @fig:symm-shapes-lines shows these two lines and the lines of four more shapes.

::: figure fig:symm-shapes-lines {fig=s7-symm-shapes-lines width=1.0}
The lines of symmetry of a rectangle, a [[square]], an equilateral triangle, an isosceles triangle and a scalene triangle.
:::

A square has the two lines of a rectangle, and two more: the folds from corner to corner. An equilateral triangle has three lines. Each of them goes from a corner to the middle of the side across from it. An isosceles triangle has one line, between its two equal sides. A scalene triangle has no line of symmetry. Its three sides have three different lengths, so no fold can put a side on a side of the same length.

::: pitfall pit:symm-diagonal (The diagonal of a rectangle)
Lan says, "The line from corner to corner cuts the rectangle into two triangles of the same size. So it is a line of symmetry." Fold the rectangle along this line and look at @fig:symm-rect-diagonal. The corner B lands on $B'$, outside the rectangle. The two triangles are the same size and shape, but the fold does not put one on the other. So the line is not a line of symmetry. A rectangle that is not a square has only two lines of symmetry.
:::

::: figure fig:symm-rect-diagonal {fig=s7-symm-rect-diagonal width=0.45}
Fold the rectangle ABCD along AC. The corner B lands on $B'$, above the side DC, so the halves do not match.
:::

There is a second way to see this. By @prop:symm-point-image, B and its image are joined by a segment at a right angle to the fold. If B lands on D, the segment BD must be perpendicular to AC. In a rectangle that is not a square, BD is not perpendicular to AC, so B cannot land on D.

## Regular polygons

In Chapter 3 you met the regular polygons. All their sides have the same length, and all their angles are the same size. Look at @fig:symm-regular. The regular pentagon has 5 lines of symmetry. The regular hexagon has 6. The square, which is a regular polygon with 4 sides, has 4. The equilateral triangle has 3. Is there a rule?

::: figure fig:symm-regular {fig=s7-symm-regular width=1.0}
(a) A regular pentagon: 5 lines. (b) A regular hexagon: 6 lines. (c) A [[circle]]: every line through the centre is a line of symmetry.
:::

::: proposition prop:symm-regular (Lines of a regular polygon)
A regular polygon with $n$ sides has exactly $n$ lines of symmetry.
:::

::: proof (Why it works)
First we find $n$ lines. When $n$ is odd, as for the pentagon, each line goes from a corner to the middle of the side across. There are $n$ corners, so there are $n$ lines. When $n$ is even, as for the hexagon, half of the lines join two opposite corners, and half join the middles of two opposite sides. That makes $n \div 2 + n \div 2 = n$ lines.

Now we show that there are no more. Pick one corner and call it A. A fold that matches the shape puts each corner on a corner. So it puts A on one of the $n$ corners. If A lands on another corner B, the fold is the line through the middle of AB at a right angle to AB, by @prop:symm-point-image. If A stays where it is, its two neighbours swap places. They cannot stay too, because then the fold would lie along a side, and the whole shape would be on one side of the fold. So the fold is the line through the middle of the segment that joins the neighbours, at a right angle to it. In both cases, each corner where A can land gives at most one fold. There are $n$ corners, so there are at most $n$ folds.
:::

A circle is not a polygon, because it has no sides and no corners. But every point of its edge is the same distance from its centre. Fold a paper circle in half, edge on edge. The fold always goes through the centre, and it is always a line of symmetry. So a circle has more lines of symmetry than we can count.

## Letters

Some capital letters are symmetric, when we write them in a simple style. In @fig:symm-letters, A, T and M have an up and down line of symmetry. E has a line that goes across. H and X have both. N, Z and F have no line of symmetry.

::: figure fig:symm-letters {fig=s7-symm-letters width=1.0}
Capital letters and their lines of symmetry. N, Z and F have none.
:::

::: example ex:symm-words (Words with a line)
The word MOM has an up and down line through the middle of the O. Each letter of the left half has its mirror image in the right half. The word BOX, written in a column with B above O above X, has a line across each letter, because B, O and X each have a line across. Try to find more words with a line of symmetry.
:::

::: check chk:symm-count
1. How many lines of symmetry does a regular octagon have? Describe where they are.
2. A rhombus that is not a square has two lines of symmetry. Where are they?
3. Which letters of your name have a line of symmetry? Draw them.
:::
