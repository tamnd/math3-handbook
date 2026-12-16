---
title: Notes
---

## History

August Ferdinand Möbius studied the maps of the plane that send circles to circles in his Theorie der Kreisverwandtschaft of 1855 [@mobius1855]. He found that these maps are closed under composition and keep the cross-ratio of four points. Bernhard Riemann made conformal maps part of complex analysis in his thesis of 1851 [@riemann1851]. He stated that every simply connected region with more than one boundary point is conformally equivalent to the disc, the theorem of Chapter 10. His proof used Dirichlet's principle and later needed repair.

Elwin Bruno Christoffel [@christoffel1867] and Hermann Amandus Schwarz [@schwarz1869] found the maps of a half plane onto polygons at about the same time. Schwarz proved the lemma of @thm:conf-schwarz-lemma for injective maps as a step in his work on conformal maps. Constantin Carathéodory stated it in the general form and gave it its name [@caratheodory1912]. Georg Pick wrote it in the invariant form of @thm:conf-schwarz-pick [@pick1916].

## Where it goes

Chapter 10 proves that every simply connected region other than $\mathbb{C}$ is conformally equivalent to the disc. The Schwarz lemma makes the map unique once $f(a) = 0$ and $f'(a) > 0$, and the proof that the map exists uses the extremal property of @thm:conf-schwarz-lemma. Chapter 8 proves the reflection principle that the sketch of @thm:conf-schwarz-christoffel uses, and solves the Dirichlet problem on the disc, which @cor:conf-dirichlet-transfer moves to other regions. Chapter 13 inverts the integral of @eq:conf-rectangle and gets the elliptic functions of Jacobi. G2 treats the hyperbolic plane, with the disc of @def:conf-hyperbolic-distance as one of its models.

## Other books

[@ahlfors1979, Chapter 3] treats conformality, Möbius maps, the cross-ratio, symmetry and the elementary maps of this chapter, and [@ahlfors1979, Chapter 6] proves the Schwarz-Christoffel formula. [@steinshakarchi2003, Chapter 8] proves the Schwarz lemma, finds the automorphisms of the disc and the half plane, and computes the map of the rectangle. [@needham2023] draws the geometry of Möbius maps, with their types and their link to the Lorentz transformations of @exr:conf-lorentz. The book of Tobin Driscoll and Lloyd Trefethen [@driscolltrefethen2002] treats the numerical solution of the parameter problem of @sec:conf-schwarz-christoffel. In Mathlib, @def:conf-conformal is `ConformalAt`, and @thm:conf-holomorphic-conformal is `DifferentiableAt.conformalAt`. The disc is `Complex.UnitDisc` and the upper half plane is `UpperHalfPlane`. The Schwarz lemma is `Complex.norm_le_norm_of_mapsTo_ball` and `Complex.norm_deriv_le_one_of_mapsTo_ball` [@mathlib2026]. The cross-ratio, @thm:conf-disc-automorphisms, @thm:conf-schwarz-pick, @thm:conf-types and @thm:conf-schwarz-christoffel are not in Mathlib in these forms.
