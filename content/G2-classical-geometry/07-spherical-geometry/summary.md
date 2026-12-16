---
title: Summary
---

- The lines of the sphere are the great circles (@def:sph-great-circle), and two of them meet at two antipodal points (@def:sph-antipodal, @prop:sph-great-circles-meet). The distance $d(x, y) = \arccos \langle x, y \rangle$ satisfies the triangle inequality (@def:sph-distance, @thm:sph-triangle-inequality).
- The isometries of the sphere are the orthogonal matrices (@def:sph-isometry, @thm:sph-isometries). Each one is a product of at most three reflections in great circles (@def:sph-reflection, @thm:sph-three-reflections).
- A spherical triangle has sides and angles in $(0, \pi)$ (@def:sph-triangle). Three laws relate them (@thm:sph-law-cosines, @thm:sph-dual-law-cosines, @thm:sph-law-sines). The polar triangle exchanges sides and supplements of angles (@def:sph-polar-triangle, @prop:sph-polar-duality).
- A lune with the angle $\alpha$ has the area $2\alpha$ (@def:sph-lune, @prop:sph-lune-area). Girard's theorem says that the area of a spherical triangle is its spherical excess $A + B + C - \pi$ (@def:sph-excess, @thm:sph-girard). So two triangles with equal angles are congruent (@cor:sph-no-similar), and Euler's formula $V - E + F = 2$ follows (@thm:sph-legendre-euler).
- Stereographic projection (@def:sph-stereographic) maps circles to circles and lines, and it keeps angles (@thm:sph-stereographic-circles, @thm:sph-stereographic-conformal).
- The elliptic plane is the sphere with antipodal points identified (@def:sph-elliptic-plane). Two of its lines meet in exactly one point (@prop:sph-elliptic-lines).
- @alg:sph-solve solves a triangle from its corners with atan2, and @alg:sph-area computes its area in two ways.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S^2$ | the unit sphere of $\mathbb{R}^3$, the vectors of length $1$ | @sec:sph-great-circles |
| $d(x, y)$ | the spherical distance $\arccos \langle x, y \rangle$ of two points of the unit sphere | @sec:sph-great-circles |
| $\sigma_C$ | the reflection of the unit sphere in the great circle $C$ | @sec:sph-isometries |
