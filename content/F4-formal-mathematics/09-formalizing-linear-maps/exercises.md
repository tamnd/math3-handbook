---
title: Exercises
---

All exercises use Lean with Mathlib, at the pin of this book. Where an exercise uses `LinMap`, copy its definition from Section 9.2 into your file.

::: exercise exr:fla-state-five {level=1 lean=true}
Write five formal statements as definitions of type `Prop`, without proofs, and check each with `#check`. (a) @prop:fibers: if $T\mathbf{v}_0 = \mathbf{w}$, then $T\mathbf{v} = \mathbf{w}$ exactly when $\mathbf{v} - \mathbf{v}_0$ is in the kernel. (b) The first half of @cor:dimension-bounds. (c) @prop:map-from-basis, for a basis indexed by `Fin n`. (d) @prop:inverse-linear. (e) @prop:similar-trace, for the trace only. Use `def Name : Prop := ...` with the variables `K`, `V` and `W` explicit.
:::

::: exercise exr:fla-read-statement {level=1 lean=true}
Which statement of A1 does the Lean text below try to formalize? It is false. Which hypothesis is missing? Give a map that shows that it is false without that hypothesis.

```text
theorem claim (T : V →ₗ[K] V) (h : Function.Injective T) : Function.Surjective T
```
:::

::: exercise exr:fla-eval-matrix {level=1 lean=true}
Guess what each line prints. Then run it with `open Matrix` above it, and compare.

```text
#eval !![1, 2; 3, 4] *ᵥ ![2, -1]
#eval (!![1, 2; 3, 4] * !![0, 1; 1, 0] : Matrix (Fin 2) (Fin 2) ℚ)
#eval (Matrix.mulVecLin !![1, 2; 3, 4] : (Fin 2 → ℚ) →ₗ[ℚ] (Fin 2 → ℚ)) ![2, 5]
```
:::

::: exercise exr:fla-ker-member {level=1 lean=true}
Let `M : (Fin 3 → ℚ) →ₗ[ℚ] (Fin 2 → ℚ)` be `Matrix.mulVecLin !![1, -1, 1; 0, 1, 1]`. Prove `![2, 1, -1] ∈ LinearMap.ker M` and `![1, 0] ∈ LinearMap.range M`, as in Section 9.3.
:::

::: exercise exr:fla-linear-map-rules {level=2 lean=true}
Prove the rule for linear combinations of @prop:linear-map-rules for `LinMap`. First prove `T (∑ i ∈ s, f i) = ∑ i ∈ s, T (f i)` for a finset `s`, by induction on `s` with `Finset.induction_on`, using only `map_add` and `map_zero`. Then prove `T (∑ i, c i • v i) = ∑ i, c i • T (v i)` for `c : Fin n → K` and `v : Fin n → V`.
:::

::: exercise exr:fla-projection-kernel {level=2 lean=true}
Define the projection `proj : LinMap K (K × K) (K × K)` with `proj (x, y) = (x, 0)`. Prove that its kernel, in the sense of `{v | proj v = 0}`, is `{p | p.1 = 0}`, and that its image is `{p | p.2 = 0}`.
:::

::: exercise exr:fla-rotation {level=2 lean=true}
Define `ofMatrix A : LinMap K (Fin n → K) (Fin m → K)` for a matrix `A`, with the values `A *ᵥ x`. Then define the rotation `rot θ` of the plane by the matrix with the rows $(\cos\theta, -\sin\theta)$ and $(\sin\theta, \cos\theta)$. Prove that `rot θ` sends `![1, 0]` to `![Real.cos θ, Real.sin θ]`, and that `rot θ (rot φ x) = rot (θ + φ) x`.
:::

::: exercise exr:fla-zero-map {level=2 lean=true}
Define the zero map as a `LinMap K V W`. Prove that its kernel is `Set.univ` and its image is `{0}`. Which example of A1 states these two facts? What do they give in the rank-nullity theorem?
:::

::: exercise exr:fla-equiv-id {level=2 lean=true}
Prove that `toLinearMap` of Section 9.2 sends `LinMap.id` to `LinearMap.id`, and that `ofLinearMap` sends `S ∘ₗ T` to `(ofLinearMap S).comp (ofLinearMap T)`. Explain why `rfl` proves both.
:::

::: exercise exr:fla-dimension-bounds {level=3 lean=true}
Prove both halves of @cor:dimension-bounds from the rank-nullity theorem of Section 9.6, without the lemmas of Mathlib on injective and surjective maps: if `T` is injective, then `finrank K V ≤ finrank K W`; if `T` is surjective, then `finrank K W ≤ finrank K V`.
:::

::: exercise exr:fla-map-from-basis {level=3 lean=true}
Prove @prop:map-from-basis: for a basis `b : Module.Basis (Fin n) K V` and vectors `w : Fin n → W`, there is exactly one `T : V →ₗ[K] W` with `T (b i) = w i` for each `i`. Use `Module.Basis.constr`, `Module.Basis.constr_basis` and `Module.Basis.ext`.
:::

::: exercise exr:fla-matrix-rank-nullity {level=3 lean=true}
For a matrix `A : Matrix (Fin m) (Fin n) K`, prove `A.rank + finrank K (LinearMap.ker A.mulVecLin) = n`. Look up the definition of `Matrix.rank` with `#print` first. Which theorem of A1, Chapter 2 is this?
:::

::: exercise exr:fla-nonzero-kernel {level=3 lean=true}
Prove: if `finrank K W < finrank K V`, then each `T : V →ₗ[K] W` sends some vector `v ≠ 0` to `0`. Use the rank-nullity theorem and `Submodule.exists_mem_ne_zero_of_ne_bot`. What does this say about a homogeneous system with more unknowns than equations?
:::

::: exercise exr:fla-inverse-linear {level=3 lean=true}
Prove @prop:inverse-linear for `LinMap`: for `T : LinMap K V W` and `h : Function.Bijective T`, build `inverse T h : LinMap K W V` with `toFun := Function.surjInv h.2`. Prove both laws by applying the injectivity `h.1`.
:::

::: exercise exr:fla-change-of-basis {level=4 source=axler2024 lean=true}
Formalize @thm:change-of-basis. For two bases `b` and `b'` of `V`, indexed by `Fin n`, and an operator `T : V →ₗ[K] V`, let `A` be the matrix of `T` in `b` and let `P = b.toMatrix b'`. Prove that the matrix of `T` in `b'` is `P⁻¹ A P`. Use `LinearMap.toMatrix` for the matrices of `T`. Find the lemmas that you need with the searches of Chapter 6.
:::

::: exercise exr:fla-section-six {level=4 source=mathlib2020 lean=true}
Formalize A1, Section 6.6 in full: @def:isomorphism, @prop:inverse-linear, @thm:isomorphic-iff-dimension and the part of @thm:invertible-matrix that A1 proves with @cor:injective-iff-surjective. Then find the form of each statement in Mathlib, and compare it with yours: its name, its hypotheses, and its generality.
:::
