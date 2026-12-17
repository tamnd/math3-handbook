---
title: Notes
---

## History

The five regular solids are older than Euclid. Plato gave them to the four elements and the cosmos in the *Timaeus*, and so they carry his name. Book XIII of the *Elements* builds the five solids in a sphere and proves that there are no others, with the angle argument of @sec:isp-platonic [@heath1908]. Leonhard Euler proved in 1776 that each motion of a sphere about its centre is a rotation about a diameter [@euler1776]. Olinde Rodrigues found in 1840 the formula for a rotation from its axis and angle, and the rule for the composite of two rotations [@rodrigues1840]. Michel Chasles had shown in 1830 that each motion of a rigid body is a screw motion [@chasles1830].

Ludwig Schläfli introduced his symbols around 1852 in a study of the regular figures in all dimensions, published in 1901 after his death [@schlafli1901]. Felix Klein listed the finite groups of rotations in his lectures on the icosahedron of 1884 [@klein1884]. He used the icosahedral group $A_5$ to study the general equation of degree five. The pole equation of @prop:isp-pole-counting is the usual modern proof of his list.

## Where it goes

Chapter 4 replaces the finite groups by the discrete groups of the plane with translations in two directions, the wallpaper groups. Its crystallographic restriction allows only rotations of order $1$, $2$, $3$, $4$ and $6$, and in space the same holds for the $32$ crystal classes. Chapter 7 studies the sphere, where the elements of $O(3)$ are the isometries and Euler's formula is proved. The theorem of four reflections is the case of space of the theorem that each isometry of $n$-dimensional space is a product of at most $n + 1$ reflections. In a course on Lie groups, $SO(3)$ is the first example, and its double cover is the group of unit quaternions.

## Other books

[@coxeter1973] is the classic on regular polyhedra and their groups, with the Schläfli symbols in all dimensions. [@armstrong1988] treats the rotation groups of the solids and the finite subgroups of $SO(3)$, as in @sec:isp-finite-subgroups. [@weyl1952] places the finite groups of rotations in art, in nature and in crystals. In Mathlib [@mathlib2026] the orthogonal groups are `Matrix.orthogonalGroup` and `Matrix.specialOrthogonalGroup`, a linear isometry of a Euclidean space is `LinearIsometryEquiv`, and the alternating groups are `alternatingGroup`. The cross product is `crossProduct`.
