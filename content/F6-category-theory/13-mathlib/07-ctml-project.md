---
title: A small project
---

This section builds a small piece of category theory in Lean from the start. It takes two finite posets, turns a monotone map into a functor, turns a Galois connection into an adjunction, and checks the triangle identities.

## Two finite posets

The type `Fin n` has the numbers $0, 1, \dots, n - 1$ as elements, ordered by size. By @prop:ctml-preorder-thin, `Fin 4` and `Fin 8` are categories with one morphism `i ⟶ j` for each pair $i \le j$, so they have $10$ and $36$ morphisms. The project uses the map that doubles and the map that halves:
```lean
def dbl (i : Fin 4) : Fin 8 := ⟨2 * i.val, by omega⟩
def half (j : Fin 8) : Fin 4 := ⟨j.val / 2, by omega⟩
```
An element of `Fin n` is a number with a proof that it is less than $n$, and the tactic `omega` proves the bounds $2i < 8$ and $\lfloor j/2 \rfloor < 4$. The division `j.val / 2` of natural numbers rounds down.

## Monotone maps are functors

A functor between preorders sends each morphism `i ⟶ j` to a morphism `f i ⟶ f j`, so it needs `f i ≤ f j` whenever `i ≤ j`. The two axioms of a functor are equations between morphisms of a preorder, and these hold by @prop:ctml-preorder-thin.

::: proposition prop:ctml-functor-monotone (Monotone maps are functors)
Let `α` and `β` be preorders, and let `f : α → β` be monotone. Then `Monotone.functor h : α ⥤ β`, for a proof `h` that `f` is monotone, is a functor with `obj = f` that sends the morphism `i ⟶ j` to the morphism `f i ⟶ f j`.
:::

::: proof
The morphism `i ⟶ j` gives `i ≤ j` by `leOfHom`, so `h` gives `f i ≤ f j`, and `homOfLE` gives the morphism `f i ⟶ f j`. The axioms `map_id` and `map_comp` compare two morphisms `f i ⟶ f k`, and any two of these are equal.
:::

The successor on ℕ is an instance. The lemma `Nat.succ_le_succ` takes $m \le n$ to $m + 1 \le n + 1$, so it proves monotonicity.
```lean
def succF : ℕ ⥤ ℕ := Monotone.functor (f := Nat.succ) (fun _ _ h => Nat.succ_le_succ h)
example : succF.obj 3 = 4 := rfl
```
The maps `dbl` and `half` are monotone too, so they give functors `Fin 4 ⥤ Fin 8` and `Fin 8 ⥤ Fin 4`. A third instance is the floor $\mathbb{Q} \to \mathbb{Z}$, which is monotone.

## Galois connections are adjunctions

In Mathlib, `GaloisConnection l u` says that `l a ≤ b ↔ a ≤ u b` for all `a` and `b`, the condition @eq:adj-galois for the lower adjoint `l` and the upper adjoint `u`. The proofs `gc.monotone_l` and `gc.monotone_u` show that `l` and `u` are monotone, so they are functors by @prop:ctml-functor-monotone.

::: theorem thm:ctml-galois-adjunction (Galois connections are adjunctions)
Let `α` and `β` be preorders, and let `gc : GaloisConnection l u`. Then `gc.adjunction : gc.monotone_l.functor ⊣ gc.monotone_u.functor` is an adjunction.
:::

::: proof
By @prop:ctml-preorder-thin, the type `l a ⟶ b` has one element when `l a ≤ b` and none otherwise, and the type `a ⟶ u b` has one element when `a ≤ u b` and none otherwise. By the Galois connection, the two conditions are equivalent, so there is a bijection between the two types. The naturality equations of `Adjunction.mkOfHomEquiv` compare two morphisms of a preorder with the same source and target, so they hold. Mathlib builds `gc.adjunction` this way.
:::

For `dbl` and `half` the Galois connection says that $2i \le j$ exactly when $i \le \lfloor j/2 \rfloor$. The tactic `omega` proves it once the definitions are unfolded.
```lean
theorem gc : GaloisConnection dbl half := by
  intro i j
  simp only [dbl, half, Fin.le_iff_val_le_val]
  omega

noncomputable def adjDH : gc.monotone_l.functor ⊣ gc.monotone_u.functor := gc.adjunction
```
The lemma `Fin.le_iff_val_le_val` turns `i ≤ j` in `Fin n` into the same inequality of natural numbers. Mathlib marks the definition `gc.adjunction` as noncomputable, so `adjDH` carries the mark too. Two more Galois connections of Mathlib give adjunctions in the same way. The first is `Int.gc_coe_floor`: for a rational number $x$ and an integer $n$, $n \le x$ exactly when $n \le \lfloor x \rfloor$. The second is `Set.image_preimage`: for a map $f$, the image $f(A)$ lies in $B$ exactly when $A$ lies in $f^{-1}(B)$.

## The triangle identities

The unit of `adjDH` at $i$ is the morphism $i \to \lfloor 2i/2 \rfloor = i$, and the counit at $j$ is the morphism $2 \lfloor j/2 \rfloor \to j$. The unit is an identity, and the counit is an identity exactly when $j$ is even. @fig:ctml-project draws the two functors.

::: figure fig:ctml-project {fig=f6-ctml-project width=0.95}
The project of the section. Left: the posets `Fin 4` and `Fin 8` as two chains, with `dbl` sending $i$ to $2i$ and `half` sending $j$ to $\lfloor j/2 \rfloor$. Right: the counit $2 \lfloor j/2 \rfloor \le j$, an identity for the $4$ even $j$ and a strict inequality for the $4$ odd $j$. The program checks that $2i \le j$ exactly when $i \le \lfloor j/2 \rfloor$, for all $32$ pairs.
:::

A triangle identity is an equation between two morphisms of a preorder with the same source and target, so it holds by @prop:ctml-preorder-thin. In Lean, `Subsingleton.elim` proves it.
```lean
example (j : Fin 8) : adjDH.unit.app (half j) ≫ (gc.monotone_u.functor).map (adjDH.counit.app j)
    = 𝟙 (half j) := Subsingleton.elim _ _

example (i : Fin 4) : half (dbl i) = i := by
  ext
  simp only [dbl, half]
  omega
```
The second example is the fact behind the unit: halving after doubling gives back $i$. So the unit is an isomorphism, and `dbl` embeds `Fin 4` into `Fin 8` as the even numbers. The counit at $j$ picks the largest even number at most $j$.

## Structures and classes {#sec:ctml-link-f4 link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. F4 teaches structures, classes and instances in Lean, and it names a notion [[bundled-structure|bundled]] when one structure holds the data and the proofs (@def:cls-bundled). The categories of @sec:ctml-bundled apply this idea twice. A morphism of `GrpCat` holds a homomorphism `A →* B`, which F4 calls bundled, and an object of `GrpCat` holds a type with its instance of the class `Group`. The coercions of F4 are the conversions of @sec:ctml-bundled, from an object to its carrier and from a morphism to its function. The class `Category` is a class in the sense of F4, and Lean finds its instances by the search of F4.

::: check chk:ctml-project
1. What are the counit morphisms of `adjDH` at $j = 5$ and at $j = 6$?
2. Is `half` also a lower adjoint of some map `Fin 4 → Fin 8`?
3. Why does `Subsingleton.elim` prove every triangle identity of `adjDH`?
:::
