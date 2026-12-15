---
title: Dependent function types
---

In a function type $\alpha \to \beta$, every value has the same type $\beta$. Some functions do not fit this form. The function that sends $n$ to the zero vector of $\mathbb{R}^n$ has a value in a different space for each $n$. The proof that sends $n$ to a proof of $n + 0 = n$ has a value of a different statement for each $n$. Lean has one type former for both.

## The type of the result depends on the argument

For each natural number `n`, Lean has the type `Fin n`, whose terms are the natural numbers less than `n`, each with a proof that it is less than `n`. So `Fin 3` has the three terms `0`, `1` and `2`, and `Fin 0` has none. A vector of length `n` in Mathlib is a function `Fin n → ℝ`, which gives a real number for each index.

```lean
#check Fin 3
#check (2 : Fin 3)
#check fun (n : ℕ) => (0 : Fin (n + 1))
#check fun (n : ℕ) => fun (_ : Fin n) => (0 : ℝ)
```

```text
Fin 3 : Type
2 : Fin 3
fun n => 0 : (n : ℕ) → Fin (n + 1)
fun n x => 0 : (n : ℕ) → Fin n → ℝ
```

The third line is a function whose value at `n` has the type `Fin (n + 1)`. Its type, `(n : ℕ) → Fin (n + 1)`, names the argument `n`, so that the type of the result can use it. The fourth line is the zero vector of each length: at `n` it gives a term of `Fin n → ℝ`.

::: definition def:typ-dependent-function-type (Dependent function type) {lean="none: the dependent arrow is a primitive of the type theory"}
Let $\alpha$ be a type, and let $\beta\,x$ be a type for each $x : \alpha$. The **dependent function type** $(x : \alpha) \to \beta\,x$ is the type of functions $f$ that send each $x : \alpha$ to a term $f\,x : \beta\,x$. When $\beta\,x$ does not depend on $x$, it is the function type $\alpha \to \beta$.
:::

A type theory in which types can depend on terms, as `Fin n` depends on `n`, is a **dependent type theory**. Lean's logic is one, and so was the logic of Automath. In set theory the same object is a family of sets $(B_x)_{x \in A}$ and an element of the product $\prod_{x \in A} B_x$; many texts write the dependent function type as $\prod_{x : \alpha} \beta\,x$ for this reason. @fig:typ-dependent draws it as a family of types over $\alpha$, with one value in each.

::: figure fig:typ-dependent {fig=f4-typ-dependent width=1.0}
A dependent function over `ℕ`. Above each `n` stands the type `Fin (n + 1)`, drawn as a column of its `n + 1` terms. The function `fun n => (n : Fin (n + 1))` picks one term in each column, the top one. A plain function `ℕ → β` would have the same column over each `n`.
:::

## For all is a dependent function

F1, @sec:quantifiers-in-lean showed that a proof of `∀ n : ℕ, P n` is a function: it takes `n` and returns a proof of `P n`. The type of that proof is `P n`, and it depends on `n`. So the statement `∀ n : ℕ, P n` is the dependent function type `(n : ℕ) → P n`. Lean uses one rule for both: `∀` is the way to write a dependent function type whose values are proofs.

```lean
#check ∀ n : ℕ, n + 0 = n
#check (n : ℕ) → n + 0 = n
theorem F4.add_zero_fun : ∀ n : ℕ, n + 0 = n := fun _ => rfl
#check @F4.add_zero_fun
```

```text
∀ (n : ℕ), n + 0 = n : Prop
∀ (n : ℕ), n + 0 = n : Prop
F4.add_zero_fun : ∀ (n : ℕ), n + 0 = n
```

The first two lines show that the arrow form and the `∀` form are the same term: Lean prints both with `∀`. Lean prints a dependent function type with `∀` when its values are proofs, and with the arrow otherwise. The proof `fun _ => rfl` is a function that takes a number `n` and gives a proof of `n + 0 = n`. The mark `_` stands for a variable that the body does not name. To use a proof `h : ∀ n, P n`, apply it: `h 5 : P 5`.

## Implicit arguments

A function can take an argument that the other arguments already fix. The function `List.length` works for lists of any type `α`, so it takes `α` as an argument. But the list itself shows what `α` is. Such an argument is written in braces `{α : Type}`, and it is *implicit*: Lean fills it in by unification, from the types of the other arguments.

```lean
def twice {α : Type} (f : α → α) (a : α) : α := f (f a)
#check twice
#check @twice
#eval twice (fun n => n + 3) 10
#eval @twice ℕ (fun n => n + 3) 10
#check @List.length
```

```text
twice {α : Type} (f : α → α) (a : α) : α
@twice : {α : Type} → (α → α) → α → α
16
16
@List.length : {α : Type u_1} → List α → ℕ
```

The sign `@` turns off the implicit arguments, so that you give them by hand. The type of `@twice` is a dependent function type: its first argument is a type, and the types of the other arguments depend on it.

Mathlib uses implicit arguments everywhere. The lemma `add_comm` holds in each commutative additive structure, and you never name the structure: you write `add_comm a b`, and Lean finds the type from `a`. A third kind of argument, in square brackets as `[Add α]`, is filled in neither by you nor by unification, but by a search for an *instance*. Chapter 4 explains it.

::: check chk:typ-dependent
1. The term `Fin.last n` is the greatest term of `Fin (n + 1)`. What is the type of `fun (n : ℕ) => Fin.last n`? Is it a dependent function type?
2. Write `∀ x : ℝ, 0 ≤ x ^ 2` as a dependent function type with an arrow.
3. In `@twice ℕ (fun n => n + 3) 10`, what is the first argument, and why does `twice (fun n => n + 3) 10` not need it?
:::
