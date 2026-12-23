---
title: Notes
---

## History

Michel Talagrand published the convex distance and the inequality in 1995, in a long paper on product spaces [@talagrand1995]. The paper has three ways to measure the distance from a point to a set, and many applications to combinatorics and probability: bin packing, increasing subsequences, first passage times, and norms of random sums. A shorter paper from 1996 explains the ideas [@talagrand1996]. The proof in this chapter is his induction.

Before this, bounds of this kind came from martingales. WanSoo Rhee and Talagrand used them in 1987 for bin packing and for the shortest tour [@rheetalagrand1987]. For the tour the bounded differences of @prop:mart-azuma are not enough, because each point can change the length by a constant.

Beardwood, Halton and Hammersley proved the limit theorem for the shortest tour in 1959 [@beardwood1959]. The question about the longest increasing subsequence is from Stanislaw Ulam. Vershik and Kerov [@vershik1977] and Logan and Shepp [@logan1977] found the constant $2$ in 1977, and Jinho Baik, Percy Deift and Kurt Johansson found the limit law in 1999 [@baikdeiftjohansson1999].

The algorithm of @sec:tcd-computing is due to B. F. Mitchell, V. F. Dem'yanov and V. N. Malozemov [@mitchell1974].

## Where it goes

Chapter 5 proves concentration by entropy. There the longest increasing chain comes back as a function that bounds itself. Chapter 6 bounds the size of the norm of a random matrix, which @cor:tcd-matrix-norm leaves open. Chapters 7 to 10 bound the means of norms and of suprema.

## Other books

Stéphane Boucheron, Gábor Lugosi and Pascal Massart treat the convex distance and its applications in detail [@boucheron2013, Chapter 7]. Michael Steele's lectures are on the probability theory of tours, matchings and subsequences [@steele1997].

## Lean

Mathlib has the Hamming distance as `hammingDist`, products of measures as `MeasureTheory.Measure.pi`, and convex hulls as `convexHull` [@mathlib2026]. The convex distance and Talagrand's inequality were not found there. @lem:tcd-exponent and @prop:tcd-hull are planned as new ties, because they need no measure theory. @exr:tcd-lean-patterns proves the first facts about the patterns.
