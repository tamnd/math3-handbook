---
title: Solutions
---

## Answers to the checks

::: answer chk:fla-plan
1. The checker finds a proof that does not prove its statement. It cannot find a definition that differs from the book, or a statement that says something other than the book, since it does not know what the book means.
2. Two arrows: one from @cor:injective-iff-surjective to @thm:rank-nullity-maps, and one from it to @prop:kernel-injective.
3. The theorem counts the dimension of `V`, of the kernel and of the image. The kernel is a subspace of `V`, and the image is the image of `V`, so both have finite dimension when `V` has. The space `W` plays no part, and it can have infinite dimension, as A1 notes after the theorem.
:::

::: answer chk:fla-maps
1. The function `toFun : V → W` does not mention `K`; only the law `map_smul` does. The same group can be a vector space over several fields. For example, `ℂ` is a vector space over `ℂ` and over `ℝ`. A map can be linear over `ℝ` but not over `ℂ`, as complex conjugation is.
2. The fields `map_add` and `map_smul` are proofs. Two proofs of the same proposition are equal by proof irrelevance, so `congr` closes these equations without help.
3. `σ` is a ring map from the scalars of `V` to the scalars of `W`. In `V →ₗ[K] W` it is `RingHom.id K`, and `σ m` reduces to `m`.
:::

::: answer chk:fla-kernel-image
1. `LinearMap.ker T` is defined with the carrier `{v | T v = 0}`, the same set as `kernel T`, so the two structures agree by computation. `LinearMap.range T` is built as the image of `⊤` under `T`, whose carrier is the set `{w | ∃ v, v ∈ ⊤ ∧ T v = w}`. It has the same members as `image T`, but it is a different term, so the proof compares members.
2. The vector `![1, 0, 0]`. Each vector $(x, y, z)$ with $x + y = 1$ works, for example `![0, 1, 7]`.
3. The lemma `map_sub` of Mathlib. It replaces `LinMap.map_sub` of Section 9.2.
:::

::: answer chk:fla-matrices
1. It prints `![3, 7]`. The vector `![1, 1]` is $\mathbf{e}_0 + \mathbf{e}_1$, and the product with a unit vector is a column, so the result is the sum of the two columns $(1, 3)$ and $(2, 4)$.
2. A plain `rw [hx]` replaces each `x` in the goal, also the `x` in `matrixOf T *ᵥ x` on the right side. Then the right side becomes a long sum too, and the last `simp` does not see the coordinates of `matrixOf T *ᵥ x`. `conv_lhs` limits the rewrite to the left side.
3. The uniqueness part of `matrix_of_map`. It reduces the claim to the values of the map on vectors, and `Matrix.mulVec_mulVec` does the rest.
:::

::: answer chk:fla-dimension
1. It is `0`. The space `ℕ → ℝ` has infinite dimension, and `finrank` gives the junk value `0` for such a space.
2. Each line through $\mathbf{0}$ that does not lie in the plane $x + y = 0$, for example the line through $(0, 1, 0)$ or through $(1, 1, 1)$.
3. Each field is a division ring. Mathlib has an instance that gives a `DivisionRing K` from a `Field K`, and instance search finds it when a lemma asks for a division ring.
:::

::: answer chk:fla-rank-nullity
1. The step `hspan : C.map T = LinearMap.range T`.
2. The order `≤` on subspaces is inclusion, so the goal unfolds to `∀ w, w ∈ LinearMap.range T → w ∈ C.map T`. The tactic `rintro` introduces `w` and a proof of `∃ v, T v = w`, and the pattern `⟨v, rfl⟩` takes the proof apart and replaces `w` by `T v`.
3. It knows the equations `hdim` and `hCdim`, in which `finrank K C` is one more unknown number. The goal follows from the two equations by linear arithmetic, which `omega` does.
:::

::: answer chk:fla-corollaries
1. The type `V ≃ₗ[K] W` is data: its terms are linear equivalences. A statement must be a proposition, and `Nonempty (V ≃ₗ[K] W)` is the proposition that the type has a term.
2. `Module.finBasis K W` is indexed by `Fin (finrank K W)`, and `Module.Basis.constr` needs the vectors of `W` indexed by the same type as the basis of `V`, which is `Fin (finrank K V)`. These two types are equal only by the hypothesis `hd`, not by computation, so the proof asks Mathlib for a basis of `W` with the right index type.
3. The part of Section 9.3, with 67 lines for about 1300 words of A1. It builds by hand what Mathlib gives: the kernel and the image as sets, the proof that they are subspaces, and the same sets again as subspaces of Mathlib. A1 needs only a few lines for these definitions and the proof.
:::

## Solutions

::: solution exr:fla-state-five
The Lean code of all solutions forms one file. It starts with the common variables and with the definition `LinMap` of Section 9.2 and its coercion.

```lean
open Module Matrix

variable {K V W U : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W] [AddCommGroup U] [Module K U]

namespace F4.Sol

structure LinMap (K V W : Type*) [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] where
  toFun : V → W
  map_add : ∀ u v, toFun (u + v) = toFun u + toFun v
  map_smul : ∀ (c : K) (v : V), toFun (c • v) = c • toFun v

instance : CoeFun (LinMap K V W) (fun _ => V → W) := ⟨LinMap.toFun⟩
```

Each statement is a definition of type `Prop`. Lean checks its types and names, and `#check` shows that it is a proposition.

```lean
section
variable (K V W)

def FibersStatement : Prop :=
  ∀ (T : V →ₗ[K] W) (v₀ v : V) (w : W), T v₀ = w → (T v = w ↔ v - v₀ ∈ LinearMap.ker T)

def DimensionBoundStatement : Prop :=
  FiniteDimensional K V → FiniteDimensional K W →
    ∀ T : V →ₗ[K] W, Function.Injective T → finrank K V ≤ finrank K W

def MapFromBasisStatement : Prop :=
  ∀ (n : ℕ) (b : Module.Basis (Fin n) K V) (w : Fin n → W),
    ∃! T : V →ₗ[K] W, ∀ i, T (b i) = w i

def InverseLinearStatement : Prop :=
  ∀ T : V →ₗ[K] W, Function.Bijective T →
    ∃ S : W →ₗ[K] V, (∀ w, T (S w) = w) ∧ ∀ v, S (T v) = v

def SimilarTraceStatement : Prop :=
  ∀ (n : ℕ) (A P : Matrix (Fin n) (Fin n) K), IsUnit P → (P⁻¹ * A * P).trace = A.trace

end

#check FibersStatement
```

```text
F4.Sol.FibersStatement.{u_1, u_2, u_3} (K : Type u_1) (V : Type u_2) (W : Type u_3) [Field K] [AddCommGroup V]
  [Module K V] [AddCommGroup W] [Module K W] : Prop
```

In (b) the hypotheses of finite dimension appear as premises of an implication, since a definition of type `Prop` cannot take instance arguments after `:=`. Another way is to put them in the `variable` line.
:::

::: solution exr:fla-read-statement
It tries to formalize the second half of @cor:injective-iff-surjective, the case of an operator. It lacks the hypothesis `[FiniteDimensional K V]`. On the space `ℕ → K` of all sequences, the right shift `fun f n => if n = 0 then 0 else f (n - 1)` is linear and injective. It is not surjective, since each value has the entry `0` at `n = 0`. A1 gives this example after the corollary.
:::

::: solution exr:fla-eval-matrix
```lean
#eval !![1, 2; 3, 4] *ᵥ ![2, -1]
#eval (!![1, 2; 3, 4] * !![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℚ)
#eval (Matrix.mulVecLin !![1, 2; 3, 4] : (Fin 2 → ℚ) →ₗ[ℚ] (Fin 2 → ℚ)) ![2, 5]
```

```text
![0, 2]
!![2, 1; 4, 3]
![12, 26]
```

The first is $2$ times the first column minus the second column. The product with the matrix that swaps two coordinates swaps the two columns. The last is $2 (1, 3) + 5 (2, 4)$.
:::

::: solution exr:fla-ker-member
```lean
example : ![2, 1, -1] ∈ LinearMap.ker (Matrix.mulVecLin !![(1 : ℚ), -1, 1; 0, 1, 1]) := by
  rw [LinearMap.mem_ker]
  ext i
  fin_cases i <;> norm_num

example : ![1, 0] ∈ LinearMap.range (Matrix.mulVecLin !![(1 : ℚ), -1, 1; 0, 1, 1]) :=
  ⟨![1, 0, 0], by
    ext i
    fin_cases i <;> simp⟩
```

The vector `![1, 0]` is the first column, so `![1, 0, 0]` is sent to it.
:::

::: solution exr:fla-linear-map-rules
```lean
theorem LinMap.map_zero (T : LinMap K V W) : T 0 = 0 := by
  have h := T.map_smul 0 0
  rwa [zero_smul, zero_smul] at h

theorem LinMap.map_finsum (T : LinMap K V W) {ι : Type*} (s : Finset ι) (f : ι → V) :
    T (∑ i ∈ s, f i) = ∑ i ∈ s, T (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using T.map_zero
  | insert a s ha ih => rw [Finset.sum_insert ha, Finset.sum_insert ha, T.map_add, ih]

theorem LinMap.map_combination (T : LinMap K V W) {n : ℕ} (c : Fin n → K) (v : Fin n → V) :
    T (∑ i, c i • v i) = ∑ i, c i • T (v i) := by
  rw [T.map_finsum]
  simp only [T.map_smul]
```

The induction on finsets has two cases. For the empty finset both sides are `T 0` and `0`. For `insert a s` with `a ∉ s`, both sums split off the term at `a`, and `map_add` with the hypothesis of induction does the rest.
:::

::: solution exr:fla-projection-kernel
```lean
def proj : LinMap K (K × K) (K × K) where
  toFun p := (p.1, 0)
  map_add p q := by simp
  map_smul c p := by simp

example : {p | proj (K := K) p = 0} = {p | p.1 = 0} := by
  ext p
  show (p.1, (0 : K)) = 0 ↔ p.1 = 0
  simp [Prod.ext_iff]

example : {w | ∃ p, proj (K := K) p = w} = {p | p.2 = 0} := by
  ext w
  constructor
  · rintro ⟨p, rfl⟩
    exact rfl
  · intro hw
    have hw' : w.2 = 0 := hw
    exact ⟨w, Prod.ext rfl hw'.symm⟩
```

The argument `(K := K)` names the field, which Lean cannot find from the set by itself.
:::

::: solution exr:fla-rotation
```lean
def ofMatrix {m n : ℕ} (A : Matrix (Fin m) (Fin n) K) : LinMap K (Fin n → K) (Fin m → K) where
  toFun x := A *ᵥ x
  map_add x y := Matrix.mulVec_add A x y
  map_smul c x := Matrix.mulVec_smul A c x

noncomputable def rot (θ : ℝ) : LinMap ℝ (Fin 2 → ℝ) (Fin 2 → ℝ) :=
  ofMatrix !![Real.cos θ, -Real.sin θ; Real.sin θ, Real.cos θ]

example (θ : ℝ) : rot θ ![1, 0] = ![Real.cos θ, Real.sin θ] := by
  ext i
  fin_cases i <;> simp [rot, ofMatrix]

example (θ φ : ℝ) (x : Fin 2 → ℝ) : rot θ (rot φ x) = rot (θ + φ) x := by
  ext i
  fin_cases i <;> simp [rot, ofMatrix, Real.cos_add, Real.sin_add] <;> ring
```

After `simp` with the addition formulas, each coordinate is an equation of polynomials in $\cos\theta$, $\sin\theta$, $\cos\varphi$, $\sin\varphi$ and the coordinates of $\mathbf{x}$, and `ring` proves it.
:::

::: solution exr:fla-zero-map
```lean
def zeroMap : LinMap K V W where
  toFun _ := 0
  map_add _ _ := by simp
  map_smul _ _ := by simp

example : {v | (zeroMap : LinMap K V W) v = 0} = Set.univ := by
  ext v
  simp only [Set.mem_univ, iff_true]
  exact rfl

example : {w | ∃ v, (zeroMap : LinMap K V W) v = w} = {0} := by
  ext w
  simp only [Set.mem_singleton_iff]
  constructor
  · rintro ⟨v, rfl⟩
    exact rfl
  · rintro rfl
    exact ⟨0, rfl⟩
```

Part 4 of @ex:kernel-image states both facts. The image is the zero subspace, so the rank is $0$, and the kernel is all of $V$, so the nullity is $\dim V$. The rank-nullity theorem becomes $\dim V = \dim V + 0$.
:::

::: solution exr:fla-equiv-id
```lean
def LinMap.id : LinMap K V V where
  toFun v := v
  map_add _ _ := rfl
  map_smul _ _ := rfl

def LinMap.comp (S : LinMap K W U) (T : LinMap K V W) : LinMap K V U where
  toFun v := S (T v)
  map_add u v := by rw [T.map_add, S.map_add]
  map_smul c v := by rw [T.map_smul, S.map_smul]

def LinMap.toLinearMap (T : LinMap K V W) : V →ₗ[K] W where
  toFun := T
  map_add' := T.map_add
  map_smul' := T.map_smul

def LinMap.ofLinearMap (T : V →ₗ[K] W) : LinMap K V W where
  toFun := T
  map_add := T.map_add
  map_smul := T.map_smul

example : (LinMap.id : LinMap K V V).toLinearMap = LinearMap.id := rfl

example (S : W →ₗ[K] U) (T : V →ₗ[K] W) :
    LinMap.ofLinearMap (S ∘ₗ T) = (LinMap.ofLinearMap S).comp (LinMap.ofLinearMap T) := rfl
```

Both sides are structures built from the same function, `fun v => v` or `fun v => S (T v)`, and from proofs. The functions agree by unfolding the definitions, and the proofs agree by proof irrelevance, which the kernel uses in its check of definitional equality.
:::

::: solution exr:fla-dimension-bounds
```lean
theorem rank_nullity [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  have h1 := Submodule.finrank_quotient_add_finrank (LinearMap.ker T)
  have h2 := LinearEquiv.finrank_eq (LinearMap.quotKerEquivRange T)
  omega

theorem le_of_injective [FiniteDimensional K V] [FiniteDimensional K W] (T : V →ₗ[K] W)
    (h : Function.Injective T) : finrank K V ≤ finrank K W := by
  have h1 := rank_nullity T
  have h2 := Submodule.finrank_le (LinearMap.range T)
  rw [LinearMap.ker_eq_bot.mpr h, finrank_bot] at h1
  omega

theorem le_of_surjective [FiniteDimensional K V] (T : V →ₗ[K] W)
    (h : Function.Surjective T) : finrank K W ≤ finrank K V := by
  have h1 := rank_nullity T
  rw [LinearMap.range_eq_top.mpr h, finrank_top] at h1
  omega
```

For an injective map the kernel is `⊥`, of dimension $0$, so $\dim V = \dim \operatorname{im} T \le \dim W$. For a surjective map the image is `⊤`, of dimension $\dim W$, so $\dim V = \dim \ker T + \dim W$. The second half needs no finite dimension of `W`: it follows from the equation.
:::

::: solution exr:fla-map-from-basis
```lean
theorem map_from_basis {n : ℕ} (b : Module.Basis (Fin n) K V) (w : Fin n → W) :
    ∃! T : V →ₗ[K] W, ∀ i, T (b i) = w i := by
  refine ⟨b.constr K w, fun i => b.constr_basis K w i, ?_⟩
  intro S hS
  apply b.ext
  intro i
  rw [hS, b.constr_basis]
```

`b.constr K w` is the map of A1: it sends $\sum c_i \mathbf{b}_i$ to $\sum c_i \mathbf{w}_i$. For uniqueness, `Module.Basis.ext` says that two linear maps that agree on a basis are equal.
:::

::: solution exr:fla-matrix-rank-nullity
`#print Matrix.rank` shows that `A.rank` is `finrank R ↥A.mulVecLin.range`, the dimension of the column space.

```lean
theorem matrix_rank_nullity {m n : ℕ} (A : Matrix (Fin m) (Fin n) K) :
    A.rank + finrank K (LinearMap.ker A.mulVecLin) = n := by
  rw [Matrix.rank, LinearMap.finrank_range_add_finrank_ker, Module.finrank_fin_fun]
```

This is the count of A1, Chapter 2 for a system $A\mathbf{x} = \mathbf{0}$ with $n$ unknowns. The rank plus the number of free variables is $n$, and the free variables give a basis of the null space.
:::

::: solution exr:fla-nonzero-kernel
```lean
theorem exists_ne_zero_of_lt [FiniteDimensional K V] [FiniteDimensional K W]
    (T : V →ₗ[K] W) (h : finrank K W < finrank K V) : ∃ v, v ≠ 0 ∧ T v = 0 := by
  have h1 := rank_nullity T
  have h2 := Submodule.finrank_le (LinearMap.range T)
  have h3 : LinearMap.ker T ≠ ⊥ := by
    intro hk
    rw [hk, finrank_bot] at h1
    omega
  obtain ⟨v, hv, hne⟩ := Submodule.exists_mem_ne_zero_of_ne_bot h3
  exact ⟨v, hne, hv⟩
```

For a matrix with $m$ rows and $n > m$ columns, take `T = A.mulVecLin` from `Kⁿ` to `Kᵐ`. Then the system $A\mathbf{x} = \mathbf{0}$ has a solution $\mathbf{x} \neq \mathbf{0}$.
:::

::: solution exr:fla-inverse-linear
```lean
noncomputable def LinMap.inverse (T : LinMap K V W) (h : Function.Bijective T) :
    LinMap K W V where
  toFun := Function.surjInv h.2
  map_add u w := by
    apply h.1
    rw [T.map_add]
    simp only [Function.surjInv_eq h.2]
  map_smul c w := by
    apply h.1
    rw [T.map_smul]
    simp only [Function.surjInv_eq h.2]
```

`Function.surjInv h.2` picks for each `w` a vector that `T` sends to `w`, with the axiom of choice, so the definition is `noncomputable`. To prove an equation of vectors of `V`, `apply h.1` asks for the same equation after `T`. There both sides become `u + w`, by `map_add` and the property `Function.surjInv_eq` of the chosen vectors. This is the proof of A1.
:::

::: solution exr:fla-change-of-basis
```lean
theorem change_of_basis {n : ℕ} (b b' : Module.Basis (Fin n) K V) (T : V →ₗ[K] V) :
    LinearMap.toMatrix b' b' T =
      (b.toMatrix b')⁻¹ * LinearMap.toMatrix b b T * b.toMatrix b' := by
  have hinv : (b.toMatrix b')⁻¹ = b'.toMatrix b :=
    Matrix.inv_eq_left_inv (b'.toMatrix_mul_toMatrix_flip b)
  rw [hinv, basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix]
```

The matrix `b.toMatrix b'` has as column `j` the coordinates of `b' j` in `b`, which is the matrix $P$ of A1. Its inverse is the matrix the other way, `b'.toMatrix b`, since the product of the two is the identity by `Module.Basis.toMatrix_mul_toMatrix_flip`. The lemma `basis_toMatrix_mul_linearMap_toMatrix_mul_basis_toMatrix` is the change of basis for a map between two spaces with two bases each, and our case is the one where all four bases live in `V`. The search `rw?` or Loogle with `LinearMap.toMatrix, Module.Basis.toMatrix` finds it.
:::

::: solution exr:fla-section-six
In A1 an isomorphism is a bijective linear map. In Lean we state it as a predicate, and the inverse comes from `LinearEquiv.ofBijective`, which packs the map with its inverse.

```lean
def IsIsomorphism (T : V →ₗ[K] W) : Prop := Function.Bijective T

noncomputable def inverseOf (T : V →ₗ[K] W) (h : IsIsomorphism T) : W →ₗ[K] V :=
  (LinearEquiv.ofBijective T h).symm.toLinearMap

example (T : V →ₗ[K] W) (h : IsIsomorphism T) (w : W) : T (inverseOf T h w) = w :=
  (LinearEquiv.ofBijective T h).apply_symm_apply w

theorem isomorphic_iff_finrank [FiniteDimensional K V] [FiniteDimensional K W] :
    Nonempty (V ≃ₗ[K] W) ↔ finrank K V = finrank K W :=
  FiniteDimensional.nonempty_linearEquiv_iff_finrank_eq

theorem invertible_matrix {n : ℕ} (A : Matrix (Fin n) (Fin n) K) :
    (Function.Injective A.mulVecLin ↔ Function.Surjective A.mulVecLin) ∧
      (Function.Injective A.mulVec ↔ IsUnit A) ∧ (IsUnit A ↔ IsUnit A.det) :=
  ⟨LinearMap.injective_iff_surjective_of_finrank_eq_finrank rfl,
    Matrix.mulVec_injective_iff_isUnit, Matrix.isUnit_iff_isUnit_det A⟩

end F4.Sol
```

Section 9.7 proves @thm:isomorphic-iff-dimension by hand. Mathlib has it as `FiniteDimensional.nonempty_linearEquiv_iff_finrank_eq`, for free modules of finite rank over rings with the strong rank condition. The part of @thm:invertible-matrix about injective and surjective maps is `LinearMap.injective_iff_surjective_of_finrank_eq_finrank`, for division rings, and the proof `rfl` gives the equal dimensions, since both sides are `finrank K (Fin n → K)`. Mathlib states invertibility of a matrix as `IsUnit A`. The other statements of the theorem of A1 come from `Matrix.mulVec_injective_iff_isUnit` and `Matrix.isUnit_iff_isUnit_det`, and the determinant comes only in A1, Chapter 7. Mathlib states most of these facts for commutative rings, not only for fields, and with any finite type of indices in place of `Fin n`.
:::
