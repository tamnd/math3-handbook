---
title: Coercions
---

On paper, a natural number is a real number, and $\mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R} \subseteq \mathbb{C}$. In Lean these are five types, and no term has two of them. The natural number `3 : ℕ` and the real number `3 : ℝ` are different terms. When a term of one type is used where another type is expected, Lean puts in a function between the types. This section shows these functions, and the tactics that move them through a statement.

## The arrow

```lean
#check fun (n : ℕ) => (n : ℝ)
set_option pp.coercions false in
#check fun (n : ℕ) => (n : ℝ)
#check @Nat.cast
```

```text
fun n => ↑n : ℕ → ℝ
fun n => n.cast : ℕ → ℝ
@Nat.cast : {R : Type u_1} → [NatCast R] → ℕ → R
```

The type ascription `(n : ℝ)` asks for a real number. The term `n` is a natural number, so Lean inserts `Nat.cast`, and prints it as an up arrow `↑n`. With `pp.coercions false` Lean shows the function. `Nat.cast` is the projection of the class `NatCast R`, so each type with an instance of `NatCast` has its own cast from `ℕ`.

::: definition def:cls-coercion (Coercion) {lean="none: a step of the elaborator, not a declaration"}
A **coercion** from a type $\alpha$ to a type $\beta$ is a function $\alpha \to \beta$ that Lean inserts by itself when a term of type $\alpha$ is used where a term of type $\beta$ is expected. Lean finds it by instance search, in classes such as `Coe α β` and `NatCast β`, and shows it as `↑`.
:::

The numbers of Mathlib form a chain of such casts. With `pp.coercions false`, Lean names each of them:

```lean
set_option pp.coercions false in
#check fun (n : ℕ) => (n : ℤ)
set_option pp.coercions false in
#check fun (z : ℤ) => (z : ℚ)
set_option pp.coercions false in
#check fun (q : ℚ) => (q : ℝ)
set_option pp.coercions false in
#check fun (x : ℝ) => (x : ℂ)
#check fun (n : ℕ) => ((n : ℤ) : ℚ)
```

```text
fun n => n.cast : ℕ → ℤ
fun z => z.cast : ℤ → ℚ
fun q => q.cast : ℚ → ℝ
fun x => Complex.ofReal x : ℝ → ℂ
fun n => ↑↑n : ℕ → ℚ
```

The first three are `Nat.cast`, `Int.cast` and `Rat.cast`, the projections of the classes `NatCast`, `IntCast` and `RatCast`. The last line has two arrows: a natural number goes to `ℤ` and then to `ℚ`. There is also a direct cast from `ℕ` to `ℚ`, and @fig:cls-coercion-arrows shows that the two ways agree.

::: figure fig:cls-coercion-arrows {fig=f4-cls-coercion-arrows width=1.0}
The casts between the number types of Mathlib, with the function that Lean inserts on each arrow. The curved arrow above is the direct cast from `ℕ` to `ℚ`, and the one below is the direct cast from `ℤ` to `ℝ`. The lemma `Int.cast_natCast` says that the first equals the path through `ℤ`, and `Rat.cast_intCast` says that the second equals the path through `ℚ`.
:::

```lean
#check @Int.cast_natCast
#check @Rat.cast_intCast
example (n : ℕ) : ((n : ℤ) : ℝ) = n := Int.cast_natCast n
```

```text
@Int.cast_natCast : ∀ {R : Type u_1} [inst : AddGroupWithOne R] (n : ℕ), ↑↑n = ↑n
@Rat.cast_intCast : ∀ {α : Type u_1} [inst : DivisionRing α] (n : ℤ), ↑↑n = ↑n
```

These are equations, not definitions, so a proof must use them. On paper you never see this step, since $\mathbb{N} \subseteq \mathbb{Z}$ makes the two sides the same number.

The general class is `Coe`, and the class `CoeFun` makes a term act as a function:

```lean
#check @Coe
#check @CoeFun
```

```text
Coe : semiOutParam (Sort u_1) → Sort u_2 → Sort (max (max 1 u_1) u_2)
CoeFun : (α : Sort u_1) → outParam (α → Sort u_2) → Sort (max (max 1 u_1) u_2)
```

A linear map `f : ℝ →ₗ[ℝ] ℝ` is a structure, as Section 4.2 showed, but you write `f 3` as for a function. Lean inserts the coercion `DFunLike.coe`, which takes the function out of the structure:

```lean
set_option pp.coercions false in
#check fun (f : ℝ →ₗ[ℝ] ℝ) => f 3
```

```text
fun f => DFunLike.coe f (OfNat.ofNat 3) : (ℝ →ₗ[ℝ] ℝ) → ℝ
```

The same mechanism turns a subtype into its base type: for `x : {n : ℕ // Even n}`, the term `(x : ℕ)` is `x.val`.

## Casts and the operations

A statement about natural numbers often needs real numbers in its proof, to divide or to take a root. Then each operation of the statement must pass through the cast. Addition does:

::: proposition prop:cls-cast-add (The cast respects addition) {lean="none: Mathlib's Nat.cast_add"}
Let $R$ be a type with an addition, a zero and a one, which form an additive monoid with one. For all natural numbers $m$ and $n$, $\uparrow(m + n) = \uparrow m + \uparrow n$ in $R$.
:::

::: proof
The cast is defined by recursion: $\uparrow 0 = 0$ and $\uparrow(n + 1) = \uparrow n + 1$. Use induction on $n$. For $n = 0$, both sides are $\uparrow m$, since $\uparrow 0 = 0$ and $0$ is a right one of the addition. For the step, $\uparrow(m + (n + 1)) = \uparrow((m + n) + 1) = \uparrow(m + n) + 1 = \uparrow m + \uparrow n + 1 = \uparrow m + \uparrow(n + 1)$, with the hypothesis in the third step and associativity in the last.
:::

Mathlib states this as `Nat.cast_add`:

```lean
#check @Nat.cast_add
example (m n : ℕ) : ((m + n : ℕ) : ℝ) = m + n := Nat.cast_add m n
```

```text
@Nat.cast_add : ∀ {R : Type u_1} [inst : AddMonoidWithOne R] (m n : ℕ), ↑(m + n) = ↑m + ↑n
```

There are such lemmas for multiplication, powers, order and the other casts. You rarely name them. The tactic `push_cast` uses all of them to move the casts inward, toward the variables. The tactic `norm_cast` moves them outward and closes the goal if it can, and `exact_mod_cast h` closes a goal that is `h` up to the casts.

```lean
example (m n : ℕ) : ((m + n : ℕ) : ℝ) = m + n := by push_cast; ring
example (a b : ℕ) : ((a * b : ℕ) : ℝ) = (a : ℝ) * b := by norm_cast
example (m n : ℕ) (h : (m : ℝ) < n) : m < n := by exact_mod_cast h
```

The third example is the common case: a fact proved in `ℝ` is brought back to `ℕ`. A cast of a natural number is order preserving and one to one, so `exact_mod_cast` can remove it from both sides.

## Subtraction

One operation does not pass through the cast. On `ℕ`, subtraction stops at zero, so `5 - 7 = 0`:

```lean
#eval ((5 - 7 : ℕ) : ℤ)
#eval (5 - 7 : ℤ)
```

```text
0
-2
```

The cast of `b - a` is `↑b - ↑a` only when `a ≤ b`. `push_cast` uses this fact when you give it the hypothesis:

```lean
example (a b : ℕ) (h : a ≤ b) : ((b - a : ℕ) : ℝ) = b - a := by push_cast [h]; ring
```

Without the hypothesis the cast does not move, since the statement can be false. For $n = 0$, the left side below is $-1$ and the right side is $0$:

```text
example (n : ℕ) : (n - 1 : ℤ) = ((n - 1 : ℕ) : ℤ) := by
  push_cast
```

```text
error: unsolved goals
n : ℕ
⊢ ↑n - 1 = ↑(n - 1)
```

The goal that remains is the statement, with the cast of `n` moved and the cast of `n - 1` left as it was. When a goal with casts does not close, look for a subtraction or a division of natural numbers first.

::: check chk:cls-coercions
1. What function does Lean insert in `((n : ℤ) : ℚ)` for `n : ℕ`?
2. Why does `f 3` work for a linear map `f`, which is a structure?
3. For `a b : ℕ`, when is `((b - a : ℕ) : ℝ) = b - a` true?
:::
