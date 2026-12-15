---
title: Functions
---

In F1 a function from $A$ to $B$ was a set of pairs, a subset of $A \times B$ with one pair for each element of $A$ (@def:function). In Lean a function is a term of its own kind, with a type of its own kind. This section shows how to write functions, apply them, and read their types.

## Function types

::: definition def:typ-function-type (Function type) {lean="none: the arrow is a primitive of the type theory"}
For types $\alpha$ and $\beta$, the **function type** $\alpha \to \beta$ is the type of functions from $\alpha$ to $\beta$. If $f : \alpha \to \beta$ and $a : \alpha$, then the application $f\,a$ has type $\beta$.
:::

Lean writes the application of `f` to `a` as `f a`, with a space and no brackets. Brackets only group: `f (a + 1)` applies `f` to `a + 1`, and `f a + 1` adds $1$ to `f a`.

A function is written with `fun`. The term `fun x => x ^ 2 + 1` is the function that sends `x` to $x^2 + 1$. This is a **lambda abstraction**: it makes a function from a term `x ^ 2 + 1` that contains the variable `x`. (The name comes from Church's notation $\lambda x.\, x^2 + 1$ [@church1940].) Lean prints `fun x => ...`, and the editor accepts `↦` in place of `=>`.

```lean
#check fun (x : ℕ) => x ^ 2 + 1
#eval (fun (x : ℕ) => x ^ 2 + 1) 3
def sq1 (x : ℕ) : ℕ := x ^ 2 + 1
#check sq1
#print sq1
```

```text
fun x => x ^ 2 + 1 : ℕ → ℕ
10
sq1 (x : ℕ) : ℕ
def sq1 : ℕ → ℕ :=
fun x => x ^ 2 + 1
```

The command `def sq1 (x : ℕ) : ℕ := ...` is a short way to write `def sq1 : ℕ → ℕ := fun x => ...`, and `#print` shows the long way. The variable `x` is bound: `fun x => x ^ 2 + 1` and `fun y => y ^ 2 + 1` are the same function, as $\sum_i a_i$ and $\sum_j a_j$ are the same sum.

## Functions of two arguments

A function of two arguments takes the first argument and returns a function that takes the second. So the type of addition on `ℕ` is `ℕ → ℕ → ℕ`, which Lean reads as `ℕ → (ℕ → ℕ)`: the arrow groups to the right. This way of writing functions of many arguments is *currying*, after Haskell Curry. @fig:typ-function-arrow draws it.

::: figure fig:typ-function-arrow {fig=f4-typ-function-arrow width=1.0}
The type `ℕ → ℕ → ℕ` as nested boxes. The function `Nat.add` takes `3` and returns the function `Nat.add 3`, of type `ℕ → ℕ`. That function takes `4` and returns `7`. So `Nat.add 3 4` is `(Nat.add 3) 4`.
:::

The application groups to the left, the other way from the arrow: `Nat.add 3 4` is `(Nat.add 3) 4`. Each of the two rules makes the other one easy to read. A function of two arguments can take one argument and wait for the second.

```lean
#check Nat.add
#check Nat.add 3
#eval Nat.add 3 4
#eval List.map (Nat.add 10) [1, 2, 3]
```

```text
Nat.add : ℕ → ℕ → ℕ
Nat.add 3 : ℕ → ℕ
7
[11, 12, 13]
```

The last line gives the function `Nat.add 10` to `List.map`, which applies it to each entry of the list. A function is a term like any other, so it can be an argument and a result.

## Composition and computation

The composition $g \circ f$ of F1 is `g ∘ f` in Lean (type `\circ`). It is a function too, defined by `fun x => g (f x)`.

```lean
#eval ((fun (x : ℕ) => x + 1) ∘ (fun x => 2 * x)) 5
#reduce fun (f g : ℕ → ℕ) => g ∘ f
```

```text
11
fun f g x => g (f x)
```

The command `#eval` runs a term as a program and prints the value. The command `#reduce` computes with the term by the rules of the logic, and prints the result as a term. The main rule is *beta reduction*: an application `(fun x => t) a` reduces to `t` with `a` in place of `x`. Here `#reduce` unfolds `∘` and reduces the application, and it stops at `fun f g x => g (f x)`, since it does not know `f` and `g`. The two commands agree on numbers. They differ on how they get there, and @sec:typ-defeq comes back to the computation inside the logic.

::: example ex:typ-two-ways (A function of two arguments, written twice)
The function that takes $a$ and $b$ to $a^2 + b$ can be written with two variables or with nested `fun`.

```lean
def f2 (a b : ℕ) : ℕ := a ^ 2 + b
def f2' : ℕ → ℕ → ℕ := fun a => fun b => a ^ 2 + b
example : f2 = f2' := rfl
example : f2 3 = fun b => 9 + b := rfl
```

The third line says that the two definitions give the same function, and `rfl` proves it by unfolding both. The fourth line applies `f2` to one argument, and gets a function of `b`.
:::

Most functions in Lean compute their values, and `#eval` runs them as programs. Mathlib also has functions that no program computes, such as a choice of a basis or the limit of a sequence. They are built with an axiom, and Lean marks the definitions that use it with the word `noncomputable`. Chapter 3 returns to the axioms.

::: check chk:typ-functions
1. What is the type of `fun (x : ℕ) (b : Bool) => if b then x else 0`?
2. How does Lean read `f a b + c`, and how does it read `α → β → γ`?
3. What does `#reduce (fun (f : ℕ → ℕ) => f (f 1)) (fun x => x + 3)` print?
:::
