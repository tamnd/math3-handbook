---
title: Notes
---

## History

Hilbert used weak convergence in 1906, in the fourth communication on integral equations, for the bounded forms in infinitely many variables [@hilbert1906]. Riesz showed in 1909 that the bounded functionals on $C[a, b]$ are Stieltjes integrals [@riesz1909], so that the weak-star convergence of Section 7.4 became a convergence of functions of bounded variation. Helly proved in 1912 that a bounded sequence of monotone functions has a subsequence that converges at each point [@helly1912]. With Riesz's theorem, this is a form of @prop:wtop-sequential for $C[a, b]^*$.

Banach's book of 1932 studied the weak convergence of sequences and the weak-star convergence of functionals, and proved that a bounded sequence of functionals on a separable space has a weak-star convergent subsequence [@banach1932]. Mazur proved in 1933 that closed convex sets are separated from the points outside them, and drew the consequences for closed convex sets [@mazur1933]. Tychonoff showed in 1935 that each product of compact spaces is compact [@tychonoff1935].

Goldstine proved in 1938 that the image of the ball is weak-star dense in the ball of the bidual [@goldstine1938]. Alaoglu proved in 1940 that the dual ball is weak-star compact [@alaoglu1940]. Krein and Milman proved in the same year that a weak-star compact convex set in a dual space is the closed convex hull of its extreme points [@kreinmilman1940]. De Branges gave the proof of the Stone-Weierstrass theorem of Section 7.7 in 1959 [@debranges1959].

## Where it goes

Chapter 9 shows that a compact operator maps weakly convergent sequences to sequences that converge in norm. Chapter 11 gives the set of the characters of a commutative Banach algebra the weak-star topology, and the Banach-Alaoglu theorem makes it a compact space. Chapter 12 puts the weak and weak-star topologies among the locally convex spaces.

The invariant measures of Section 7.5 start the ergodic theory of N16. The direct method of Section 7.6 is a first step to the weak solutions of the elliptic equations of N11.

## Other books

[@brezis2011, Chapter 3] treats the weak and weak-star topologies, the Banach-Alaoglu theorem, reflexive and separable spaces, and Mazur's lemma, with the applications to minimization. [@folland1999, Section 5.4] proves Alaoglu's theorem by Tychonoff's theorem, as in Section 7.5. [@albiackalton2016, Chapter 2] proves Schur's theorem on $\ell^1$.

Mathlib has the weak topology of a space as `WeakSpace` and the weak-star topology of the dual as `WeakDual` [@mathlib2026]. The Banach-Alaoglu theorem is `WeakDual.isCompact_closedBall`, with the polar form `WeakDual.isCompact_polar` and the polar set `WeakDual.polar`. For a separable space, `WeakDual.isSeqCompact_closedBall` gives the sequential compactness of @prop:wtop-sequential. The closed convex hull is `closedConvexHull`, and the extreme points of a set are `Set.extremePoints`. The Krein-Milman theorem is `closure_convexHull_extremePoints`, with `IsCompact.extremePoints_nonempty` for the existence of an extreme point. Mathlib states it in each locally convex Hausdorff space, which contains both cases of @thm:wtop-krein-milman.
