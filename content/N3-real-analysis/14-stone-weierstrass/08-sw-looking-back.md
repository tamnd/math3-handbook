---
title: Looking back
---

This book began with a distance between two points and ended with a theorem about the space $C(K)$ of the continuous functions on a compact metric space. Two of its theorems describe the subsets of $C(K)$ from opposite sides.

## Compact sets and dense sets of C(K)

The Arzelà-Ascoli theorem (@thm:asc-arzela-ascoli) says which subsets of $C(K)$ are small: a closed set is compact exactly when it is bounded and equicontinuous. A compact set of $C(K)$ has no interior points, since $C(K)$ has infinite dimension. The Stone-Weierstrass theorem says which subalgebras are large: a subalgebra is dense exactly when it separates points and vanishes at no point. Both theorems reduce a question about infinitely many functions to a condition that we check with finitely many points or with one $\delta$ for all functions.

The two theorems also work together. Peano's theorem (@sec:asc-peano) needed a compact family of approximate solutions. Many proofs in later books approximate a continuous function by a polynomial or a trigonometric polynomial, prove a statement for the approximation by an explicit computation, and pass to the limit with a uniform bound. @prop:sw-moments is the first example of this pattern.

## What the book used

The proofs of this chapter used most of the book. Compactness gave the finite covers in @thm:sw-lattice and the existence of a best approximation. Completeness and Dini's theorem gave the limit of the iteration for $\sqrt t$. The separability of $C(K)$ extends the example of $C[a, b]$ in @ex:mtop-separable-spaces to all compact metric spaces. Each of these is a property of a metric space, not of the real line.

## Where it goes

N4 Ordinary Differential Equations solves $y' = f(t, y)$ with the contraction principle of Chapter 8 and with Peano's theorem, and studies how the solutions depend on the data with the derivatives of Chapter 11. N5 Complex Analysis works in spaces of holomorphic functions with the uniform distance on compact sets. There the theorem of Montel is a form of Arzelà-Ascoli, and the theorem of Runge replaces Weierstrass's theorem. Polynomials in $z$ approximate holomorphic functions on compact sets with connected complement, but @sec:sw-complex shows that they cannot approximate all continuous ones.

N6 Measure and Integration builds the Lebesgue measure and integral that Chapter 13 started. N7 Functional Analysis studies Banach spaces in general. It uses the Baire theorem of Chapter 9 for the open mapping and closed graph theorems, and it shows that the bounded linear functionals on $C(K)$ are integrals against measures. G1 Topology defines compact spaces without a distance. The proofs of @thm:sw-lattice and @thm:sw-stone-weierstrass work word for word on a compact Hausdorff space, with a lemma of Urysohn in place of the function $d(\cdot, x)$. N8 Fourier Analysis proves that Fejér's averages of a Fourier series converge uniformly, which gives a constructive form of @cor:sw-trigonometric.
