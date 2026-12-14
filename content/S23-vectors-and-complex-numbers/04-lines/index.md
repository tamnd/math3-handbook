---
title: Lines in vector form
---

A radar station watches a ship. Every 10 minutes it marks the place of the ship on a grid, with one step of the grid for 1 km. @fig:line-opening shows the marks from 12:00 to 12:40. Each mark is 2 km east and 1 km north of the mark before. So in each 10 minutes the ship makes the same move, the vector $\mathbf{d}$ with components 2 and 1. A lighthouse stands at $L$, on a rock. Will the ship pass close to the rock? When is it closest, and how close does it come?

::: figure fig:line-opening {fig=s23-line-opening width=0.7}
The place of the ship every 10 minutes. Each mark is the mark before plus the same vector $\mathbf{d}$, so the marks lie on one line. The lighthouse $L$ is near the line.
:::

The marks lie on one line, and one mark together with the vector $\mathbf{d}$ fixes that line. Start at the mark of 12:00 and add $t$ times $\mathbf{d}$. For $t = 1, 2, 3$ you get the next marks, and for all real numbers $t$ you get the whole line. This is the vector form of a line. It describes a line by one point and one direction, and it tells you at the same time where the ship is at each moment.

In this chapter we write lines in this form and in a second form, with a vector perpendicular to the line. With the two forms we find where two lines meet, the angle between them, and the distance from a point to a line. In @sec:distance we answer the questions about the ship.

## Goals

After this chapter you can:

1. write a vector equation and parametric equations of a line through a point with a given direction, or through two points;
2. change a line from its vector form to an equation $n_1 x + n_2 y = c$ with a normal vector, and back;
3. find the angle between two lines, and decide whether two lines are parallel or perpendicular;
4. find the point where two lines meet, or show that they do not meet;
5. find the point of a line closest to a given point, and the distance from a point to a line.

## What you need

From Chapter 1 you need sums and multiples of vectors and the test for points on one line. From Chapter 2 you need components and position vectors. From Chapter 3 you need the dot product, the test for perpendicular vectors and the angle between two vectors. You also need the equation $y = mx + k$ of a line from the algebra volumes.

::: note {for=teachers}
Students know lines as graphs $y = mx + k$. This chapter gives two other descriptions: by a point and a direction vector, and by a point and a normal vector. The vector form also covers vertical lines, and it is the form that carries over to space in Chapter 5. The most common error is to read the numbers of $3x + 4y = 12$ as a direction instead of a normal (@pit:line-normal-not-direction). A second common error is to use one letter for the parameters of two different lines (@pit:line-same-parameter). The ship of the opening returns in each section; a class can track it on squared paper. Sections 1 and 2 fit one lesson each. Section 4 proves the distance formula; it is worth a full lesson, because Chapter 5 repeats the proof in space.
:::
