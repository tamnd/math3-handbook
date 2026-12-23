---
title: Notes
---

## History

Paul Lévy saw a consequence of the isoperimetric theorem on the sphere. In high dimension a $1$-Lipschitz function is nearly constant, except on a set of small measure [@levy1951]. Erhard Schmidt proved the isoperimetric theorem on the sphere in every dimension [@schmidt1948].

Aryeh Dvoretzky proved that each convex body of high dimension has sections that are close to an ellipsoid [@dvoretzky1961b]. Vitali Milman gave a new proof in 1971 [@milman1971]. He took a random section and used Lévy's observation to show that the norm is almost constant on it.

Christer Borell, and independently Vladimir Sudakov and Boris Tsirelson, proved the isoperimetric inequality in Gauss space [@borell1975; @sudakovtsirelson1974]. The proof of @thm:cms-gauss by the rotation of two independent copies is due to Bernard Maurey and Gilles Pisier. It is in the lecture notes of Pisier [@pisier1986]. The proof of the isoperimetric theorem in @exr:cms-two-point follows Yoav Benyamini [@benyamini1984].

William Johnson and Joram Lindenstrauss needed @cor:cms-few-dimensions for a problem on the extension of Lipschitz functions [@johnson1984]. Their map is a random projection, and their proof uses the concentration on the sphere.

## Where it goes

Chapter 4 treats convex functions on the cube with the Euclidean distance. Chapter 5 proves the Gaussian inequality with the best exponent $\frac{t^2}{2L^2}$. Chapter 11 uses @eq:cms-gaussian-maximum for random projections of sets.

## Other books

Michel Ledoux's book also treats spaces of positive curvature and products [@ledoux2001, Chapters 1 and 2]. Roman Vershynin's book treats the sphere first and gets Gauss space from it [@vershynin2018, Chapter 5].

## Lean

Mathlib has Fernique's theorem as `ProbabilityTheory.IsGaussian.exists_integrable_exp_sq` [@mathlib2026]. The theorem says that $e^{a\lvert g \rvert^2}$ is integrable for some $a > 0$, but its bound depends on the law. We found no concentration inequality for Lipschitz functions there, and no isoperimetric theorem. We plan proofs of @prop:cms-equivalence and @lem:cms-median-mean in `Math3/P8/Ch03Concentration.lean`. @exr:cms-lean-direction proves the step of @thm:cms-sphere about directions.
