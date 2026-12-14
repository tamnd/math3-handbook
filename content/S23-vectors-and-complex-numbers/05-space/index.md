---
title: Vectors in space
---

A room is 3 m long, 6 m wide and 2 m high. For a party, a string of lights goes from a corner of the floor to the opposite corner of the ceiling, as in @fig:space-opening. How long must the string be? What angle does it make with the floor? On a map of the floor, the string runs along a diagonal of a rectangle. But it also climbs 2 m, and a map of the floor does not show that.

::: figure fig:space-opening {fig=s23-space-opening width=0.6}
A room 3 m long, 6 m wide and 2 m high, with a string from the corner $P$ of the floor to the opposite corner $Q$ of the ceiling.
:::

To describe the room we need three numbers for each point: how far forward, how far to the side, and how high. So vectors in space have three components. Everything else stays as in the plane: sums, multiples, lengths and dot products work with one more term. The string is $\sqrt{3^2 + 6^2 + 2^2} = 7$ m long, and @sec:three-axes shows why.

Some things are new in space. Two lines can miss each other without being parallel, and an equation $n_1 x + n_2 y + n_3 z = c$ describes a plane, not a line. This chapter covers points, lengths, angles, lines and planes in space.

## Goals

After this chapter you can:

1. give the coordinates of points in space, and draw a point as the corner of a box;
2. compute the length of a vector, the distance between two points and the angle between two vectors in space;
3. write the vector equation of a line in space, and decide whether two lines meet, are parallel or are skew;
4. write the equation of a plane with a normal vector, and find where a line meets a plane;
5. compute the distance from a point to a plane.

## What you need

You need all of Chapter 4: the vector equation of a line, normal vectors and the distance formula. From Chapters 2 and 3 you need components, position vectors and the dot product in the plane. From geometry you need Pythagoras' theorem and the idea of a line perpendicular to a plane.

::: note {for=teachers}
Students find it hard to see points in space on a flat page. A box drawn through the point, as in @fig:space-box, helps more than a drawing of the three axes. A corner of the classroom gives three axes for free; a class can measure the positions of objects in the room. The most common error is to carry facts from the plane into space without a check. Two lines that do not meet need not be parallel (@pit:space-not-parallel). An equation of the first degree is a plane, not a line (@pit:space-equation-is-plane). The proofs repeat those of Chapters 3 and 4 with one more term, so they make a good review. The cross product, which gives a normal vector at once, is left to A1 Linear Algebra; here a normal is found by solving two equations.
:::
