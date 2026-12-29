---
title: Summary
---

- A geometric morphism $f \colon \mathcal{F} \to \mathcal{E}$ is an adjunction $f^\ast \dashv f_\ast$ with a lex inverse image. Transformations go between inverse images (@def:gmor-geometric-morphism). Each Grothendieck topos has one map to $\mathsf{Set}$ up to a unique isomorphism (@prop:gmor-to-sets).
- The maps into $\mathsf{PSh}(\mathcal{C})$ are the flat functors $\mathcal{C} \to \mathcal{E}$, by $f \mapsto f^\ast \mathsf{y}$ and $A \mapsto - \otimes_{\mathcal{C}} A$ (@thm:gmor-diaconescu). On a category with finite limits, flat means lex (@thm:gmor-lex-extension). In general, flat means filtering: three families are jointly epic (@thm:gmor-filtering).
- The maps into $\mathsf{Sh}(\mathcal{C}, J)$ are the continuous flat functors (@thm:gmor-continuous). Morphisms of sites give geometric morphisms (@prop:gmor-site-morphism), and maps of frames are the geometric morphisms between localic toposes (@prop:gmor-frames).
- A point is a map from $\mathsf{Set}$. The points of $\mathsf{PSh}(\mathcal{C})$ are the functors with cofiltered category of elements (@prop:gmor-points-presheaf). The points of $\mathsf{Sh}(X)$ are the irreducible closed sets, and they are the points of $X$ exactly when $X$ is sober (@thm:gmor-points-space).
- A class of points separates maps exactly when it detects the covering sieves (@prop:gmor-enough-points), and then a set of points does (@cor:gmor-set-of-points). Sheaves on an atomless complete Boolean algebra have no point (@prop:gmor-no-points).
- A topos with a coherent site has a set of points that separates maps (@thm:gmor-deligne).
- The maps over $\mathcal{E}$ into $\mathcal{E}/X$ are the global elements of $f^\ast X$ (@prop:gmor-slice-maps). The maps into $\mathsf{PSh}(G)$ are the left $G$-torsors (@thm:gmor-torsors).
- The package `examples/F10/points` tests the filtering conditions, finds the points of small presheaf toposes and computes realizations of graphs.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f^\ast \dashv f_\ast$ | the inverse and direct image of a geometric morphism | @sec:gmor-definition |
| $\mathsf{Geom}(\mathcal{F}, \mathcal{E})$ | the geometric morphisms and their transformations | @sec:gmor-definition |
| $P \otimes_{\mathcal{C}} A$ | the tensor product of a presheaf and a functor | @sec:gmor-flat |
| $\operatorname{el}(A)$ | the category of elements of a functor $A \colon \mathcal{C} \to \mathsf{Set}$ | @sec:gmor-flat |
| $\mathsf{Flat}(\mathcal{C}, \mathcal{E})$ | the flat functors and their transformations | @sec:gmor-flat |
| $\mathsf{Flat}_J(\mathcal{C}, \mathcal{E})$ | the continuous flat functors | @sec:gmor-continuous |
| $\mathsf{Sh}(L)$ | the sheaves on a frame with the join topology | @sec:gmor-continuous |
| $\mathsf{Pt}(\mathcal{E})$ | the points of a topos | @sec:gmor-points |
| $X_p$ | the stalk of $X$ at a point $p$ | @sec:gmor-points |
| $S_p$ | the part of $A_p(c)$ that a sieve $S$ reaches | @sec:gmor-enough-points |
| $\mathsf{Geom}_{\mathcal{E}}(\mathcal{F}, \mathcal{E}/X)$ | the maps over $\mathcal{E}$ into a slice | @sec:gmor-torsors |
| $\mathsf{Tors}_G(\mathcal{E})$ | the left $G$-torsors in $\mathcal{E}$ | @sec:gmor-torsors |
