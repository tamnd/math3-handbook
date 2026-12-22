---
title: Notes
---

## History

In 1882 Klein and Poincaré became convinced that each compact Riemann surface is a quotient of the sphere, the plane or the disc. Klein stated a form of this in a short note [@klein1882]. Both argued with a method of continuity in the parameters of the surface and of the group, and neither had a complete proof. In 1883 Poincaré [@poincare1883] went further, to any many-valued analytic function $y$ of $x$. He wrote $x$ and $y$ as single-valued functions of a third variable, but branch points were allowed. For this he used a simply connected covering surface, an exhaustion of it and Green's functions. Hilbert asked for a full solution in the 22nd of his problems of 1900.

Koebe and Poincaré gave the first full proofs in 1907. Koebe's note [@koebe1907] was presented in Göttingen in May. It takes a limit of maps from simply connected parts of the surface, as in @exr:unfm-exhaustion. The article of Poincaré [@poincare1907] appeared in November. It finds the potential by sweeping: a function is made harmonic in one disc after the other. This is close to our Poisson modifications and to @alg:unfm-discrete-perron. The book of the group Henri Paul de Saint-Gervais [@saintgervais2016] goes through these proofs and the earlier attempts.

Perron [@perron1923] published his method for the Dirichlet problem in 1923. Picard's theorem [@picard1879] is of 1879, and so is older than the uniformization theorem.

## Where it goes

Chapter 10 studies the groups $\Gamma$ of the hyperbolic surfaces. It builds them from polygons in the disc, computes the area $2 \pi (2g - 2)$, and finds the group of the Klein quartic. G3 proves the Gauss-Bonnet theorem, which Section 9.8 uses.

Two choices in our proof are worth a remark. The existence of Green's function is decided by functions of small energy with compact support, so the two cases of the proof are tied to one condition. In the second case no exhaustion by simply connected regions is needed, since the dipole of Section 4.6 exists on the whole surface.

In Mathlib [@mathlib2026] we found covering maps `IsCoveringMap`, the example `Complex.isCoveringMap_exp`, the hyperbolic distance `UpperHalfPlane.cosh_dist`, the Schwarz lemma `Complex.dist_le_dist_of_mapsTo_ball`, and the first lemmas of a proof of the Riemann mapping theorem. We did not find subharmonic functions, Green's functions of a surface, Picard's theorem or the uniformization theorem there.

## Other books

Donaldson [@donaldson2011] deduces the theorem from an existence theorem for the equation $\Delta \varphi = \rho$, where $\rho$ is a $2$-form with integral $0$. He proves the existence with Hilbert space methods. The book [@saintgervais2016] gives several proofs in modern language, among them those of Koebe and Poincaré, with their history.
