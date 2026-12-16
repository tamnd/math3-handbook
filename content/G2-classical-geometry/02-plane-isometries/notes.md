---
title: Notes
---

## History

Euclid proves the first congruence theorem, Proposition 4 of Book I, by placing one triangle on the other, and the translation of Thomas Heath discusses this method of superposition at length [@heath1908]. The motions that Euclid uses without a name are the isometries of this chapter. Michel Chasles showed in 1830 that each displacement of a rigid body in space is a screw motion, a rotation about an axis followed by a translation along it [@chasles1830]. Its plane form is @thm:ipl-chasles, and the space form is @exr:ipl-chasles-motion.

Stanisław Mazur and Stanisław Ulam proved in 1932 that each isometry of one real normed space onto another is affine [@mazurulam1932]. In the plane with the dot product the proof of @thm:ipl-affine is shorter. Hermann Weyl gave the list of the finite groups of plane isometries the name of Leonardo da Vinci in his lectures of 1952 on symmetry [@weyl1952]. Leonardo had used these groups to place chapels around a central building. Weyl's book also treats the friezes and the wallpaper patterns that come in Chapter 4.

## Where it goes

Chapter 3 finds the isometries of space, where a product of at most four reflections is needed and the screw motions of @exr:ipl-chasles-motion appear. Chapter 4 finds the discrete groups of plane isometries with translations in two directions, the seventeen wallpaper groups. Chapter 5 drops the orthogonal condition on $A$ and studies all affine maps $x \mapsto Ax + b$. Chapter 7 studies the isometries of the sphere, which are the elements of $O(3)$. Chapter 11 adds inversions in circles to the reflections in lines and obtains the Möbius transformations, which extend the complex form of @prop:ipl-complex-form. Chapter 12 shows that the three reflections theorem holds in the hyperbolic and the elliptic planes too.

## Other books

[@armstrong1988] treats the isometries of the plane and the finite groups of symmetries from the point of view of group theory. [@martin1982] builds plane geometry on products of reflections, with many exercises in the style of @sec:ipl-composition. [@hartshorne2000, Section 17], "Rigid Motions and SAS", links the rigid motions of the plane to the side-angle-side axiom of congruence. In Mathlib [@mathlib2026] the reflection in an affine subspace is `EuclideanGeometry.reflection`, with `EuclideanGeometry.reflection_reflection` and `EuclideanGeometry.dist_reflection`. The theorem of Mazur and Ulam is `IsometryEquiv.toRealAffineIsometryEquiv`, and the groups $O(n)$ and $SO(n)$ of matrices are `Matrix.orthogonalGroup` and `Matrix.specialOrthogonalGroup`. A dilation is `AffineMap.homothety`.
