---
title: Dimension
---

The rank-nullity theorem counts dimensions. A1 builds dimension in Chapter 5: independent lists, bases, the exchange lemma, and the theorem that all bases of a space have the same length. This section explains why the chapter takes all of this from Mathlib, shows the names that it uses, and defines the rank and the nullity of a map.

## Why we take it

A formalization of A1, Chapter 5 is a project of its own. Its central proof, that two bases have the same length, needs the exchange lemma, finite lists of vectors with their combinations, and induction on the length. Each of these is a few pages of Lean. A formalization of Chapter 6 would wait for all of it, and none of it is about linear maps. Mathlib has the whole theory, for vector spaces of any dimension, and over rings that are not fields as well. So we use it and keep our attention on Chapter 6. This is the rule of Section 9.1 again: we take what we use.

The price is that we must learn the names. Four of them carry the chapter.

- `Module.Basis ι K V` is the type of the bases of `V` indexed by the type `ι`. A basis `b` is a function from `ι` to `V`, so `b i` is a vector. Its field `repr` gives the coordinates of a vector in the basis.
- `FiniteDimensional K V` is a class, which says that `V` has a finite spanning set.
- `Module.finrank K V : ℕ` is the dimension of `V` when `V` has finite dimension, and `0` otherwise. @pit:fla-missing-hypothesis showed the danger of this junk value.
- `Submodule K V` is the type of subspaces, as in Section 9.3. A subspace `S` becomes a type `↥S`, as Section 8.5 explained, and `Module.finrank K S` is its dimension.

Here are two of them at work. `Pi.basisFun K (Fin n)` is the standard basis of `Kⁿ`, and `Module.finrank_fin_fun` says that `Kⁿ` has dimension `n`.

```lean
open Module

example : finrank ℝ (Fin 3 → ℝ) = 3 := Module.finrank_fin_fun ℝ

example : Pi.basisFun ℝ (Fin 3) 1 = ![0, 1, 0] := by
  ext i
  fin_cases i <;> simp
```

The dimension of a space with a basis is the number of the basis vectors. In Mathlib this is the lemma `Module.finrank_eq_card_basis`, which formalizes @def:dimension of A1 together with the theorem that makes the definition sound.

## Rank and nullity

With `finrank`, the two numbers of A1, @def:rank-of-map and @def:nullity, are one line each. Both are `noncomputable`, since Mathlib defines `finrank` through cardinal numbers, which do not compute.

```lean
open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

namespace F4

noncomputable def rankOf (T : V →ₗ[K] W) : ℕ := finrank K (LinearMap.range T)

noncomputable def nullity (T : V →ₗ[K] W) : ℕ := finrank K (LinearMap.ker T)

end F4
```

For the map `T3` of Section 9.3, the nullity is $2$ and the rank is $1$.

## The extension of a basis

The proof of the rank-nullity theorem in A1 starts with a basis $\mathbf{k}_1, \dots, \mathbf{k}_q$ of the kernel, and extends it by @thm:basis-exists to a basis $\mathbf{k}_1, \dots, \mathbf{k}_q, \mathbf{v}_1, \dots, \mathbf{v}_r$ of $V$. Mathlib has this extension as `Module.Basis.extend`, and as `Module.Basis.sumExtend` for a list given as a function. @fig:fla-basis-extension shows it for `T3`: the kernel is a plane with the basis $\mathbf{k}_1 = (1, -1, 0)$ and $\mathbf{k}_2 = (0, 0, 1)$, and one new vector $\mathbf{v}_1 = (1, 0, 0)$ completes a basis of $\mathbb{R}^3$.

::: figure fig:fla-basis-extension {fig=f4-fla-basis-extension width=0.8}
The extension of a basis for the map `T3` of Section 9.3. The kernel is the plane $x + y = 0$, with the basis $\mathbf{k}_1 = (1, -1, 0)$ and $\mathbf{k}_2 = (0, 0, 1)$. The new vector $\mathbf{v}_1 = (1, 0, 0)$ lies off the plane, and the three vectors form a basis of $\mathbb{R}^3$. The line $C$ spanned by $\mathbf{v}_1$ meets the plane only at $\mathbf{0}$, and the plane and the line together span $\mathbb{R}^3$.
:::

The new vectors span a subspace $C$, the line in the figure. It has two properties: $C$ meets the kernel only in $\mathbf{0}$, and the kernel and $C$ together span $V$. Such a subspace is a complement of the kernel. In Lean it is often easier to work with the subspace $C$ than with the vectors $\mathbf{v}_j$, since a subspace carries no indices. Mathlib states the existence of a complement as follows.

```lean
#check @Submodule.exists_isCompl
```

```text
@Submodule.exists_isCompl : ∀ {K : Type u_4} {V : Type u_5} [inst : DivisionRing K] [inst_1 : AddCommGroup V]
  [inst_2 : Module K V] (p : Submodule K V), ∃ q, IsCompl p q
```

The proposition `IsCompl p q` comes from the theory of lattices. It says that `p ⊓ q = ⊥` and `p ⊔ q = ⊤`: the meet of the two subspaces is the zero subspace, and their join is the whole space. These are the two properties of $C$. Mathlib proves `Submodule.exists_isCompl` with a left inverse of the inclusion of `p` into `V`, and it builds that left inverse by the extension of a basis. So the proof of A1 and the proof of the next section rest on the same fact. The dimensions of a subspace and a complement add up:

```lean
#check @Submodule.finrank_add_eq_of_isCompl
```

```text
@Submodule.finrank_add_eq_of_isCompl : ∀ {K : Type u_4} {V : Type u_5} [inst : DivisionRing K] [inst_1 : AddCommGroup V]
  [inst_2 : Module K V] [FiniteDimensional K V] {U W : Submodule K V},
  IsCompl U W → finrank K ↥U + finrank K ↥W = finrank K V
```

This is the count $\dim V = q + r$ of the proof of A1: the basis of $V$ has the $q$ vectors of the kernel and the $r$ vectors of $C$.

Both lemmas ask for a `DivisionRing`, not a `Field`. A division ring is a field without the law $ab = ba$. Mathlib states each lemma with the weakest hypotheses that its proof needs, and a field is a division ring, so the lemmas apply to our `K`. Chapter 4 explained how instance search finds the division ring from the field.

::: check chk:fla-dimension
1. What is `Module.finrank ℝ (ℕ → ℝ)`, and why?
2. Give a complement of the kernel of `T3` other than the line through $(1, 0, 0)$.
3. Why can a lemma about a `DivisionRing` be used for a `Field`?
:::
