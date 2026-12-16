---
title: The rank-nullity theorem
---

This section proves the central theorem of A1, Chapter 6 twice. The first proof follows the proof of A1 step by step. The second proof uses the quotient space of A2, Chapter 2, and has five lines. At the end we compare both with the theorem of Mathlib.

::: theorem thm:fla-rank-nullity (Rank-nullity, formal) {lean="none: the theorem rank_nullity of this chapter, below"}
For a vector space `V` of finite dimension and each `T : V →ₗ[K] W`, `finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T)`. It formalizes @thm:rank-nullity-maps.
:::

## The proof of A1, step by step

The proof of A1 has three parts. It extends a basis $\mathbf{k}_1, \dots, \mathbf{k}_q$ of the kernel to a basis of $V$ by new vectors $\mathbf{v}_1, \dots, \mathbf{v}_r$. It shows that $T\mathbf{v}_1, \dots, T\mathbf{v}_r$ span the image. It shows that they are independent. Then they are a basis of the image, so $\dim \operatorname{im} T = r$ and $\dim V = q + r$.

Section 9.5 replaced the new vectors by the subspace $C$ that they span. The three parts of A1 then become statements about $C$, with no indices.

- The extension: $C$ is a complement of the kernel, and $\dim \ker T + \dim C = \dim V$.
- The images span the image: $T$ maps $C$ onto the image of $T$.
- The images are independent: $T$ is injective on $C$.

The last two parts say that $T$, restricted to $C$, is a bijection of $C$ onto the image. So $C$ and the image have the same dimension, and the theorem follows. @fig:fla-images-basis shows this for the map `T3` of Section 9.3. Here is the proof in Lean, with one `have` for each step.

::: figure fig:fla-images-basis {fig=f4-fla-images-basis width=1.0}
The map `T3` restricted to the complement $C$. Left: $\mathbb{R}^3$ with the kernel, a plane, and the line $C$ through $\mathbf{v}_1 = (1, 0, 0)$. Right: $\mathbb{R}^2$ with the image, the line through $T\mathbf{v}_1 = (1, 2)$. The plane goes to $\mathbf{0}$. The line $C$ goes onto the image, and no two points of $C$ go to the same point. So $\dim C = \dim \operatorname{im} T = 1$, and $3 = 2 + 1$.
:::

```lean
open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

namespace F4

theorem rank_nullity [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  -- extend a basis of the kernel: the new vectors span a complement `C`
  obtain ⟨C, hC⟩ := Submodule.exists_isCompl (LinearMap.ker T)
  have hdim : finrank K (LinearMap.ker T) + finrank K C = finrank K V :=
    Submodule.finrank_add_eq_of_isCompl hC
  -- the images of the new vectors span the image
  have hspan : C.map T = LinearMap.range T := by
    apply le_antisymm
    · exact LinearMap.map_le_range
    · rintro w ⟨v, rfl⟩
      have hv : v ∈ LinearMap.ker T ⊔ C := by
        rw [hC.sup_eq_top]
        exact Submodule.mem_top
      obtain ⟨k, hk, c, hc, rfl⟩ := Submodule.mem_sup.mp hv
      refine ⟨c, hc, ?_⟩
      rw [map_add, LinearMap.mem_ker.mp hk, zero_add]
  -- the images of the new vectors are independent
  have hinj : Function.Injective (T.domRestrict C) := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro c hc
    have h2 : (c : V) ∈ LinearMap.ker T ⊓ C := ⟨hc, c.2⟩
    rw [hC.inf_eq_bot] at h2
    exact Subtype.ext ((Submodule.mem_bot K).mp h2)
  -- so `C` and the image have the same dimension
  have hCdim : finrank K C = finrank K (LinearMap.range T) := by
    rw [← hspan, ← LinearMap.range_domRestrict]
    exact (LinearMap.finrank_range_of_inj hinj).symm
  omega
```

We read the steps against A1.

*The extension.* `Submodule.exists_isCompl` gives `C` and the proof `hC : IsCompl (LinearMap.ker T) C`. The lemma of Section 9.5 turns `hC` into the count `hdim`.

*The images span.* The goal `C.map T = LinearMap.range T` says that the image of `C` under `T` is the image of `T`. One inclusion is the lemma `LinearMap.map_le_range`. For the other, we take a value `T v`. Since the kernel and `C` together span `V`, the lemma `Submodule.mem_sup` writes `v` as `k + c` with `k` in the kernel and `c` in `C`. Then `T v = T k + T c = T c`. This is the computation of A1, where $T\mathbf{v} = \sum a_i T\mathbf{k}_i + \sum b_j T\mathbf{v}_j = \sum b_j T\mathbf{v}_j$.

*The images are independent.* The map `T.domRestrict C` is `T` with its domain cut down to `C`. Section 9.3 showed that a map is injective when its kernel is zero, and `LinearMap.ker_eq_bot'` states the kernel condition with elements. So take `c` in `C` with `T c = 0`. Then `c` lies in the kernel and in `C`, and their meet is `⊥` by `hC`, so `c = 0`. This is the argument of A1: a combination $\sum b_j \mathbf{v}_j$ in the kernel is also a combination of the $\mathbf{k}_i$, and independence forces all $b_j = 0$.

*The count.* An injective map keeps the dimension of its domain, by `LinearMap.finrank_range_of_inj`. The range of `T.domRestrict C` is `C.map T` by `LinearMap.range_domRestrict`, and that is the image of `T` by `hspan`. Last, `omega` combines the two equations `hdim` and `hCdim` of natural numbers.

@fig:fla-proof-outline shows the structure of the proof as a tree. The proof has about twenty lines, about the length of the proof in A1. Each line of A1 became one or two steps in Lean, with one change of view: a subspace in place of a list of vectors.

::: figure fig:fla-proof-outline {fig=f4-fla-proof-outline width=1.0}
The proof of `rank_nullity` as a tree. The root is the goal. Its last step `omega` uses the two counts `hdim` and `hCdim`. The count `hCdim` rests on `hspan` (the images span) and `hinj` (the images are independent). Each node names the lemmas of Mathlib that its step uses. The colours match the three parts of the proof of A1.
:::

The proof uses three axioms of the kernel, as Section 3.7 explained. The axiom `Classical.choice` comes from the complement: Mathlib chooses a basis to build it.

```lean
#print axioms rank_nullity
```

```text
'F4.rank_nullity' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## A proof with a quotient

A2, Chapter 2 builds the quotient space $V/U$ of a space by a subspace, and proves two facts about it. The first is @thm:quo-dimension, the dimension formula $\dim V/U + \dim U = \dim V$. The second is @thm:quo-first-isomorphism, the first isomorphism theorem: $V/\ker T$ is isomorphic to the image of $T$. With these two facts the rank-nullity theorem is a short computation, and @fig:fla-quotient-proof shows its idea.

::: figure fig:fla-quotient-proof {fig=f4-fla-quotient-proof width=1.0}
The proof with a quotient. Left: $V$, cut into the cosets $\mathbf{v} + \ker T$, the planes parallel to the kernel. Middle: the quotient $V \mathbin{/} \ker T$, with one point for each coset. Right: the image of $T$. The quotient map sends each plane to a point, and `LinearMap.quotKerEquivRange T` sends the points of the quotient one to one onto the image.
:::

```lean
theorem rank_nullity' [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  have h1 := Submodule.finrank_quotient_add_finrank (LinearMap.ker T)
  have h2 := LinearEquiv.finrank_eq (LinearMap.quotKerEquivRange T)
  omega

end F4
```

The hypothesis `h1` is the dimension formula for the subspace `LinearMap.ker T`, and `h2` says that isomorphic spaces have the same dimension. Mathlib writes the quotient as `V ⧸ LinearMap.ker T`, with the quotient types of Section 8.6. The tactic `omega` sees the two equations and the goal as linear equations in three unknown natural numbers, and it solves them.

The short proof is not free. It moves the work into the two theorems of A2, and A2 proves the dimension formula by the extension of a basis, as A1 does. The length of a proof depends on the library under it. A formalization chooses its proofs with the library in mind, and the proof of A1 is the right one when the library has bases but no quotients.

## The theorem of Mathlib

Mathlib has the theorem under the name `LinearMap.finrank_range_add_finrank_ker`.

```lean
#check @LinearMap.finrank_range_add_finrank_ker
```

```text
@LinearMap.finrank_range_add_finrank_ker : ∀ {K : Type u_4} {V : Type u_5} [inst : Ring K] [HasRankNullity.{u_5, u_4} K]
  [StrongRankCondition K] [inst_3 : AddCommGroup V] [inst_4 : Module K V] {V₂ : Type u_6} [inst_5 : AddCommGroup V₂]
  [inst_6 : Module K V₂] [Module.Finite K V] (f : V →ₗ[K] V₂), finrank K ↥f.range + finrank K ↥f.ker = finrank K V
```

Three differences stand out. The sum has the other order, rank first, and the equation has the other direction. The hypothesis on the scalars is weaker: a ring with the classes `HasRankNullity` and `StrongRankCondition`, which hold for each field and for some other rings. And the finite dimension is the class `Module.Finite`, which is the same as `FiniteDimensional` for a field. So `omega` or `add_comm` turns the theorem of Mathlib into ours, and the theorem of Mathlib covers more cases. When a statement of a book has a general form in Mathlib, a tie to Mathlib in the style of Chapter 11 points to that form.

::: check chk:fla-rank-nullity
1. In the first proof, which `have` corresponds to the claim of A1 that the vectors $T\mathbf{v}_j$ span the image?
2. Why does `rintro w ⟨v, rfl⟩` work on the goal `LinearMap.range T ≤ C.map T`?
3. What does `omega` know about `finrank K C` in the first proof? Why is that enough?
:::
