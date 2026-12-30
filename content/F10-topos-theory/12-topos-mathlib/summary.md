---
title: Summary
---

- Mathlib builds a sieve in two steps: a presieve is a predicate on the arrows into `X`, and a sieve adds `downward_closed`. The composite $fg$ of this book is `g ≫ f` in Lean (@sec:tmlb-opening).
- `GrothendieckTopology` has the three axioms of Chapter 2, and `Presieve.IsSheaf` is the sheaf condition for types. A presheaf with values in a category is a sheaf when the maps from each fixed object form a sheaf of sets (@def:tmlb-sheaf-values, @prop:tmlb-values).
- Lean records size by universe levels. Lean finds sheafification for sheaves of types when the values have a level at least that of the objects and arrows. This covers each small site (@prop:tmlb-small-site). On a large site it can fail (@fig:tmlb-universes).
- `Subobject.Classifier` does not ask for a terminal $\Omega_0$, but it forces one. A classifier represents the subobjects, forces a well-powered category, and is unique up to a unique isomorphism (@prop:tmlb-classifier-unique). Mathlib has classifiers for presheaves and for sheaves on each site.
- A point of a site is a functor to sets with a cofiltered category of elements that sends covers to jointly surjective families. These are the flat continuous functors of Chapter 7 (@prop:tmlb-point). Conservative families of points give enough points.
- Presheaves and sheaves are cartesian closed in Mathlib. A functor between sites can be cover-preserving, cocontinuous (@def:tmlb-cocontinuous), continuous or a dense subsite. The equivalence `IsDenseSubsite.sheafEquiv` is the comparison lemma. A structure for geometric morphisms is short to write.
- At commit `fc4f59e5`, the table of 26 main theorems has 7 in Mathlib and 9 in part, and our search did not find 10 (@fig:tmlb-map). The theory of elementary toposes was not found.
- Recent work includes condensed sets and claims on $(\infty,1)$-toposes in preprints of December 2026. Lawvere's first problem has a published solution, and a preprint claims a solution of his fourth problem.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $g \gg f$ | the composite of two morphisms of a category in the order of the arrows, first $g$ and then $f$; this book writes it $fg$ | @sec:tmlb-opening |
| $\mathsf{Sh}(\mathcal{C}, J; \mathcal{A})$ | the sheaves on $(\mathcal{C}, J)$ with values in $\mathcal{A}$ | @sec:tmlb-topologies |
| $u_! S$, $u^\ast R$ | the pushforward and the pullback of sieves along a functor | @sec:tmlb-functors |
