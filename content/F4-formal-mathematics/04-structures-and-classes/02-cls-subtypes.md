---
title: Subtypes and bundled data
---

A structure can hold one value and one proof about it. This case is so common that Lean has a notation for it, the subtype. Mathlib uses the same idea on a larger scale: a linear map is a structure that holds a function and the proofs that the function is linear.

## Subtypes

For a type `α` and a predicate `p : α → Prop`, the type `{x : α // p x}` has as values the pairs of an `x : α` and a proof of `p x`.

::: definition def:cls-subtype (Subtype)
The **subtype** `{x : α // p x}` is the structure `Subtype p`, with two fields: `val : α` and `property : p val`. A value is written `⟨a, h⟩`, where `h : p a`.
:::

::: lean def:cls-subtype
:::

```lean
#check ({n : ℕ // n.Prime})
def F4.seven : {n : ℕ // n.Prime} := ⟨7, by norm_num⟩
#check F4.seven.val
#check F4.seven.property
#eval F4.seven.val
```

```text
{ n // Nat.Prime n } : Type
↑F4.seven : ℕ
F4.seven.property : Nat.Prime ↑F4.seven
7
```

Lean shows `F4.seven.val` as `↑F4.seven`. The arrow is a coercion: where a natural number is needed, Lean puts `val` around a value of the subtype, and the up arrow marks the place (Section 4.6). A subtype is not a subset. A subset `{n | n.Prime}` is a predicate on `ℕ`, a term of type `Set ℕ`, and its elements are natural numbers. The subtype is a new type, and its elements are pairs. Mathlib uses both, and turns a set into a type when needed: for `S : Set α`, the type `↥S` is `{x : α // x ∈ S}`.

Some types of Mathlib are subtypes. The positive natural numbers are one:

```lean
#print PNat
```

```text
def PNat : Type :=
{ n // 0 < n }
```

A function on a subtype must give a proof with its value. The sum of two even numbers is even, and the proof goes into the result:

```lean
def F4.addEven (m n : {k : ℕ // Even k}) : {k : ℕ // Even k} :=
  ⟨m.val + n.val, m.property.add n.property⟩
#eval (F4.addEven ⟨4, by decide⟩ ⟨6, by decide⟩).val
```

```text
10
```

## Bundled and unbundled

A linear map from $V$ to $W$ is a function with two properties. Mathlib can state this in two ways. In the unbundled form, the map is a function `f : V → W`, and a separate hypothesis `hf : IsLinearMap ℝ f` holds the two properties. In the bundled form, the map is one value of the structure `V →ₗ[ℝ] W`, which holds the function and the two proofs.

::: definition def:cls-bundled (Bundled and unbundled) {lean="none: a design of definitions, not a declaration"}
A notion is **bundled** when one structure holds the data and the proofs of its properties, and unbundled when the data is a plain value and the properties are separate hypotheses.
:::

```lean
#print LinearMap
```

```text
structure LinearMap.{u_14, u_15, u_16, u_17} {R : Type u_14} {S : Type u_15} [Semiring R] [Semiring S] (σ : R →+* S)
  (M : Type u_16) (M₂ : Type u_17) [AddCommMonoid M] [AddCommMonoid M₂] [Module R M] [Module S M₂] :
  Type (max u_16 u_17)
number of parameters: 11
parents:
  LinearMap.toAddHom : M →ₙ+ M₂
  LinearMap.toMulActionHom : M →ₑ[⇑σ] M₂
fields:
  AddHom.toFun : M → M₂
  AddHom.map_add' : ∀ (x y : M), self.toFun (x + y) = self.toFun x + self.toFun y
  MulActionHom.map_smul' : ∀ (m : R) (x : M), self.toFun (m • x) = σ m • self.toFun x
constructor:
  LinearMap.mk.{u_14, u_15, u_16, u_17} {R : Type u_14} {S : Type u_15} [Semiring R] [Semiring S] {σ : R →+* S}
    {M : Type u_16} {M₂ : Type u_17} [AddCommMonoid M] [AddCommMonoid M₂] [Module R M] [Module S M₂]
    (toAddHom : M →ₙ+ M₂) (map_smul' : ∀ (m : R) (x : M), toAddHom.toFun (m • x) = σ m • toAddHom.toFun x) : M →ₛₗ[σ] M₂
field notation resolution order:
  LinearMap, AddHom, MulActionHom
```

The structure is more general than A1 needs. It has a ring map `σ` from the scalars of `M` to the scalars of `M₂`, and `V →ₗ[ℝ] W` is the case where `σ` is the identity of `ℝ`. The three fields are what A1 asks of a linear map: a function, and the two rules. @fig:cls-bundled puts the two forms side by side.

::: figure fig:cls-bundled {fig=f4-cls-bundled width=0.95}
A linear map in two forms. Unbundled, a function and a hypothesis about it are two separate values. Bundled, one value of `V →ₗ[ℝ] W` holds the function and the two proofs, and Lean coerces it to a function when you apply it.
:::

Mathlib bundles the maps that it composes often: linear maps, ring maps, continuous maps and the isomorphisms between them. Then `f.comp g` and `f + g` are again bundled maps, with the proofs made once in the library. A lemma that takes `f : V →ₗ[ℝ] W` needs one argument where the unbundled form needs two. The cost is that each new kind of map needs a new structure, and lemmas must move between them. Properties that are not about composing, such as `Continuous f` or `Injective f`, stay unbundled. @exr:cls-bundled compares the two forms on a sum of linear maps.

::: check chk:cls-subtypes
1. What are the type of `F4.seven` and the type of `F4.seven.val`?
2. Is `{n : ℕ // n.Prime}` a term of `Set ℕ`? What is the difference from `{n : ℕ | n.Prime}`?
3. Why can `F4.addEven` not return only `m.val + n.val`?
:::
