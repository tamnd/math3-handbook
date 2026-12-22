---
title: Notes
---

## History

Von Neumann proved the spectral theorem for unbounded self-adjoint operators in a paper of 1930 that also introduced the abstract Hilbert space and the distinction between symmetric and self-adjoint operators [@vonneumann1930]. His proof went through the Cayley transform, as in @thm:spub-spectral, and the theorem became the basis of his book on quantum mechanics [@vonneumann1932], where observables are self-adjoint operators and the spectral measure $\mu_x$ of a unit vector is the probability law of a measurement in the state $x$. Stone's book of 1932 developed the theory independently and in great detail [@stone1932]. It contains the formula of @exr:spub-stieltjes, which recovers the spectral projections from the resolvent.

In 1936 F. Riesz and Lorch gave a proof that avoids the Cayley transform. They apply the bounded spectral theorem to $(I + A^2)^{-1}$ and to $A (I + A^2)^{-1}$, the route through bounded functions of $A$ that @thm:spub-multiplication-form takes with $h(A)$. Later books often prefer it, since it extends directly to normal operators. The book of Riesz and Sz.-Nagy gives the theory of spectral families in its classical form [@riesznagy1955].

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Nelson's paper on analytic vectors gave the example of @exr:spub-nelson and the positive result that commutation on a core suffices when $A^2 + B^2$ is essentially self-adjoint there [@nelson1959]. It also proves that a symmetric operator with a dense set of analytic vectors is essentially self-adjoint.

## Where it goes

Chapter 5 proves Stone's theorem, that every strongly continuous unitary group is $e^{-itA}$ for a self-adjoint $A$. Chapter 6 builds self-adjoint operators from quadratic forms, and Chapter 7 shows that $-\Delta + V$ is self-adjoint for suitable potentials, so that the theorem applies to Schrödinger operators. The criterion of @thm:spub-compact-resolvent returns in Chapter 8, where the essential spectrum measures how far an operator is from having compact resolvent, in Chapter 9 with the min-max principle, and in Chapter 11, which counts the eigenvalues of the Dirichlet Laplacian on a bounded domain. The examples of @sec:spub-examples come from N8, and the Sturm-Liouville operators of N4 have compact resolvent as in @ex:spub-dirichlet-interval.

## Other books

[@reedsimon1972, Sections VIII.3 to VIII.5] proves the theorem in its multiplication form first, through the bounded theorem for the resolvents, and treats strongly commuting operators and the functional calculus. [@schmudgen2012, Chapters 4 and 5] proves it with the Cayley transform and with bounded transforms, for self-adjoint and normal operators, and discusses Nelson's example in detail. [@teschl2014, Chapter 3] gives a short proof through the Borel transform of the spectral measure, as in @exr:spub-stieltjes, aimed at Schrödinger operators. [@rudin1991, Chapter 13] proves the theorem for unbounded normal operators from the bounded case, through the operator $(I + T^* T)^{-1}$.

Mathlib has unbounded operators as `LinearPMap`, with the adjoint `LinearPMap.adjoint` and self-adjointness `IsSelfAdjoint` for partial maps. The continuous functional calculus `cfc` covers bounded operators. There is no spectral theorem for unbounded self-adjoint operators and no projection-valued measures, so @thm:spub-spectral is not yet in Mathlib [@mathlib2026].
