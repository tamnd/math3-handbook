---
title: Notes
---

## History

Von Neumann proved the spectral theorem for unbounded self-adjoint operators in a paper of 1930 that also introduced the abstract Hilbert space and the distinction between symmetric and self-adjoint operators [@vonneumann1930]. His proof went through the Cayley transform, as in @thm:spub-spectral, and the theorem became the basis of his book on the mathematical foundations of quantum mechanics [@vonneumann1932]. There observables are self-adjoint operators, the spectral measure $\mu_x$ of a unit vector is the probability law of a measurement in the state $x$, and position and momentum are the standard pair of @ex:spub-position-momentum. Stone's book of 1932 developed the theory independently and in great detail [@stone1932]. It contains the formula of @exr:spub-stieltjes, which recovers the spectral projections from the resolvent, and the treatment of commuting operators by their resolvents.

In 1936 F. Riesz and Lorch gave a proof that avoids the Cayley transform. They apply the bounded spectral theorem to $(I + A^2)^{-1}$ and to $A (I + A^2)^{-1}$, the route through bounded functions of $A$ that @thm:spub-multiplication-form takes with $h(A)$. Later books often prefer it, since it extends directly to normal operators. The book of Riesz and Sz.-Nagy gives the theory of spectral families in its classical form [@riesznagy1955].

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Nelson's paper on analytic vectors gave the example of two self-adjoint operators that commute on a common invariant core but not strongly, together with the positive result that commutation on a core suffices when $A^2 + B^2$ is essentially self-adjoint there [@nelson1959]. The same paper proves that a symmetric operator with a dense set of analytic vectors is essentially self-adjoint, a tool that returns in the study of Lie group representations.

## Where it goes

Chapter 5 uses the functional calculus for the unitary groups $e^{-itA}$ and proves Stone's theorem, that every strongly continuous unitary group has this form. Chapter 6 builds self-adjoint operators from quadratic forms, and Chapter 7 shows that $-\Delta + V$ is self-adjoint for suitable potentials, so that the theorem of this chapter applies to Schrödinger operators. The criterion of @thm:spub-compact-resolvent returns in Chapter 8, where the essential spectrum measures how far an operator is from having compact resolvent, and in Chapter 9, where the eigenvalues of an operator with compact resolvent are given by the min-max principle. Chapter 11 counts the eigenvalues of the Dirichlet Laplacian on a bounded domain, which has compact resolvent. The examples of @sec:spub-examples come from N8, Chapters 6, 11 and 12, where the transform, the oscillator and the heat and Schrödinger equations are treated, and the Sturm-Liouville operators of N4, Chapter 8, are the operators with compact resolvent of @ex:spub-dirichlet-interval.

## Other books

[@reedsimon1972, Sections VIII.3 to VIII.5] proves the theorem in its multiplication form first, through the bounded theorem for the resolvents, and treats strongly commuting operators and the functional calculus. [@schmudgen2012, Chapters 4 and 5] proves it with the Cayley transform and with bounded transforms, for self-adjoint and normal operators, and discusses Nelson's example in detail. [@teschl2014, Chapter 3] gives a short proof through the Borel transform of the spectral measure, as in @exr:spub-stieltjes, aimed at Schrödinger operators. [@rudin1991, Chapter 13] proves the theorem for unbounded normal operators from the bounded case, through the operator $(I + T^* T)^{-1}$.

Mathlib has unbounded operators as `LinearPMap`, with the adjoint `LinearPMap.adjoint` and self-adjointness `IsSelfAdjoint` for partial maps. The continuous functional calculus `cfc` covers bounded operators. There is no spectral theorem for unbounded self-adjoint operators and no projection-valued measures, so @thm:spub-spectral is not yet in Mathlib [@mathlib2026].
