---
title: Exercises
---

::: exercise exr:cls-point-frac {level=1 lean=true}
(a) Define a structure `F4.Interval` for the closed intervals of $\mathbb{R}$: two real fields `lo` and `hi`, and a proof that `lo ≤ hi`. Build the interval $[0, 1]$. Define the length `hi - lo` of an interval, and prove that it is never negative.

(b) Define a structure `F4.PFrac` for the positive fractions: two natural numbers `num` and `den`, with proofs that both are positive. Write the fraction $3/4$ in the three ways of Section 4.1.
:::

::: exercise exr:cls-add-zero {level=1 lean=true}
Define a structure `F4.IVec` of vectors of the plane with integer coordinates `x` and `y`, with `deriving Repr`. Give it instances of `Add` and `Zero`, and evaluate the sum of $(1, 2)$ and $(3, 4)$ with `#eval`. Then prove `v + 0 = v` and `v + w = w + v` for all vectors.
:::

::: exercise exr:cls-synth-five {level=1 lean=true}
Run `#synth` on `Mul ℤ`, `LinearOrder ℝ`, `CommRing ℤ`, `Fintype Bool` and `DecidableEq String`. For each instance, say what it gives, and name a tactic or a command of this book that needs it.
:::

::: exercise exr:cls-read-print {level=1}
Here is the output of `#print Monoid`.

```text
class Monoid.{u_2} (M : Type u_2) : Type u_2
number of parameters: 1
parents:
  Monoid.toOne : One M
  Monoid.toMul : Mul M
  Monoid.toSemigroup : Semigroup M
  Monoid.toMulOneClass : MulOneClass M
  Monoid.toNPow : NPow M
fields:
  One.one : M
  Mul.mul : M → M → M
  Semigroup.mul_assoc : ∀ (a b c : M), a * b * c = a * (b * c)
  MulOneClass.one_mul : ∀ (a : M), 1 * a = a
  MulOneClass.mul_one : ∀ (a : M), a * 1 = a
  NPow.npow : ℕ → M → M :=
    npowRecAuto
  Monoid.npow_zero : ∀ (x : M), x ^ 0 = 1 := by
    intros; rfl
  Monoid.npow_succ : ∀ (n : ℕ) (x : M), x ^ (n + 1) = x ^ n * x := by
    intros; rfl
constructor:
  Monoid.mk.{u_2} {M : Type u_2} [toOne : One M] [toMul : Mul M] (mul_assoc : ∀ (a b c : M), a * b * c = a * (b * c))
    (one_mul : ∀ (a : M), 1 * a = a) (mul_one : ∀ (a : M), a * 1 = a) [toNPow : NPow M]
    (npow_zero : ∀ (x : M), x ^ 0 = 1 := by intros; rfl)
    (npow_succ : ∀ (n : ℕ) (x : M), x ^ (n + 1) = x ^ n * x := by intros; rfl) : Monoid M
field notation resolution order:
  Monoid, One, Mul, Semigroup, MulOneClass, NPow, MulOne
```

(a) Which fields are data, and which are proofs? (b) Which fields have a default value, and what is it? (c) Which arguments must you give to `Monoid.mk` when you make an instance from an `One M` and a `Mul M`? (d) Why is the power $x^n$ a field, when it can be defined from the multiplication?
:::

::: exercise exr:cls-subtype {level=1 lean=true}
Define a function `F4.double : ℕ → {k : ℕ // Even k}` that sends $n$ to $2n$, and evaluate the value of `F4.double 21`. Then explain why `def F4.bad : {k : ℕ // Even k} := ⟨3, by decide⟩` is rejected.
:::

::: exercise exr:cls-complex {level=2 lean=true}
Define a structure `F4.Complex'` with two real fields `re` and `im`, and the attribute `@[ext]`. Give it instances of `Zero`, `One`, `Add`, `Neg` and `Mul`, with the multiplication $(a + bi)(c + di) = (ac - bd) + (ad + bc)i$. Define `i` and prove `i * i = -1`.
:::

::: exercise exr:cls-zmod5 {level=2 lean=true}
Define `F4.Z5` as a structure with one field `val : Fin 5`, with `deriving DecidableEq, Fintype`. Make the addition of `Fin 5` the multiplication of `Z5`, with the one `⟨0⟩` and the inverse `⟨-a.val⟩`. Give an instance of `Group Z5` with `Group.ofLeftAxioms`, and prove the three axioms by `decide`. Why does `decide` work here?
:::

::: exercise exr:cls-push-cast {level=2 lean=true}
Prove for each `n : ℕ`, with `push_cast`:

```lean
example (n : ℕ) : (n : ℝ) * 2 = ((2 * n : ℕ) : ℝ) := sorry
example (n : ℕ) : (((n + 1) ^ 2 : ℕ) : ℝ) = (n : ℝ) ^ 2 + 2 * n + 1 := sorry
```

Then say why the same method fails for `((n - 1 : ℕ) : ℝ) = n - 1`.
:::

::: exercise exr:cls-decidable-pred {level=2 lean=true}
Define `F4.IsSmall (n : ℕ) : Prop := n < 10`. The term `(List.range 15).filter F4.IsSmall` is rejected at first. Give an instance of `DecidablePred F4.IsSmall` with `inferInstanceAs`, so that the filter runs, and prove `F4.IsSmall 7` by `decide`.
:::

::: exercise exr:cls-coefun {level=2 lean=true}
Define a structure `F4.Affine` with two real fields `a` and `b`, for the map $x \mapsto ax + b$. Give an instance of `CoeFun`, so that `f 3` makes sense for `f : F4.Affine`, and prove that the map with $a = 2$ and $b = 1$ sends $3$ to $7$. Show the coercion with `pp.coercions false`.
:::

::: exercise exr:cls-search-fails {level=2 compute=true}
The search of `examples/F4/instances` keeps a table of solved goals, but not of failed goals, so it tries `Ring ℕ` twice in the search for `AddCommMonoid ℕ`. Add a table of failed goals. How many rules does the search for `AddCommMonoid ℕ` try now? Can the table of failures give a wrong answer when the table of rules has a cycle?
:::

::: exercise exr:cls-monoid-class {level=3 lean=true}
Define a class `F4.MonoidC` with an operation `op`, a unit `e`, and the three axioms of a monoid. Give an instance for `List β`, with `List.append` and the empty list. Then prove once, for each type with an instance, that the unit is unique: if `op f a = a` for each `a`, then `f = e`. Apply the lemma to lists of natural numbers.
:::

::: exercise exr:cls-module-q2 {level=3 lean=true}
Build a value of `Module ℚ (Fin 2 → ℚ)` from the fields of the class, with the scalar multiplication `fun i => c * v i`. Then compare it with the instance of Mathlib: are the two values equal by `rfl`? What does this tell you about the instance of Mathlib?
:::

::: exercise exr:cls-diamond {level=3 lean=true}
The type `ℤ` gets an instance of `Module ℤ ℤ` in two ways: from its additive group, by `AddCommGroup.toIntModule`, and from its ring, by `Semiring.toModule`. Prove that the two agree by `rfl`. Then find a reason that they must agree for each additive group, with no computation.
:::

::: exercise exr:cls-bundled {level=3 lean=true}
Prove that the sum of two linear maps of `ℝ` is linear twice. In the unbundled form, `f g : ℝ → ℝ` with `IsLinearMap ℝ f` and `IsLinearMap ℝ g`, prove `IsLinearMap ℝ (fun x => f x + g x)`. In the bundled form, `f g : ℝ →ₗ[ℝ] ℝ`, write the sum and prove `(f + g) x = f x + g x`. Which form needs more work, and where did the work go?
:::

::: exercise exr:cls-forgetful {level=4 lean=true source=affeldt2020}
The class `AddMonoid` has a field `nsmul : ℕ → M → M` for the multiple $n \cdot x$, with a default value that adds $x$ to itself $n$ times. Explain why Mathlib puts this function in the class, with the diamond of `Module ℕ ℤ` as the example. Use the lemma `nsmul_eq_mul`, and the fact that `Module ℕ ℤ` has one value. The paper of Affeldt and others names the pattern forgetful inheritance.
:::

::: exercise exr:cls-outparam {level=4 lean=true source=avigad2024tpil}
Define a class `F4.Container (C : Type) (E : outParam Type)` with a field `elems : C → List E`, give an instance for `String` with the elements `Char`, and evaluate `F4.Container.elems "abc"`. Then remove `outParam` and evaluate again. Explain the difference with the third argument of `HAdd`, which is an `outParam` too.
:::
