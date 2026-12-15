---
title: Combinatorial geometry
---

Put seven points in the plane, no three on a line. Draw a line through one of them, the pivot, and turn the line clockwise. When it meets a second point, that point becomes the new pivot, and the line turns on about it. @fig:cgeo-opening shows such a windmill at three moments. Can we choose the first pivot and the first line so that every point becomes the pivot again and again? This is Problem 2 of the olympiad of 2011, and the answer is yes. The proof counts the points on each side of the line.

::: figure fig:cgeo-opening {fig=d11-cgeo-opening}
The windmill on seven points, no three on a line. Left: the line turns clockwise about the pivot $P$, with three points on each side. Middle: the line meets the point $Q$. Right: $Q$ is the new pivot, and the line turns on about it, again with three points on each side.
:::

The problems of this chapter are about points, lines and polygons, but their arguments come from the earlier chapters: an extremal choice, an invariant, a count, a colouring and induction. Little geometry is needed. We use lines and their two sides, angles, areas, and the fact that a triangle and a half-plane contain every segment between two of their points.

Section 1 decides which points of a finite set are corners of its convex hull, and computes the hull with the monotone chain. Section 2 counts the regions of lines and separates the red and blue points of the olympiad of 2013. Section 3 turns lines about points: it solves the windmill, and finds a line through a red and a blue point that halves both colours. Section 4 cuts polygons into triangles, colours their corners, and proves the art gallery theorem; it ends with the 2006-gon of the olympiad of 2006. Section 5 proves Pick's formula for the area of a lattice polygon by gluing triangles.

## Goals

After this chapter you can:

- decide which points of a finite set are corners of its convex hull, and compute the hull with the monotone chain;
- count the regions and the bounded regions of lines in general position, and separate points of two colours by lines;
- follow a turning line and use the numbers of points on its two sides as an invariant;
- cut every polygon into triangles by diagonals, colour its corners with three colours, and place guards in a gallery;
- prove Pick's formula, and decide which lattice points are visible from the origin.

## Prerequisites

You need the [[extremal-principle|extremal principle]] of Chapter 4, the [[pigeonhole-principle|pigeonhole principle]] and the five points of @prop:php-klein from Chapter 5, and [[proof-by-induction|induction]]. From D1 you need the lines in the plane of @prop:lines-regions, [[tree|trees]], and [[planar-graph|plane graphs]] with the Jordan curve theorem for polygons (@thm:col-jordan). Section 5 uses the [[greatest-common-divisor|greatest common divisor]] and the [[chinese-remainder-theorem|Chinese remainder theorem]]. We use convex polygons, convex hulls and general position as working notions, with the definitions given in the text.
