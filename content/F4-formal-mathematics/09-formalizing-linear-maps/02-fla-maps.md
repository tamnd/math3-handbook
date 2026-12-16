---
title: Linear maps
---

A1 defines a linear map in @def:linear-map: a map $T \colon V \to W$ with $T(\mathbf{u} + \mathbf{v}) = T\mathbf{u} + T\mathbf{v}$ and $T(c\mathbf{v}) = cT\mathbf{v}$. Mathlib has linear maps, but we first build our own, as Chapter 4 built structures. This shows the design choices that the library made for us. Then we prove that our maps and the maps of Mathlib are the same.

## An own structure

A linear map is a function together with two proofs. A structure holds the three parts.

::: definition def:fla-linmap (Linear map, own version) {lean="none: the structure LinMap of this chapter, below"}
For a field `K` and vector spaces `V` and `W` over `K`, a term of `LinMap K V W` holds a function `toFun : V → W` and proofs of the two laws `map_add` and `map_smul`. It formalizes @def:linear-map.
:::

```lean
variable {K V W U : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W] [AddCommGroup U] [Module K U]

namespace F4

structure LinMap (K V W : Type*) [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] where
  toFun : V → W
  map_add : ∀ u v, toFun (u + v) = toFun u + toFun v
  map_smul : ∀ (c : K) (v : V), toFun (c • v) = c • toFun v

namespace LinMap

instance : CoeFun (LinMap K V W) (fun _ => V → W) := ⟨LinMap.toFun⟩
```

The instance of `CoeFun` lets us write `T v` for `T.toFun v`, as Section 4.6 explained. The field `K` is an explicit argument of `LinMap`, since Lean cannot find it from `V` and `W`: the same group `V` can be a vector space over several fields.

Two linear maps with the same values are equal. The proofs are part of the structure, but two proofs of one proposition are equal by proof irrelevance, so only the functions count. The attribute `@[ext]` makes this lemma available to the tactic `ext`.

```lean
@[ext] theorem ext {S T : LinMap K V W} (h : ∀ v, S v = T v) : S = T := by
  cases S
  cases T
  congr
  funext v
  exact h v
```

After `cases`, the goal is an equation of two structures built with `LinMap.mk`. The tactic `congr` reduces it to the equation of the functions, and it closes the equations of the proofs by itself.

## Identity, composition and the first rules

The identity is linear, and so is a composition. This is @prop:composition-linear of A1. In Lean the proof is a definition: we build the composed map, and the two proofs in it are the proof of A1.

```lean
def id : LinMap K V V where
  toFun v := v
  map_add _ _ := rfl
  map_smul _ _ := rfl

def comp (S : LinMap K W U) (T : LinMap K V W) : LinMap K V U where
  toFun v := S (T v)
  map_add u v := by rw [T.map_add, S.map_add]
  map_smul c v := by rw [T.map_smul, S.map_smul]
```

The first part of @prop:linear-map-rules says that $T\mathbf{0} = \mathbf{0}$ and $T(-\mathbf{v}) = -T\mathbf{v}$. A1 proves both from the law for scalars, with $c = 0$ and $c = -1$. The Lean proofs do the same.

```lean
theorem map_zero (T : LinMap K V W) : T 0 = 0 := by
  have h := T.map_smul 0 0
  rwa [zero_smul, zero_smul] at h

theorem map_neg (T : LinMap K V W) (v : V) : T (-v) = -T v := by
  have h := T.map_smul (-1) v
  rwa [neg_one_smul, neg_one_smul] at h

theorem map_sub (T : LinMap K V W) (u v : V) : T (u - v) = T u - T v := by
  rw [sub_eq_add_neg, T.map_add, T.map_neg, ← sub_eq_add_neg]
```

In `map_zero`, the hypothesis `h` is `T (0 • 0) = 0 • T 0`. The first `zero_smul` turns `0 • 0` into `0` on the left, and the second turns `0 • T 0` into `0` on the right. Then `h` is the goal, and `rwa` closes it. The rule for linear combinations, the last part of @prop:linear-map-rules, is @exr:fla-linear-map-rules.

## The linear maps of Mathlib

Mathlib writes the type of linear maps as `V →ₗ[K] W`. It is a structure too, with the same three parts. The command `#print LinearMap` lists its fields; here they are, as Lean prints them.

```text
fields:
  AddHom.toFun : M → M₂
  AddHom.map_add' : ∀ (x y : M), self.toFun (x + y) = self.toFun x + self.toFun y
  MulActionHom.map_smul' : ∀ (m : R) (x : M), self.toFun (m • x) = σ m • self.toFun x
```

Two differences from `LinMap` show the design of a large library. First, `LinearMap` extends smaller structures: `AddHom` for maps that keep sums, and `MulActionHom` for maps that keep a scalar action. Lemmas proved once for these smaller structures then hold for linear maps. Second, the law for scalars has a ring map `σ`: it says $T(m\mathbf{x}) = \sigma(m)\,T\mathbf{x}$. Such maps are called semilinear, and complex conjugation is the main example. The notation `V →ₗ[K] W` is the case where `σ` is the identity of `K`, so `σ m` is `m`.

## The two are the same

The maps of the two kinds correspond. In one direction we put the fields of a `LinMap` into a `LinearMap`. In the other direction we take them out. Since `σ m` reduces to `m` by computation, the proof `T.map_smul` fits the field `map_smul'` without change.

```lean
def toLinearMap (T : LinMap K V W) : V →ₗ[K] W where
  toFun := T
  map_add' := T.map_add
  map_smul' := T.map_smul

def ofLinearMap (T : V →ₗ[K] W) : LinMap K V W where
  toFun := T
  map_add := T.map_add
  map_smul := T.map_smul

def equivLinearMap : LinMap K V W ≃ (V →ₗ[K] W) where
  toFun := toLinearMap
  invFun := ofLinearMap
  left_inv _ := rfl
  right_inv _ := rfl
```

The two proofs `rfl` say that a round trip gives back the same structure, by computation. @fig:fla-two-definitions shows the two structures and the `Equiv` between them. The `Equiv` also keeps the operations. The composition of `LinMap` goes to the composition `∘ₗ` of Mathlib, and again the proof is `rfl`.

::: figure fig:fla-two-definitions {fig=f4-fla-two-definitions width=1.0}
Left: the structure `LinMap K V W` of this section, with its three fields. Right: the structure `V →ₗ[K] W` of Mathlib, with the same three fields, of which two come from the parent structures `AddHom` and `MulActionHom`. The arrows `toLinearMap` and `ofLinearMap` move the fields across, and they form the `Equiv` named `equivLinearMap`.
:::

```lean
example (S : LinMap K W U) (T : LinMap K V W) :
    (S.comp T).toLinearMap = S.toLinearMap ∘ₗ T.toLinearMap := rfl

end LinMap

end F4
```

## Which one to use

From now on, the file works with `V →ₗ[K] W`. The `Equiv` shows that nothing is lost: each statement about `LinMap` can move to `→ₗ[K]` and back. In return, Mathlib gives each `T : V →ₗ[K] W` the lemmas `map_zero`, `map_neg`, `map_sub`, `map_sum` and many more, and the tactic `simp` knows them. This is the usual path of a formalization. Build a notion once by hand to see what it needs, prove that it matches the library, and then use the library.

::: check chk:fla-maps
1. Why does the type `LinMap K V W` name the field `K`? Give a group that is a vector space over two different fields.
2. In `ext`, why is no hypothesis about the fields `map_add` and `map_smul` needed?
3. What is `σ` in `V →ₗ[K] W`, and what does `σ m` reduce to?
:::
