---
title: Notes
---

## History

Evgraf Fedorov gave the first complete list of the seventeen plane groups in 1891 [@fedorov1891], in the same years in which he and Arthur Schoenflies found the 230 groups of crystals in space. The plane list was found again in 1924 by George Pólya and Paul Niggli. Pólya's paper drew one pattern for each group [@polya1924], and its plates were later studied by the artist M. C. Escher [@schattschneider1987]. The reduction of a basis of a plane lattice goes back to the reduction of binary quadratic forms by Lagrange and Gauss [@gauss1801]. Doris Schattschneider explained the international names and gave a chart for recognizing the groups [@schattschneider1978]. John Conway introduced the orbifold signature, and the book [@conway2008] uses it to count the groups of the plane, the sphere and the hyperbolic plane with one rule.

## Where it goes

Chapter 5 studies all affine maps, which we used to compare wallpaper groups. Chapter 7 studies the sphere, where the finite groups of $O(3)$ play the role of the point groups. Chapter 11 builds the hyperbolic plane, where discrete groups have tilings by triangles with the angles $\pi/p$, $\pi/q$ and $\pi/r$ for $1/p + 1/q + 1/r < 1$. The orbifold signatures of those groups have a cost greater than $2$. In space, the same method of a lattice and a point group gives the 230 crystallographic groups. A theorem of Bieberbach says that in each dimension there are only finitely many of them up to affine equivalence.

## Other books

[@armstrong1988] proves the crystallographic restriction and classifies the wallpaper groups with group theory, close to @sec:wpg-seventeen. [@conway2008] develops the orbifold signatures and proves @thm:wpg-cost with many pictures. [@schattschneider1978] is a short guide to the recognition of patterns. In Mathlib [@mathlib2026] a discrete lattice in a real vector space is `IsZLattice`, and a fundamental domain of a group action is `MeasureTheory.IsFundamentalDomain`.
