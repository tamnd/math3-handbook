---
title: Notes
---

## History

Girolamo Saccheri studied the acute angle case in 1733 and believed he had refuted it [@saccheri1733]. Nikolai Lobachevsky published a geometry with many parallels from 1829, and his German summary of 1840 gives the angle of parallelism of @thm:hyb-angle-of-parallelism [@lobachevsky1840]. János Bolyai found the same geometry and printed it in 1832 as an appendix to a book of his father [@bolyai1832]. Neither had a model, so neither could show that the geometry is free of contradiction.

Felix Klein built the projective model of the disc in 1871 [@klein1871], which shows that the geometry is as free of contradiction as Euclidean geometry. Wilhelm Killing computed with points on the hyperboloid in 1880 [@killing1880], and Henri Poincaré used the hyperboloid and the Lorentz group in 1881 to study quadratic forms [@poincare1881]. Hermann Minkowski gave the form its place in physics in his lecture of 1908 [@minkowski1909]. William Reynolds wrote a short account of the model for students in 1993 [@reynolds1993], and our proofs follow its plan.

## Where it goes

Chapter 11 moves the plane to the Poincaré disc and the upper half-plane, where angles are true, and proves that the area of a triangle equals its defect. Chapter 12 takes the chords of @sec:hyb-parallels as the Klein model and places all three geometries in the program of Klein. G3 finds $\mathbf{H}^2$ again as the complete surface of curvature $-1$.

## Other books

Ratcliffe (2019) develops the hyperboloid model in any dimension, with the Lorentz group, in Chapters 3 and 4 [@ratcliffe2019]. Cannon, Floyd, Kenyon and Parry (1997) compare five models of the hyperbolic plane with formulas to pass between them [@cannon1997]. Stillwell (2005) reaches the hyperbolic plane from the sphere, as we do [@stillwell2005].

Mathlib has `Real.arcosh` with `Real.cosh_arcosh`, the signature of a quadratic form through `QuadraticForm.sigPos` and `QuadraticForm.sigNeg`, and reflections as `Module.reflection`. It has the upper half-plane with its distance, `UpperHalfPlane.dist_eq`. It has no hyperboloid model and no Lorentz group yet [@mathlib2026].
