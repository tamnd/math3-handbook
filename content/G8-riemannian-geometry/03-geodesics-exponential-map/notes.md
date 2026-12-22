---
title: Notes
---

## History

Johann Bernoulli asked for the shortest line between two points of a surface, and the young Euler answered with a differential equation. The old name of a geodesic is shortest line, and Gauss used it in 1828. In Article 15 of his memoir he proves that the ends of shortest lines of equal length from one point form a curve that is normal to all these lines [@gauss1827]. This is @thm:rgeo-gauss-lemma for a surface. He gives two proofs. The first one is a calculation like ours, and the second one needs no calculation: it compares the lengths of two paths between shortest lines with an infinitely small angle at the start.

Jacobi lectured on dynamics in Königsberg, and Clebsch edited the lectures after his death [@jacobi1866]. Lecture 6 says that a great circle longer than $180^\circ$ is no longer a shortest line. On other surfaces it finds the limit from the envelope of the shortest lines from one point. Lecture 28 treats a point that moves on an ellipsoid with three axes and with no force. Jacobi finds its path by two integrals, each of one variable. He writes that the problem was believed to be unsolvable until then (@exr:rgeo-ellipsoid-jacobi).

Whitehead proved in 1932 that each point has small convex neighbourhoods [@whitehead1932]. He worked with the paths of a connection, so his theorem needs no metric.

## Where it goes

Chapter 5 differentiates families of geodesics, and with them the exponential map away from $0$. Chapter 6 asks when geodesics run for all times and when a shortest one exists. Chapter 7 looks at the second derivative of the energy, and at the point where a geodesic stops being shortest. Chapter 11 starts from the isometries of @exr:rgeo-point-symmetry. The good covers of Section 3.6 connect the differential forms of a manifold with its topology, as G4 and [@bott1982] show.

## Other books

[@lee2018, Chapters 5 and 6] has the same order: first the exponential map, then the distance. [@docarmo1992, Chapter 3] is short and includes the convex neighbourhoods. [@milnor1963] treats geodesics as the critical points of the energy on a space of paths. [@petersen2016, Chapter 5] treats geodesics together with the distance.

Mathlib has the existence and uniqueness of integral curves on manifolds, as `exists_isMIntegralCurveAt_of_contMDiffAt` and `isMIntegralCurveOn_Ioo_eqOn_of_contMDiff` [@mathlib2026]. This is the main tool for @thm:rgeo-geodesic-flow. It also has the length of a path in a Riemannian metric. It does not yet have geodesics or the exponential map of a metric.
