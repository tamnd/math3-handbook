---
title: Corollaries and the whole file
---

With the rank-nullity theorem in hand, the corollaries of A1 are short. This section proves two of them, and the theorem that spaces of equal dimension are isomorphic. Then it looks at the whole file: how long it is, where the length goes, and what it would take to tie it to the book.

The section compiles on its own, so it repeats the five-line proof of the rank-nullity theorem from Section 9.6. In the file of the chapter this theorem is already there.

```lean
open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

namespace F4

theorem rank_nullity [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  have h1 := Submodule.finrank_quotient_add_finrank (LinearMap.ker T)
  have h2 := LinearEquiv.finrank_eq (LinearMap.quotKerEquivRange T)
  omega
```

## Injective is surjective

::: corollary cor:fla-injective-iff-surjective (Injective is surjective, formal) {lean="none: the theorem injective_iff_surjective of this chapter, below"}
If `V` and `W` have finite dimension and `finrank K V = finrank K W`, then each `T : V →ₗ[K] W` is injective exactly when it is surjective. It formalizes @cor:injective-iff-surjective.
:::

```lean
theorem injective_iff_surjective [FiniteDimensional K V] [FiniteDimensional K W]
    (T : V →ₗ[K] W) (hd : finrank K V = finrank K W) :
    Function.Injective T ↔ Function.Surjective T := by
  have h := rank_nullity T
  rw [← LinearMap.ker_eq_bot, ← LinearMap.range_eq_top]
  constructor
  · intro hk
    rw [hk, finrank_bot] at h
    exact Submodule.eq_top_of_finrank_eq (by omega)
  · intro hr
    rw [hr, finrank_top] at h
    exact Submodule.finrank_eq_zero.mp (by omega)
```

The first `rw` changes the goal to `LinearMap.ker T = ⊥ ↔ LinearMap.range T = ⊤`, with the lemma of Section 9.3 and its partner for surjective maps. Then the proof of A1 follows. If the kernel is zero, the equation `h` says that the image has the dimension of `V`, which is the dimension of `W`. A subspace with the full dimension is the whole space, by `Submodule.eq_top_of_finrank_eq`. If the image is the whole space, `h` says that the kernel has dimension zero, so it is the zero subspace, by `Submodule.finrank_eq_zero`. In both cases `omega` proves the equation of dimensions that the lemma asks for.

## Isomorphic spaces

A1 calls a bijective linear map an isomorphism. Mathlib packs such a map with its inverse as a linear equivalence `V ≃ₗ[K] W`, as `Equiv` packs a bijection in Section 8.3. The statement that two spaces are isomorphic is `Nonempty (V ≃ₗ[K] W)`: there is at least one linear equivalence.

::: theorem thm:fla-isomorphic-iff-dimension (Isomorphic spaces, formal) {lean="none: the theorem isomorphic_iff_dimension of this chapter, below"}
If `V` and `W` have finite dimension, then `Nonempty (V ≃ₗ[K] W) ↔ finrank K V = finrank K W`. It formalizes @thm:isomorphic-iff-dimension.
:::

```lean
theorem isomorphic_iff_dimension [FiniteDimensional K V] [FiniteDimensional K W] :
    Nonempty (V ≃ₗ[K] W) ↔ finrank K V = finrank K W := by
  constructor
  · rintro ⟨e⟩
    exact e.finrank_eq
  · intro hd
    let b := Module.finBasis K V
    let c := Module.finBasisOfFinrankEq K W hd.symm
    let T : V →ₗ[K] W := b.constr K c
    have hs : Function.Surjective T := by
      rw [← LinearMap.range_eq_top, eq_top_iff, ← c.span_eq, Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      exact ⟨b i, b.constr_basis K c i⟩
    have hi : Function.Injective T := (injective_iff_surjective T hd).mpr hs
    exact ⟨LinearEquiv.ofBijective T ⟨hi, hs⟩⟩

end F4
```

The proof of A1 goes the same way. One direction is the lemma `LinearEquiv.finrank_eq`: an isomorphism keeps the dimension. For the other, A1 takes bases $\mathbf{v}_1, \dots, \mathbf{v}_n$ of $V$ and $\mathbf{w}_1, \dots, \mathbf{w}_n$ of $W$. In Lean, `Module.finBasis K V` is a basis of `V` indexed by `Fin (finrank K V)`, and `Module.finBasisOfFinrankEq` gives a basis of `W` with the same index type, since the dimensions are equal. A1 then takes the linear map with $T\mathbf{v}_i = \mathbf{w}_i$, by @prop:map-from-basis. In Mathlib this map is `b.constr K c`, and `b.constr_basis` says that it sends `b i` to `c i`. Its image contains each `c i`, and the `c i` span `W`, so `T` is surjective. Our corollary of the last part makes it injective, and `LinearEquiv.ofBijective` packs it as an isomorphism.

## The whole file

The parts of Sections 9.2 to 9.7 make one file. @fig:fla-file-size compares the length of each part with the length of the section of A1 that it formalizes. The listings have 244 lines of Lean, without blank lines, and the five sections of A1, Chapter 6 that they formalize have about 8500 words. The longest part compared with its text is Section 9.3, with 67 lines for about 1300 words. It defines the kernel and the image, proves that they are subspaces, and builds them again as subspaces of Mathlib. Section 9.2 is long for the same reason. The matrices of Section 9.4 and the corollaries of this section are short compared with their text, since Mathlib does much of the work. Section 9.5 has no section of A1 next to it, since it takes the dimension theory of A1, Chapter 5 from Mathlib.

::: figure fig:fla-file-size {fig=f4-fla-file-size width=1.0}
Dark bars: the length of each part of the file of this chapter, in lines of Lean. Light bars: the length of the section of A1, Chapter 6 that the part formalizes, in hundreds of words. Section 9.5 formalizes no section of Chapter 6. The parts with own definitions are long compared with their text in A1. The parts that rest on Mathlib are short.
:::

Mathlib does the same work in fewer lines, for more general rings, and over many files: `LinearMap.ker` and `LinearMap.range` live in `Mathlib/Algebra/Module/Submodule/Ker.lean` and `Range.lean`, the matrices in `Mathlib/LinearAlgebra/Matrix/ToLin.lean`, and the rank-nullity theorem in `Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean`. Our file is the reader's own development. It repeats Mathlib on purpose, to show the steps that the library hides. In daily work a formalization uses the library forms directly, as the math3-lean file of A1, Chapter 6 does.

## Tying the file to the book

A formal statement is useful to a reader of the book only if the reader can find it from the statement on paper. The file of this chapter names the label of A1 in each statement block. The library math3-lean goes one step further. Each definition and theorem that states something from the book carries the attribute `@[book "label"]`, for example `@[book "thm:rank-nullity-maps"]`. The program `lake exe bookexport` collects these attributes into the file `book.json`, with the statement, the axioms of the proof, and whether the proof is complete. The build of the book reads this file and puts a Lean mark after each statement that has a tie. The check `checkaxioms` of the library fails when a proof uses `sorry` or an axiom other than the three of Section 3.7. Chapter 11 shows how this works.

To tie our file to the book, we would add the attribute to each theorem, put the file into math3-lean, and let the build check it. Since the file repeats Mathlib on purpose, the ties of A1 stay on the shorter forms of the math3-lean file, which use the Mathlib names. The file of this chapter is for learning. The file of math3-lean is for the book.

::: check chk:fla-corollaries
1. Why is the statement "`V` and `W` are isomorphic" written `Nonempty (V ≃ₗ[K] W)` and not `V ≃ₗ[K] W`?
2. In `isomorphic_iff_dimension`, why does the proof need `Module.finBasisOfFinrankEq` and not `Module.finBasis K W`?
3. Which part of the file was the longest compared with its text in A1, and why?
:::
