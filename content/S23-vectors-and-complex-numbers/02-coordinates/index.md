---
title: Vectors in coordinates
---

A robot moves boxes on the floor of a warehouse. The floor has a grid of lines one metre apart, and the robot reads its orders as two numbers. The order "4, 3" means: go 4 m along the rows and 3 m along the columns. @fig:coord-opening shows two such orders. The robot does the first order from its dock $P$ and the second order from where it stops.

::: figure fig:coord-opening {fig=s23-coord-opening width=0.7}
The robot does the order $(4, 3)$ and then the order $(2, -2)$. It stops at $R$. The single order $(6, 1)$ takes it from $P$ to $R$ at once.
:::

The two orders are vectors, and the robot adds them. It does not draw a parallelogram. It adds the first numbers, $4 + 2 = 6$, and the second numbers, $3 + (-2) = 1$. In Chapter 1 we added arrows with pictures. In this chapter each vector becomes a pair of numbers, and the pictures become computations that a calculator or a robot can do.

The idea is old. René Descartes and Pierre de Fermat named the points of the plane by pairs of numbers in the 1630s. Here we do the same for the moves of the plane.

## Goals

After this chapter you can:

1. write a vector by its components, and add vectors and multiply them by numbers in components;
2. find the vector from one point to another from the coordinates of the two points;
3. compute the length of a vector and the distance between two points;
4. find the point that divides a segment in a given ratio, and the centroid of a triangle;
5. tell a point from a vector when both are written as a pair of numbers.

## What you need

You need Chapter 1: sums and multiples of vectors, and @thm:two-directions. From earlier volumes you need coordinates of points in the plane, Pythagoras' theorem, and the sine and cosine of an angle in a right triangle.

::: note {for=teachers}
The chapter turns the geometry of Chapter 1 into computation. Each rule for components is proved from a rule of Chapter 1, so that the reader sees why the computation is right. The usual difficulty is that the pair $(3, 4)$ can name a point and a vector. @pit:coord-point-or-vector and @exr:coord-point-or-vector work on it, and the position vector makes the link exact. A second difficulty is the order of the weights in the section formula (@pit:coord-ratio-order). Sections 1 and 2 fit one lesson each. Section 4 can take two lessons if the class does the exercises on medians and the parallelogram.
:::
