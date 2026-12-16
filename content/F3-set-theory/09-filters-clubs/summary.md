---
title: Summary
---

- A filter on $S$ is a family of subsets that contains $S$, omits $\emptyset$, and is closed under supersets and finite intersections (@def:club-filter). The principal filters $\langle A \rangle$ (@def:club-principal) are all the filters on a finite set, so $n$ points carry $2^n - 1$ filters. The cofinite sets form the Fréchet filter (@def:club-frechet). Ideals are the duals of filters (@def:club-ideal).
- An ultrafilter contains each set or its complement (@def:club-ultrafilter). It is the same as a maximal filter, or a filter that contains a part of each union that it contains (@prop:club-ultrafilter-char). An ultrafilter is principal if and only if it contains a finite set (@prop:club-finite-principal).
- With the axiom of choice, each filter extends to an ultrafilter, by Zorn's lemma (@thm:club-ultrafilter-exists). So nonprincipal ultrafilters on $\omega$ exist, and the proof does not say which sets they contain.
- Along an ultrafilter on $\omega$, each bounded sequence has exactly one limit (@ex:club-ultralimit). A nonprincipal ultrafilter gives a short proof of Ramsey's theorem for pairs (@thm:club-ramsey), and ultrafilters build ultraproducts (Section 9.3).
- In a regular uncountable $\kappa$, a club is a closed unbounded set (@def:club-club). Fewer than $\kappa$ clubs meet in a club, and the sets that contain a club form the club filter (@thm:club-club-filter). The range and the fixed points of a normal function are clubs (@prop:club-fixed-points).
- The diagonal intersection of $\kappa$ clubs is a club (@def:club-diagonal-intersection, @prop:club-diagonal). A stationary set meets each club (@def:club-stationary). The ordinals of cofinality $\omega$ form a stationary set in $\omega_2$ that is not a club (@prop:club-cof-omega-stationary).
- Fodor's lemma: a regressive function on a stationary set is constant on a stationary subset (@def:club-regressive, @thm:club-fodor).
- Ulam's theorem: no nonprincipal ultrafilter on $\omega_1$ is closed under countable intersections, so no measure with values $0$ and $1$ on all subsets of $\omega_1$ vanishes on points (@thm:club-ulam). The proof uses the Ulam matrix.
- Mathlib has `Filter`, `Ultrafilter`, `Filter.cofinite`, `Filter.hyperfilter`, `IsClub` and `IsStationary`, and Fodor's lemma is `exists_isStationary_preimage_singleton`.
