---
title: Notes
---

## History

Killing studied the characteristic equation of $\operatorname{ad} x$ and the invariants that its coefficients give [@killing1888]. When $L = [L, L]$, the second coefficient is $-\tfrac12\kappa(x, x)$ (@exr:kill-char-poly). Cartan's thesis of 1894 gave complete proofs for Killing's classification of the simple algebras. It used this quadratic form for the two criteria of this chapter [@cartan1894]. Later Cartan also classified the real forms [@hawkins2000].

## Where it goes

Chapter 5 uses the trace forms of other modules to build the Casimir element and to prove Weyl's theorem. Chapter 6 restricts $\kappa$ to a Cartan subalgebra and gets the euclidean space of the roots.

In Mathlib [@mathlib2026] the forms are `LieModule.traceForm` and `killingForm`. The theorem `LieModule.isNilpotent_derivedSeries_of_traceForm_eq_zero` is close to @thm:kill-cartan-solvable. It assumes that the whole trace form is $0$, and it concludes that $[L, L]$ acts by nilpotent maps. @cor:kill-solvable-killing is `LieAlgebra.isSolvable_of_killingForm_apply_lie_eq_zero`. The class `LieAlgebra.IsKilling` says that $\kappa$ is nondegenerate, and @thm:kill-cartan-semisimple is `LieAlgebra.hasTrivialRadical_iff_isKilling`. @thm:kill-derivations-inner is `LieDerivation.IsKilling.exists_eq_ad`. @prop:kill-sl-n and @prop:kill-solvable-converse are not yet in Mathlib.

## Other books

[@humphreys1972, Chapter II] proves the results of Sections 4.4 to 4.7 in its Sections 4 and 5, with the same trace lemma. [@erdmannwildon2006, Chapter 9] gives Cartan's criteria over $\mathbb{C}$ with complex conjugation, as in @exr:kill-trace-lemma. [@jacobson1962, Chapter III] works over any field of characteristic $0$.
