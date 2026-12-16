---
title: Notes
---

## History

Archimedes proved about 225 BC that the area of a sphere is four times the area of a great circle [@heath1897]. Albert Girard stated in 1629 that the area of a spherical triangle is its angle excess, in the form of the proportion of @exr:sph-girard-invention [@girard1629].

Leonhard Euler stated the formula $V - E + F = 2$ for polyhedra in 1758 [@euler1758]. In 1782 he derived spherical trigonometry from a few first principles [@euler1782]. His paper fixed the letters $a$, $b$, $c$ for the sides and $A$, $B$, $C$ for the opposite angles. Adrien-Marie Legendre gave in 1794 the proof of Euler's formula with Girard's theorem that we give in @thm:sph-legendre-euler [@legendre1794]. Felix Klein saw in 1871 that the sphere with antipodal points identified is a geometry in which two lines always meet, and he called it elliptic [@klein1871].

## Where it goes

Chapter 3 studies the group $\mathrm{SO}(3)$ of rotations. Chapter 8 shows that the elliptic plane is the real projective plane. Chapters 10 and 11 build the hyperbolic plane, where the laws of cosines have $\cosh$ in place of $\cos$ and the area of a triangle is its angle defect. Chapter 12 joins the sphere, the plane and the hyperbolic plane as the geometries of constant curvature. In G3, the sphere is the surface of curvature $1$, and a theorem on the integral of the curvature extends @thm:sph-girard to each surface.

## Other books

[@vanbrummelen2013] teaches spherical trigonometry from its history in astronomy and navigation. [@needham2023, Chapter 3] proves the properties of stereographic projection with geometric arguments in place of our computations. Mathlib has no spherical triangles, no Girard's theorem and no spherical laws [@mathlib2026]. It has the unit sphere as `Metric.sphere 0 1`, the spherical distance as `InnerProductGeometry.angle`, the orthogonal group as `Matrix.orthogonalGroup`, the reflection in a subspace as `reflection` and stereographic projection as `stereographic`.
