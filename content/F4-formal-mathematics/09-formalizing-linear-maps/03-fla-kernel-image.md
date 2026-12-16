---
title: Kernel and image
---

A1 defines the kernel of $T$ as the set of the vectors that $T$ sends to $\mathbf{0}$, and the image as the set of the values of $T$ (@def:kernel and @def:image). Then it proves that both are subspaces, and that $T$ is injective exactly when its kernel is $\{\mathbf{0}\}$. This section does the same in Lean, and compares the result with `LinearMap.ker` and `LinearMap.range` of Mathlib.

## Kernel and image as sets

We follow A1 and define the kernel and the image as sets first. Chapter 8 showed that a set is a predicate, and the notation `{v | ...}` builds it.

::: definition def:fla-kernel (Kernel, formal) {lean="none: the definition kernel of this chapter, below"}
For `T : V →ₗ[K] W`, the set `kernel T : Set V` is `{v | T v = 0}`. It formalizes @def:kernel.
:::

::: definition def:fla-image (Image, formal) {lean="none: the definition image of this chapter, below"}
For `T : V →ₗ[K] W`, the set `image T : Set W` is `{w | ∃ v, T v = w}`. It formalizes @def:image.
:::

```lean
variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

namespace F4

def kernel (T : V →ₗ[K] W) : Set V := {v | T v = 0}

def image (T : V →ₗ[K] W) : Set W := {w | ∃ v, T v = w}
```

## Both are subspaces

A1 shows that a set is a subspace with the subspace test, @thm:subspace-test: it contains $\mathbf{0}$, and it is closed under sums and scalar multiples. We write the three conditions as one predicate `IsSubspace K S`, and state @prop:kernel-image-subspaces with it.

::: theorem thm:fla-kernel-image-subspaces (Kernel and image are subspaces, formal) {lean="none: the theorem kernel_image_subspaces of this chapter, below"}
For each `T : V →ₗ[K] W`, both `IsSubspace K (kernel T)` and `IsSubspace K (image T)` hold. It formalizes @prop:kernel-image-subspaces.
:::

```lean
variable (K) in
def IsSubspace {X : Type*} [AddCommGroup X] [Module K X] (S : Set X) : Prop :=
  (0 : X) ∈ S ∧ (∀ u v, u ∈ S → v ∈ S → u + v ∈ S) ∧ ∀ (c : K) v, v ∈ S → c • v ∈ S

theorem kernel_image_subspaces (T : V →ₗ[K] W) :
    IsSubspace K (kernel T) ∧ IsSubspace K (image T) := by
  refine ⟨⟨map_zero T, ?_, ?_⟩, ⟨⟨0, map_zero T⟩, ?_, ?_⟩⟩
  · intro u v hu hv
    have hu' : T u = 0 := hu
    have hv' : T v = 0 := hv
    show T (u + v) = 0
    rw [map_add, hu', hv', add_zero]
  · intro c v hv
    have hv' : T v = 0 := hv
    show T (c • v) = 0
    rw [map_smul, hv', smul_zero]
  · rintro _ _ ⟨u, rfl⟩ ⟨v, rfl⟩
    exact ⟨u + v, map_add T u v⟩
  · rintro c _ ⟨v, rfl⟩
    exact ⟨c • v, map_smul T c v⟩
```

The proof has the four cases of A1: sums and multiples, in the kernel and in the image. For the kernel, the lines `have hu' : T u = 0 := hu` unfold the membership by computation, and the tactic `show` does the same for the goal. For the image, the pattern `⟨u, rfl⟩` from Section 8.2 takes apart a membership `∃ u, T u = w`, and it replaces `w` by `T u`.

## From a set to a subspace

The predicate `IsSubspace` is ours. In Mathlib a subspace of `V` is a term of the structure `Submodule K V`: a set `carrier` with the three closure proofs. Our theorem gives exactly these proofs, so the kernel becomes a `Submodule`.

```lean
def kerSub (T : V →ₗ[K] W) : Submodule K V where
  carrier := kernel T
  zero_mem' := (kernel_image_subspaces T).1.1
  add_mem' := (kernel_image_subspaces T).1.2.1 _ _
  smul_mem' := (kernel_image_subspaces T).1.2.2

def rangeSub (T : V →ₗ[K] W) : Submodule K W where
  carrier := image T
  zero_mem' := (kernel_image_subspaces T).2.1
  add_mem' := (kernel_image_subspaces T).2.2.1 _ _
  smul_mem' := (kernel_image_subspaces T).2.2.2

example (T : V →ₗ[K] W) : kerSub T = LinearMap.ker T := rfl

example (T : V →ₗ[K] W) : rangeSub T = LinearMap.range T := by
  ext w
  rfl
```

The first `example` says that our kernel is the kernel of Mathlib, by computation. Two subspaces are equal when their carriers are equal, and both carriers unfold to `{v | T v = 0}`. The second needs `ext` first, since Mathlib builds `LinearMap.range T` as the image of the whole space `⊤` under `T`, which is a different term with the same members. From now on the file uses `LinearMap.ker T` and `LinearMap.range T`, which have many lemmas in Mathlib.

## An example

@fig:fla-kernel-image shows the map $T \colon \mathbb{R}^3 \to \mathbb{R}^2$ with $T(x, y, z) = (x + y,\, 2x + 2y)$. Its kernel is the plane $x + y = 0$, and its image is the line through $(1, 2)$. Lean can check members of both. The map is a matrix times a vector, as Section 9.4 explains, and `fin_cases` checks the equation of vectors one coordinate at a time.

::: figure fig:fla-kernel-image {fig=f4-fla-kernel-image width=1.0}
The map $T(x, y, z) = (x + y, 2x + 2y)$. Left: in $\mathbb{R}^3$, the plane $x + y = 0$ is `LinearMap.ker T`, and the vector $(1, -1, 5)$ lies in it. Right: in $\mathbb{R}^2$, the line through $(1, 2)$ is `LinearMap.range T`. The point $(1, 0, 0)$ on the left goes to the point $(1, 2)$ on the right. The whole plane goes to the origin.
:::

```lean
noncomputable def T3 : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 2 → ℝ) :=
  Matrix.mulVecLin !![1, 1, 0; 2, 2, 0]

example : ![1, -1, 5] ∈ LinearMap.ker T3 := by
  rw [LinearMap.mem_ker]
  ext i
  fin_cases i <;> simp [T3]

example : ![1, 2] ∈ LinearMap.range T3 := ⟨![1, 0, 0], by
  ext i
  fin_cases i <;> simp [T3]⟩
```

The definition is `noncomputable`, since the real numbers of Mathlib do not compute. The proofs do not need computation: `simp` evaluates each coordinate by rewriting.

## Injective maps

The last theorem of this part is @prop:kernel-injective. In Lean, `{0}` is the set with the one element `0`.

::: theorem thm:fla-kernel-injective (Injective exactly when the kernel is zero, formal) {lean="none: the theorem kernel_injective of this chapter, below"}
For each `T : V →ₗ[K] W`, `Function.Injective T ↔ kernel T = {0}`. It formalizes @prop:kernel-injective.
:::

```lean
theorem kernel_injective (T : V →ₗ[K] W) :
    Function.Injective T ↔ kernel T = {0} := by
  constructor
  · intro h
    ext v
    constructor
    · intro hv
      have hv' : T v = T 0 := by rw [map_zero]; exact hv
      exact h hv'
    · intro hv
      rw [Set.mem_singleton_iff] at hv
      rw [hv]
      exact map_zero T
  · intro h u v huv
    have hk : u - v ∈ kernel T := by
      show T (u - v) = 0
      rw [map_sub, huv, sub_self]
    rw [h, Set.mem_singleton_iff] at hk
    exact sub_eq_zero.mp hk

end F4
```

The proof follows A1 line by line. If $T$ is injective and $T\mathbf{v} = \mathbf{0} = T\mathbf{0}$, then $\mathbf{v} = \mathbf{0}$. Conversely, if $T\mathbf{u} = T\mathbf{v}$, then $\mathbf{u} - \mathbf{v}$ lies in the kernel, so it is $\mathbf{0}$. Mathlib has the same theorem in the form `LinearMap.ker_eq_bot : LinearMap.ker f = ⊥ ↔ Function.Injective f`. There the zero subspace is `⊥`, the least element of the lattice of subspaces.

::: check chk:fla-kernel-image
1. Why does `rangeSub T = LinearMap.range T` need `ext`, while `kerSub T = LinearMap.ker T` is `rfl`?
2. Which vector of `ℝ³` does Lean need, in the second `example`, to show that `![1, 2]` is in the image? Give another one that works.
3. In `kernel_injective`, which lemma of Mathlib turns `T (u - v)` into `T u - T v`? Which lemma of Section 9.2 does it replace?
:::
