---
title: Filters and clubs in Lean
---

Mathlib has filters, ultrafilters, clubs and stationary sets, and it proves Fodor's lemma. Its definitions differ from ours in two ways that you need to know. This section shows the statements of the chapter in Mathlib. All the listings were checked with Lean 4 and Mathlib.

## Filters

A term `F : Filter α` is a family of sets of the type `α` that contains `Set.univ` and is closed under supersets and intersections. Mathlib does not ask that `∅ ∉ F`. The family of all sets is a filter, the least element `⊥` of the order on filters. The class `F.NeBot` says that `F ≠ ⊥`, which is property 2 of @def:club-filter. The order is the reverse of ours: `F ≤ G` means that each member of `G` is a member of `F`, so a smaller filter has more members.

```lean
example (S : Set ℕ) : S ∈ Filter.principal S := Filter.mem_principal_self S

example (A : Set ℕ) : A ∈ (Filter.cofinite : Filter ℕ) ↔ Aᶜ.Finite :=
  Filter.mem_cofinite

example (F : Filter ℕ) (A B : Set ℕ) (hA : A ∈ F) (hB : B ∈ F) : A ∩ B ∈ F :=
  Filter.inter_mem hA hB

example (F : Filter ℕ) (A B : Set ℕ) (hA : A ∈ F) (h : A ⊆ B) : B ∈ F :=
  Filter.mem_of_superset hA h
```

`Filter.principal S` is the principal filter $\langle S \rangle$ of @def:club-principal, and the first example says that it contains $S$. `Filter.cofinite` is the Fréchet filter of @def:club-frechet, and `Aᶜ` is the complement of `A`. The last two examples are properties 4 and 3 of @def:club-filter.

## Ultrafilters

```lean
example (U : Ultrafilter ℕ) (A : Set ℕ) : A ∈ U ∨ Aᶜ ∈ U :=
  Ultrafilter.mem_or_compl_mem U A

example (U : Ultrafilter (Fin 5)) : ∃ a, U = pure a :=
  Ultrafilter.eq_pure_of_finite U

example (F : Filter ℕ) [F.NeBot] : ∃ U : Ultrafilter ℕ, ↑U ≤ F :=
  Ultrafilter.exists_le F

example (F : Filter ℕ) [F.NeBot] : ↑(Ultrafilter.of F) ≤ F :=
  Ultrafilter.of_le F

example (A : Set ℕ) (h : A.Finite) : A ∉ Filter.hyperfilter ℕ :=
  Filter.notMem_hyperfilter_of_finite h
```

An `Ultrafilter α` is a filter with `NeBot` that is minimal in Mathlib's order, so maximal in ours. The first example is @def:club-ultrafilter. The second is @prop:club-finite-principal on the set `Fin 5` of five points: `pure a` is the principal ultrafilter at `a`. The third is @thm:club-ultrafilter-exists. Since the order is reversed, `↑U ≤ F` says that `U` contains each member of `F`. `Ultrafilter.of F` names one such ultrafilter, chosen with `Classical.choice`. `Filter.hyperfilter ℕ` is `Ultrafilter.of` the cofinite filter: a nonprincipal ultrafilter on `ℕ`, which contains no finite set.

## Clubs and stationary sets

Mathlib states clubs for a linearly ordered type `α` in which each nonempty set has a least element, the class `WellFoundedLT α`. Our $\kappa$ is the type of the ordinals below $\kappa$. `IsClub s` asks that `s` be cofinal, that is unbounded, and closed: each directed subset of `s` with a supremum in `α` has that supremum in `s`. The hypothesis `Order.cof α ≠ ℵ₀` replaces $\operatorname{cf} \kappa > \omega$. `IsStationary s` says that `s` meets each club.

```lean
example {α : Type} [LinearOrder α] [WellFoundedLT α] (s t : Set α)
    (h : Order.cof α ≠ Cardinal.aleph0) (hs : IsClub s) (ht : IsClub t) :
    IsClub (s ∩ t) :=
  IsClub.inter h hs ht

example {α : Type} [LinearOrder α] [WellFoundedLT α] (f : α → α)
    (hf : Order.IsNormal f) : IsClub (Set.range f) :=
  hf.isClub_range

example {α : Type} [LinearOrder α] [WellFoundedLT α] (f : α → α)
    (h : Order.cof α ≠ Cardinal.aleph0) (hf : Order.IsNormal f) :
    IsClub (Function.fixedPoints f) :=
  Order.IsNormal.isClub_fixedPoints h hf

example {α : Type} [LinearOrder α] [WellFoundedLT α] [Nonempty α] (s : Set α)
    (h : Order.cof α ≠ Cardinal.aleph0) (hs : IsClub s) : IsStationary s :=
  hs.isStationary h
```

The first example is the case of two clubs in @thm:club-club-filter. Mathlib also has `IsClub.sInter` for fewer than `Order.cof α` clubs. The second and third are @prop:club-fixed-points: `Order.IsNormal f` says that `f` is normal, and `Function.fixedPoints f` is the set of its fixed points. The last example says that each club is stationary.

## Fodor's lemma

```lean
example {α : Type} [LinearOrder α] [WellFoundedLT α] [IsRegularCardinalOrder α]
    (s : Set α) (f : α → α) (hcof : Order.cof α ≠ Cardinal.aleph0)
    (hs : IsStationary s) (hf : ∀ x ∈ s, f x < x) :
    ∃ a, IsStationary (s ∩ f ⁻¹' {a}) :=
  exists_isStationary_preimage_singleton hcof hs hf
```

This is @thm:club-fodor. The class `IsRegularCardinalOrder α` says that the order type of `α` is a regular cardinal, and `hcof` that it is not $\aleph_0$. The hypothesis `hf` says that `f` is regressive on `s`, and `s ∩ f ⁻¹' {a}` is the set of the points of `s` that `f` sends to `a`. Mathlib asks that `f x < x` for each `x ∈ s`. Then `s` cannot contain the least point of `α`, so our condition $\alpha > 0$ is not needed. We know of no statement of @thm:club-ulam in Mathlib.
