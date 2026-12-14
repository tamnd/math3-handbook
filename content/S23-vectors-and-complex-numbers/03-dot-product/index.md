---
title: The dot product and the angle between two vectors
---

A child pulls a sled across flat snow. The rope rises at an angle, so the pull on the sled points a little upward (@fig:dot-opening). Only a part of the pull moves the sled forward. The upward part lifts on the sled a little, but the sled does not rise, and that part does no work. How much of the pull counts?

::: figure fig:dot-opening {fig=s23-dot-opening width=0.7}
The pull $\mathbf{F}$ along the rope and the move $\mathbf{d}$ of the sled. Only the part of $\mathbf{F}$ along $\mathbf{d}$ moves the sled forward.
:::

To answer, we need a way to measure how much one vector points along another. This chapter builds it: a product of two vectors whose result is a number. It is called the dot product. With it we compute the angle between two vectors from their components, test for right angles, and split a vector into a part along a line and a part at a right angle to it.

## Goals

After this chapter you can:

1. compute the dot product of two vectors from their components, and use its rules;
2. find the angle between two vectors, and test whether two vectors are perpendicular;
3. compute the projection of one vector onto another, and split a vector into a part along a direction and a part at a right angle to it;
4. prove facts of geometry, such as the angle in a semicircle, with the dot product;
5. tell which expressions with dot products are numbers, which are vectors, and which make no sense.

## What you need

You need Chapters 1 and 2: vectors in components, length, and the rules of sums and multiples. From earlier volumes you need the cosine of an angle up to $180^\circ$ and the cosine rule $c^2 = a^2 + b^2 - 2ab\cos\gamma$ for a triangle.

::: note {for=teachers}
The dot product is defined in components in Section 1, with work as the motivation, and its geometric meaning is proved in Section 3 from the cosine rule. Some books go the other way. The usual difficulty is that the dot product is taken as a vector, either as the list $(u_1 v_1, u_2 v_2)$ or in expressions such as $\mathbf{u} \cdot \mathbf{v} \cdot \mathbf{w}$. @pit:dot-is-a-number and @exr:dot-number-or-vector address it, and the class should say "a number" aloud each time a dot product appears. A second difficulty is the angle in a triangle: both arrows must start at the vertex (@pit:dot-tails). Section 4 prepares the distance from a point to a line in Chapter 4.
:::
