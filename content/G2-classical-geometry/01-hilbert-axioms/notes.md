---
title: Notes
---

## History

Euclid wrote the Elements in Alexandria about 300 BC, and the edition we quote is the English translation of Thomas Heath [@heath1908]. For two thousand years readers tried to prove the fifth postulate from the other four. Girolamo Saccheri studied his quadrilateral in 1733 [@saccheri1733]. He proved that the summit angles are both right, both acute or both obtuse, removed the obtuse case, and then claimed a contradiction in the acute case that is not there. Adrien-Marie Legendre proved in 1794 that the angle sum of a triangle is at most two right angles [@legendre1794], which is @thm:hax-saccheri-legendre. John Playfair put the parallel postulate in the form of @def:hax-playfair in his edition of Euclid of 1795 [@playfair1795].

Moritz Pasch saw in 1882 that Euclid uses facts about order that no postulate states, and he wrote the first axioms of order, with the axiom that now has his name [@pasch1882]. Gino Fano described in 1892 a geometry with a finite number of points, the seven point plane of @fig:hax-fano [@fano1892]. David Hilbert published the Grundlagen der Geometrie in 1899, translated in 1902 [@hilbert1902]. His axioms come in five groups, and he built models to show which axioms each theorem needs, as we do in @sec:hax-incidence and @sec:hax-cartesian. Eugene Krause wrote a book on the taxicab plane of @fig:hax-taxicab for students in 1975 [@krause1975].

## Where it goes

Chapter 2 finds all the isometries of the Cartesian plane and shows that each one is a product of at most three reflections. Chapter 5 drops the congruence axioms and studies affine geometry, where the plane over each field is a model. Chapter 7 studies the sphere, where Playfair's axiom fails because two great circles always meet. Chapter 8 adds points at infinity to the affine plane, and there the Fano plane is the projective plane over $\mathbb{F}_{2}$. Chapters 10 and 11 build models of a Hilbert plane in which the angle sum of each triangle is less than $180$, so Playfair's axiom fails there. Chapter 12 joins these geometries through their groups of motions.

## Other books

[@hartshorne2000, Chapters 1, 2 and 7] treats Euclid, Hilbert's axioms and the parallel postulate at the level of this chapter, with many more exercises. [@greenberg2010] surveys the results on the foundations of Euclidean and non-Euclidean plane geometry since Hilbert. Mathlib does not state Hilbert's axioms. It works in a Euclidean affine space over the real numbers, so each theorem of this chapter is a statement about the Cartesian model [@mathlib2026]. Betweenness is `Wbtw` and strict betweenness is `Sbtw`. The congruence theorems are `EuclideanGeometry.side_angle_side`, `EuclideanGeometry.angle_side_angle`, `EuclideanGeometry.angle_angle_side` and `EuclideanGeometry.side_side_side`, and congruence of two families of points is `Congruent`. The angle sum is `EuclideanGeometry.angle_add_angle_add_angle_eq_pi`, and the law of cosines is `EuclideanGeometry.law_cos`.
