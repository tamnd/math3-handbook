---
title: Spherical geometry
---

Walk from the north pole south to the equator, and turn left by a right angle. Walk a quarter of the way around the equator, turn left again, and walk back to the pole. Your path is the triangle of @fig:sph-opening. It has three right angles, so its angle sum is $3\pi/2$.

::: figure fig:sph-opening {fig=g2-sph-opening width=0.5}
The octant triangle, with its corners on the three positive axes. Each angle is $\pi/2$, and its area is $4\pi/8 = \pi/2$, the angle sum minus $\pi$.
:::

Astronomers used the geometry of the sphere for two thousand years. In this chapter we treat it as a geometry with points, lines, distances and motions. Its lines are the great circles, and any two of them meet, so the sphere has no parallels.

All the tools come from linear algebra in $\mathbb{R}^3$. The distance of two points is the angle between them, and the motions are the orthogonal matrices. The area of a triangle is its angle sum minus $\pi$, so two triangles with the same angles have the same size.

## Goals

After this chapter you can:

- compute the distance of two points of the sphere, and the great circle through them;
- describe each isometry of the sphere as an orthogonal matrix and as a product of at most three reflections;
- solve a spherical triangle with the laws of cosines and sines, and use the polar triangle;
- prove Girard's theorem on the area of a triangle, and use it to prove Euler's formula $V - E + F = 2$;
- compute stereographic projection, and prove that it maps circles to circles or lines and keeps angles;
- explain why the elliptic plane has no parallels and why it is not a Hilbert plane;
- solve triangles on the Earth by computer.

## Prerequisites

From A1 you need the [[inner-product]] of $\mathbb{R}^3$, the [[cross-product]], the [[determinant]] and the [[orthogonal-matrix|orthogonal matrices]]. A reflection in a plane through $0$ is a [[householder-reflection]]. From Chapter 1 you need Playfair's axiom (@def:hax-playfair) and Hilbert planes (@def:hax-hilbert-plane).
