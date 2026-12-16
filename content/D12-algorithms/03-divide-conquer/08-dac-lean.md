---
title: Divide and conquer in Lean
---

## Recurrences and transforms in Lean {#sec:dac-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. The library of Lean has the Akra-Bazzi theorem, the roots of unity in the complex numbers, a transform on the integers modulo $N$, and Lagrange's interpolation. The listings below compile as one file with the header `import Mathlib` and `set_option autoImplicit false`.

## The Akra-Bazzi theorem

The structure `AkraBazziRecurrence T g a b r` holds the hypotheses of @def:dac-akra-bazzi-recurrence for a function `T` on the natural numbers. The parts are indexed by a finite type `α`, the call sizes are `r i n`, and the field `h_rec` is the recurrence `T n = (∑ i, a i * T (r i n)) + g n` for large `n`. The field `dist_r_b` says that `r i n - b i * n` grows more slowly than `n / (log n) ^ 2`, which allows floors and ceilings.

```lean
open Asymptotics Filter in
example {α : Type*} [Fintype α] [Nonempty α] {T : ℕ → ℝ} {g : ℝ → ℝ}
    {a b : α → ℝ} {r : α → ℕ → ℕ} (R : AkraBazziRecurrence T g a b r) :
    T =Θ[atTop] AkraBazziRecurrence.asympBound g a b :=
  R.isTheta_asympBound

example {T : ℕ → ℝ} {g : ℝ → ℝ} {r : Fin 2 → ℕ → ℕ}
    (R : AkraBazziRecurrence T g ![1, 1] ![1/3, 2/3] r) :
    AkraBazziRecurrence.p ![1, 1] ![1/3, 2/3] = 1 := by
  apply R.injective_sumCoeffsExp
  show ∑ i, _ * _ ^ AkraBazziRecurrence.p _ _ = ∑ i, _ * _ ^ (1 : ℝ)
  rw [R.sumCoeffsExp_p_eq_one]
  simp [Fin.sum_univ_two]
  norm_num

example : AkraBazziRecurrence.GrowsPolynomially (fun x => x) :=
  AkraBazziRecurrence.growsPolynomially_id
```

The first example is @thm:dac-akra-bazzi. The bound `asympBound g a b n` is $n^p + n^p \sum_{u < n} g(u)/u^{p+1}$, a sum in place of the integral, and `p a b` is the exponent. The second example finds $p = 1$ for the recurrence of @ex:dac-third-recurrence. The library proves that $p \mapsto \sum_i a_i b_i^p$ is injective, and `sumCoeffsExp_p_eq_one` says that the sum is 1 at `p a b`, so it suffices that the sum is 1 at $p = 1$. The last example says that the identity has polynomial growth, in the sense of @def:dac-polynomial-growth.

## Roots of unity, transforms and interpolation

```lean
open Complex in
example (n : ℕ) (hn : 1 < n) :
    ∑ k ∈ Finset.range n, exp (2 * Real.pi * I / n) ^ k = 0 :=
  (isPrimitiveRoot_exp n (by omega)).geom_sum_eq_zero hn

open Complex in
example (m : ℕ) (hm : 0 < m) :
    IsPrimitiveRoot (exp (2 * Real.pi * I / (2 * m : ℕ)) ^ 2) m :=
  (isPrimitiveRoot_exp (2 * m) (by omega)).pow (by omega) rfl

open ZMod in
example (N : ℕ) [NeZero N] (Φ : ZMod N → ℂ) :
    𝓕 (𝓕 Φ) = fun j => (N : ℂ) • Φ (-j) :=
  dft_dft Φ

example (s : Finset ℕ) (v r : ℕ → ℚ) (hv : Set.InjOn v s) (i : ℕ)
    (hi : i ∈ s) : (Lagrange.interpolate s v r).eval (v i) = r i :=
  Lagrange.eval_interpolate_at_node r hv hi

example (s : Finset ℕ) (v r : ℕ → ℚ) (hv : Set.InjOn v s) :
    (Lagrange.interpolate s v r).degree < s.card :=
  Lagrange.degree_interpolate_lt r hv
```

`Complex.isPrimitiveRoot_exp` says that $e^{2\pi i/n}$ is a primitive $n$-th root of unity, and `IsPrimitiveRoot.geom_sum_eq_zero` gives the sum of its powers, the fact behind @prop:dac-inverse-transform. The second example is @lem:dac-halving. `ZMod.dft`, written `𝓕`, maps a function $\Phi$ on the integers modulo $N$ to $k \mapsto \sum_j e^{-2\pi i jk/N} \Phi(j)$. Its root is $\omega^{-1}$, the inverse of our root. `ZMod.dft_dft` says that two transforms give $N \Phi(-j)$, and this is the inversion. The last two examples are the existence half of @prop:dac-interpolation: `Lagrange.interpolate s v r` has the values `r i` at the points `v i` and degree less than the number of points.

## The costs

The library says nothing about the number of operations of an algorithm. We can define the counts of @thm:dac-karatsuba and @thm:dac-fft by their recurrences and solve them:

```lean
/-- Digit products of Karatsuba's method on `2 ^ k` digits. -/
def karatsubaCount : ℕ → ℕ
  | 0 => 1
  | k + 1 => 3 * karatsubaCount k

theorem karatsubaCount_eq (k : ℕ) : karatsubaCount k = 3 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [karatsubaCount, ih, pow_succ, mul_comm]

/-- Additions of the FFT on `2 ^ k` inputs. -/
def fftAdds : ℕ → ℕ
  | 0 => 0
  | k + 1 => 2 * fftAdds k + 2 ^ (k + 1)

theorem fftAdds_eq (k : ℕ) : fftAdds k = k * 2 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [fftAdds, ih, pow_succ]; ring

#eval (List.range 8).map fun k => (4 ^ k, karatsubaCount k)
-- [(1, 1), (4, 3), (16, 9), (64, 27), (256, 81), (1024, 243), (4096, 729), (16384, 2187)]
#eval (List.range 8).map fftAdds
-- [0, 2, 8, 24, 64, 160, 384, 896]
```

The first `#eval` lists $n^2 = 4^k$ and $3^k$ for $n = 2^k$, the two counts of @fig:dac-karatsuba. The second lists $n \log_2 n$. The definitions `karatsubaCount` and `fftAdds` and their two theorems are new, and are not in the library. They state the counts of the recurrences, not of a program: a Lean proof that a program makes these numbers of operations would need a model of cost, and would be new work.
