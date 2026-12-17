---
title: Notes
---

## History

Inversion in a circle was used by several geometers in the first half of the nineteenth century. August Möbius made it the base of a geometry in 1855. His geometry of the circle relation studies the maps that send circles to circles, which are the maps of the inversive group, and the cross ratio that they keep [@mobius1855].

Eugenio Beltrami gave the first model of the geometry of Lobachevsky in 1868 [@beltrami1868]. He showed that it holds on the surfaces of constant negative curvature, and he drew it in a disc in which the lines are chords, the model of @exr:pdh-beltrami. Felix Klein found the same disc from a conic in projective geometry in 1871 [@klein1871]. Henri Poincaré met the disc and the half-plane in 1882, in his study of the groups of maps $z \mapsto (az + b)/(cz + d)$ that act discontinuously, which he called Fuchsian groups [@poincare1882]. He saw that these maps are the isometries of a hyperbolic plane drawn with true angles, and he proved the theorem on polygons that we cite in @thm:pdh-tilings.

Harold Coxeter drew the tilings of the disc, and Maurits Escher made his four Circle Limit woodcuts from one such drawing. Coxeter showed in 1979 that the white arcs of Circle Limit III are equidistant curves, not lines, and computed their angle with the boundary [@coxeter1979].

## Where it goes

Chapter 12 builds the Klein model, in which the lines are chords, and places the three geometries of the plane in the program of Klein. N5 studies the Möbius maps as the holomorphic bijections of the Riemann sphere, proves the Schwarz-Pick lemma for the distance of @prop:pdh-distance-disc, and uses the modular group of Section 11.6. G3 finds the half-plane as the surface with the metric $(dx^2 + dy^2)/y^2$ of constant curvature $-1$, and G25 studies the groups of isometries that act discontinuously and the surfaces they give.

## Other books

Needham (2023) treats inversion, the Möbius maps and the two models with many pictures, in Chapters 3 and 6 [@needham2023]. Stillwell (2005) builds the half-plane from the reflections in its lines, as we do [@stillwell2005]. Cannon, Floyd, Kenyon and Parry (1997) give the maps between five models with their formulas [@cannon1997]. Ratcliffe (2019) proves Poincaré's theorem on polygons in any dimension [@ratcliffe2019].

Mathlib has inversion in a sphere as `EuclideanGeometry.inversion`, with `EuclideanGeometry.inversion_inversion` and `EuclideanGeometry.inversion_of_mem_sphere`. It has the upper half-plane as `UpperHalfPlane` with its distance, `UpperHalfPlane.cosh_dist`, the action of $\mathrm{SL}_2(\mathbb{R})$ by isometries, and the fundamental domain of the modular group as `ModularGroup.fd`. It has no disc model and no area formula yet [@mathlib2026].
