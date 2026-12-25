---
title: Notes
---

## History

Haar constructed the invariant measure on a group with a countable base in 1933 [@haar1933]. In the next year Pontryagin proved the duality between compact and discrete groups with a countable base [@pontryagin1934]. Van Kampen extended it to locally compact abelian groups [@vankampen1935]. Weil's book of 1940 has the Haar measure on every locally compact group. It builds the Fourier transform and duality on it [@weil1940]. Bochner's theorem on the line is in his book on Fourier integrals [@bochner1932]. Gelfand and Raikov proved with positive definite functions that every locally compact group has enough irreducible unitary representations [@gelfandraikov1943]. For an abelian group these are the characters.

## Where it goes

Volume N26 replaces characters by unitary representations when the group is not abelian. In number theory the Poisson formula on LCA groups gives functional equations of zeta functions. Positive definite functions return in probability as the covariances of stationary processes.

## Other books

[@folland1999, Chapter 8] treats the transform on $\mathbb{R}^n$ and the torus side by side. Weil's book [@weil1940] has the general theory.

Mathlib has the group `PontryaginDual G` of the continuous homomorphisms into `Circle`, with the compact-open topology, and the map `PontryaginDual.map` of a homomorphism [@mathlib2026]. The identification of the two circles is `AddCircle.toCircle`, and the Haar measure is `MeasureTheory.Measure.haar`. The finite case of @thm:pont-duality is `AddChar.doubleDualEquiv`.
