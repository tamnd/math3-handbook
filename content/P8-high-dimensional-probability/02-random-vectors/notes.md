---
title: Notes
---

## History

In 1860 James Clerk Maxwell derived the normal law for the velocities in a gas [@maxwell1860]. He used that the components are independent and that the law is invariant under rotations. A gas with a fixed total energy gives a point on a sphere of high dimension. The velocity of one molecule is a few coordinates of this point. Émile Borel treated this problem in 1914 and proved the limit law for one coordinate. The theorem was often given to Henri Poincaré. Persi Diaconis and David Freedman did not find it in his works, and they name Borel as the earliest source that they know [@diaconisfreedman1987]. The three names in @thm:rvd-maxwell are the names in use.

Alexander Grothendieck proved his inequality in a paper on tensor products of Banach spaces, and asked for the best constant [@grothendieck1953]. Jean-Louis Krivine found the proof with $\pi / (2 \log(1 + \sqrt2))$ and conjectured that this number is the best constant [@krivine1979]. The conjecture was open until Mark Braverman, Konstantin Makarychev, Yury Makarychev and Assaf Naor proved that the best constant is strictly smaller [@braverman2013]. Its value is not known.

Michel Goemans and David Williamson introduced the rounding of a semidefinite program by a random hyperplane in 1995, with the factor $0.878$ for the largest cut [@goemanswilliamson1995]. Noga Alon and Assaf Naor used Grothendieck's inequality to approximate the cut norm of a matrix, and turned Krivine's proof into an algorithm [@alonnaor2006].

## Where it goes

Chapter 3 replaces the length $\lvert X \rvert$ by any function on the sphere or in Gauss space that does not change fast, and proves the same concentration. Chapter 6 puts independent isotropic sub-Gaussian vectors in the rows of a matrix, and uses @eq:rvd-density-bound for the least singular value. In Chapter 8 the isotropic vectors are samples, and the question is how many of them one needs to estimate $\Sigma$. Volume C4 studies the semidefinite programs of @sec:rvd-grothendieck.

## Other books

Roman Vershynin's book has the same subjects in its Chapter 3 [@vershynin2018, Chapter 3]. Martin Wainwright treats sub-Gaussian and sub-exponential variables [@wainwright2019, Chapter 2].

## Lean

Mathlib has Gaussian vectors as `ProbabilityTheory.multivariateGaussian μ S` on `EuclideanSpace ℝ ι`, and the surface measure as `MeasureTheory.Measure.toSphere` [@mathlib2026]. The norm $\lVert \cdot \rVert_{\psi_2}$, sub-Gaussian vectors, isotropic vectors, the Poincaré-Maxwell-Borel theorem and Grothendieck's inequality were not found there. @exr:rvd-lean-trace proves the trace identity from a hypothesis on the matrix of the second moments.
