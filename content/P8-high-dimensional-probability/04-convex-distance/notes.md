---
title: Notes
---

## History

Michel Talagrand published the convex distance and the inequality in 1995, in a long paper on product spaces [@talagrand1995]. The applications there include bin packing, increasing subsequences, first passage times, and norms of random sums. A shorter paper from 1996 explains the ideas [@talagrand1996]. The proof in this chapter is his induction.

Talagrand had a first form for the cube of signs in 1988 [@talagrand1988]. For tours and bins the bounds before came from martingales, in a paper of Wansoo T. Rhee and Talagrand from 1987 [@rheetalagrand1987]. The constant $4$ of @lem:tcd-squares is in Problem 57 of Donald Newman's book [@newman1982].

The question about the longest increasing subsequence is from Stanislaw Ulam. Jinho Baik, Percy Deift and Kurt Johansson found the limit law in 1999 [@baikdeiftjohansson1999].

The algorithm of @sec:tcd-computing is due to B. F. Mitchell, V. F. Dem'yanov and V. N. Malozemov [@mitchell1974].

## Where it goes

Chapter 5 proves concentration by entropy, also for the longest increasing chain. Chapter 6 bounds the size of the norm of a random matrix.

## Other books

Stéphane Boucheron, Gábor Lugosi and Pascal Massart treat the convex distance and its applications in detail [@boucheron2013, Chapter 7]. Michael Steele's lectures are on the probability theory of tours, matchings and subsequences [@steele1997].

## Lean

Mathlib has the Hamming distance as `hammingDist` and convex hulls as `convexHull` [@mathlib2026]. The convex distance and Talagrand's inequality were not found there. @lem:tcd-exponent and @prop:tcd-hull are planned as new ties.
