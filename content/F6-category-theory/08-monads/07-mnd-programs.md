---
title: Monads in programs
---

Moggi saw that the Kleisli category of a monad is a model of programs with effects [@moggi1991]. A program that takes an input in $X$ and may fail, choose, or change a state is a morphism $X \to T(Y)$. Running one program after another is Kleisli composition. Wadler turned this idea into a style of functional programming [@wadler1995].

## Programs as Kleisli morphisms

Write a Kleisli morphism $k \colon X \to T(Y)$ as a program, and an element $m \in T(X)$ as a computation that produces values in $X$. Programming languages use the operation bind, written $m \gg\!= k$:
$$ m \gg\!= k = \mu_Y(T(k)(m)) , \qquad \mathrm{return} = \eta . $$
So $g \circ_T f$ sends $x$ to $f(x) \gg\!= g$. The laws of the Kleisli category become three rules for bind:
$$ \mathrm{return}(a) \gg\!= k = k(a) , \qquad m \gg\!= \mathrm{return} = m , \qquad (m \gg\!= k) \gg\!= h = m \gg\!= (x \mapsto k(x) \gg\!= h) . $$
A program in this style never mentions $\mu$. Conversely, bind and return determine the monad: $T(f)(m) = m \gg\!= (\eta \circ f)$ and $\mu_X(M) = M \gg\!= 1_{T(X)}$. Three instances follow.

1. *Maybe.* A division that fails at $0$ is a map $\mathbb{N} \times \mathbb{N} \to \mathbb{N} + 1$. Bind stops at the first failure. This is @prop:mnd-maybe-partial in the language of programs.
2. *Lists.* A program that returns all the answers is a map $X \to Y^\ast$. Bind runs the next program on each answer and concatenates the results.
3. *State.* Fix a set $S$ of states. A program that reads and writes a state is a map $X \to (Y \times S)^S$. The next part describes this monad.

## The state monad

By @prop:adj-exponential, $- \times S$ is left adjoint to $(-)^S$ on $\mathsf{Set}$. By @thm:mnd-from-adjunction, $T(X) = (X \times S)^S$ is a monad. The unit sends $x$ to the function $s \mapsto (x, s)$, which keeps the state. The counit evaluates a function at a state, so $\mu_X$ sends $p \colon S \to T(X) \times S$ to the function $s \mapsto p_1(s)(p_2(s))$: run $p$, then run the program it returned on the new state. The package `monad` writes this monad with Go functions.

```go file=examples/F6/monad/monad.go region=state
// State is a program that reads a state of type S and returns a value of
// type A and a new state.
type State[S, A any] func(S) (A, S)

// Return is the unit: it returns a and keeps the state.
func Return[S, A any](a A) State[S, A] {
    return func(s S) (A, S) { return a, s }
}

// Bind runs p, then runs k on its value: the Kleisli composite.
func Bind[S, A, B any](p State[S, A], k func(A) State[S, B]) State[S, B] {
    return func(s S) (B, S) {
        a, s1 := p(s)
        return k(a)(s1)
    }
}

// Tick returns the counter and adds one to it.
func Tick() State[int, int] {
    return func(n int) (int, int) { return n, n + 1 }
}
```

The function `Label` numbers the members of a list with `Tick`. From the state $5$, it labels the list $[a, b, c]$ as $[5{:}a, 6{:}b, 7{:}c]$ and leaves the state $8$. The test checks this, and checks that two ticks from $0$ return $1$ with the state $2$.

Three more monads of programming are these. The writer monad $M \times -$ for a monoid $M$ is the third instance after @def:mnd-monad, and it collects a log. The reader monad $X \mapsto X^R$ passes a fixed environment $r \in R$ to each program. The continuation monad $X \mapsto R^{(R^X)}$ comes from the adjunction between $R^{(-)} \colon \mathsf{Set} \to \mathsf{Set}^{\mathrm{op}}$ and its opposite.

## Monads in Lean {#sec:mnd-link-f4 link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. In Lean, `Monad` is a [[type-class|type class]] (F4, @def:cls-type-class) for functions `m : Type → Type`. It has `pure`, which is $\eta$, and `bind`, written `>>=`. The `do` notation is a way to write a chain of binds: each line `let x ← e` binds `e` to the rest of the block. `Option` is the maybe monad. `List` is the list monad, and its `Monad` instance is in Mathlib, in `Mathlib.Data.List.Monad`.

```lean
def safeDiv (a b : Nat) : Option Nat :=
  if b = 0 then none else some (a / b)

def twoSteps (a b c : Nat) : Option Nat := do
  let x ← safeDiv a b
  let y ← safeDiv x c
  pure (x + y)

example : twoSteps 100 5 2 = some 30 := rfl
example : twoSteps 100 0 2 = none := rfl
example : ([1, 2] >>= fun x => [x, 10 * x]) = [1, 10, 2, 20] := rfl
```

The state monad is `StateM S`, with `get` and `set` to read and write the state. The labelling program of the Go package becomes this.

```lean
def tick : StateM Nat Nat := do
  let n ← get
  set (n + 1)
  pure n

def label : List String → StateM Nat (List (Nat × String))
  | [] => pure []
  | x :: xs => do
    let n ← tick
    let rest ← label xs
    pure ((n, x) :: rest)

example : (label ["a", "b", "c"]).run' 5 = [(5, "a"), (6, "b"), (7, "c")] := rfl
```

The class `Monad` does not contain the laws. The class `LawfulMonad` adds them, and the three rules for bind are the theorems `pure_bind`, `bind_pure` and `bind_assoc`. The [[instance|instances]] for `Option` and `List` are found by instance search, the second one after `import Mathlib.Data.List.Monad`. The Kleisli composite is the operator `>=>`.

```lean
example {m : Type → Type} [Monad m] [LawfulMonad m] {α β γ : Type}
    (x : m α) (f : α → m β) (g : β → m γ) :
    (x >>= f >>= g) = (x >>= fun a => f a >>= g) :=
  bind_assoc x f g

example : (safeDiv 100 >=> fun x => safeDiv x 2) 5 = some 10 := rfl
```

A Lean `Monad` is a monad on the category of types, in the bind form. Mathlib turns it into a monad in the sense of @def:mnd-monad with `CategoryTheory.ofTypeMonad`, and `kleisliCatEquivKleisli` identifies the two Kleisli categories.

::: check chk:mnd-programs
1. Write $T(f)$ for the list monad in terms of bind and return, and compute it for $f(x) = x + 1$ on $[1, 2]$.
2. For the state monad with $S = \mathbb{N}$, what does $\mathrm{Tick} \gg\!= (n \mapsto \mathrm{Tick})$ return from the state $3$, and what is the new state?
3. Compute `twoSteps 7 2 0` in Lean's `Option` monad.
:::
