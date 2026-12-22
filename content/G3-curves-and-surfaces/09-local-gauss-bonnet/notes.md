---
title: Notes
---

## History

Girard stated in 1629 that the area of a spherical triangle is to the hemisphere as the excess of its angle sum over two right angles is to four right angles [@girard1629]. Volume G2 proves his theorem with lunes, as @thm:lgb-girard does. In the 1780s the observatories of Paris and Greenwich were joined by a chain of triangles. For this survey Legendre found that a small spherical triangle can be solved as a plane triangle with the same sides, if a third of the excess is taken from each angle. This is @thm:lgb-legendre.

Gauss gave the theorem for a surface in Article 20 of his Disquisitiones of 1827 [@gauss1827]. In a triangle formed by shortest lines, the excess of the angle sum over two right angles equals the integral curvature of the triangle, the signed area of its image on the auxiliary sphere. His proof uses geodesic polar coordinates about a vertex, and the formula for the change of the angle along a geodesic in these coordinates. In Articles 26 to 29 he compares a small geodesic triangle with the plane triangle that has the same sides, and extends Legendre's rule to any surface. He applies it to the triangle of the Brocken, the Hohehagen and the Inselsberg from his survey of Hanover. Its excess is about 15 seconds of arc (@exr:lgb-gauss1827).

Bonnet extended the theorem to regions bounded by any curves in his memoir of 1848 [@bonnet1848]. He gave the name geodesic curvature to the curvature of the projection of a curve onto the tangent plane. For a part of a surface with the geometry of a disc and a boundary with no corners, he found a simple sum. The integral of the geodesic curvature along the boundary plus the integral curvature is $2\pi$ (@exr:lgb-bonnet1848). The form of @thm:lgb-gauss-bonnet with the exterior angles, and the proof by a frame and Green's theorem, are those of the modern texts. The turning of the tangent in a chart uses the theorem of turning tangents, which Hopf proved in 1935 [@hopf1935].

Foucault showed the turn of the Earth with a pendulum in Paris in 1851 [@foucault1851]. He first used a wire of $2$ m in his cellar, then a wire of $11$ m at the Observatory, and in March 1851 a wire of $67$ m under the dome of the Panthéon. In his note to the Academy he gives the rate at the latitude $v_0$ as the rate of the Earth times $\sin v_0$ (@exr:lgb-foucault1851). Here the rate follows from parallel transport along a latitude (@prop:lgb-foucault). The physics of the pendulum, with the Coriolis force in the frame of the Earth, is not in this volume.

## Where it goes

Chapter 10 cuts a compact surface into simple regions and adds the local theorem over the pieces. The angles at the vertices and the boundary integrals combine into $2\pi$ times the Euler characteristic, and the result is the global Gauss-Bonnet theorem $\iint_S K\,dA = 2\pi\chi(S)$. @exr:lgb-annulus is the first step: the theorem for a zone has $0$ in place of $2\pi$. Chapter 12 uses @thm:lgb-angle-sum for triangles of the hyperbolic plane, where the area is $\pi$ minus the angle sum.

In volume G8 the frame of @sec:lgb-angles becomes an orthonormal frame on a Riemannian surface, and $a\,du + b\,dv$ becomes its connection form. Its exterior derivative is $-K$ times the area form, which is the step of the proof that uses Green's theorem. @thm:lgb-holonomy and @prop:lgb-small-loop are the two-dimensional case of the fact that the curvature of a connection is its holonomy per area. Chern's intrinsic proof of the theorem in all even dimensions, the Chern-Gauss-Bonnet theorem, is in G11.

## Other books

[@docarmo2016, Section 4-5] proves the local theorem with an orthogonal parametrization and Green's theorem, and derives the angle sum of geodesic triangles, the holonomy around a simple region and the global theorem. Its Section 4-4 has the algebraic value of the covariant derivative and the angle between two fields. [@pressley2010, Chapter 13] proves the theorem for simple closed curves and for curvilinear polygons, and has a section on holonomy and Gauss curvature. Mathlib has the unoriented angle of three points of a Euclidean affine space as `EuclideanGeometry.angle` and the angle sum of a triangle as `EuclideanGeometry.angle_add_angle_add_angle_eq_pi` [@mathlib2026]. It has no Green's theorem in the form that the proof needs, and no geodesic curvature or Gauss curvature of a surface in $\mathbb{R}^3$.
