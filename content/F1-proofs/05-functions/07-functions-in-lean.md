---
title: Functions in Lean
---

This section shows how the proof assistant Lean, with its library Mathlib, writes the ideas of this chapter. You do not need to run Lean to read it. Each listing is short, and the text explains each line. Chapter 12 returns to Lean and writes longer proofs.

## Types of functions

In Lean each object has a type, as in @sec:russell-paradox. The natural numbers form the type `ℕ`, and the real numbers form the type `ℝ`. For two types `α` and `β`, the functions from `α` to `β` form a new type, written `α → β`. So a function has a type, as a number does. Lean writes a rule with the word `fun`, and it applies a function by writing the argument after it, without brackets:

```lean
def double : ℕ → ℕ := fun n => 2 * n

#eval double 7          -- 14
#eval (fun n : ℕ => n ^ 2) 7   -- 49
```

The first line defines a function `double` from `ℕ` to `ℕ`, the rule $n \mapsto 2n$. The line `#eval double 7` asks Lean to compute $\operatorname{double}(7)$. The text after `--` is a comment for the reader.

Since every function in Lean has a type `α → β`, every function has a domain and a codomain, as @def:function asks. A Lean function is total: it has a value at each element of its domain. For example, Lean defines subtraction on `ℕ` so that it never leaves `ℕ`, and `2 - 5` gives `0`. This is not the subtraction of the integers, and @ex:fun-not-functions explains why: on $\mathbb{N}$ the rule $x \mapsto x - 5$ of school has no value in $\mathbb{N}$ at $x = 2$.

Composition is the symbol `∘`, with the same order as in @def:composition: `(g ∘ f) x` is `g (f x)`. The identity function is `id`.

## Injective and surjective in Mathlib

Mathlib defines the properties of @sec:injective-surjective almost word for word. In simplified form, the definitions read:

```lean
def Function.Injective (f : α → β) : Prop :=
  ∀ a₁ a₂, f a₁ = f a₂ → a₁ = a₂

def Function.Surjective (f : α → β) : Prop :=
  ∀ b, ∃ a, f a = b

def Function.Bijective (f : α → β) : Prop :=
  Function.Injective f ∧ Function.Surjective f
```

The type `Prop` is the type of statements. So `Function.Injective f` is a statement about `f`, and a proof of it is a proof of the statement "for all `a₁` and `a₂`, if `f a₁ = f a₂` then `a₁ = a₂`". The symbols `∀`, `∃`, `→` and `∧` are the "for all", "there exists", "implies" and "and" of Chapters 1 and 2.

Here is a proof that the function `double` is injective:

```lean
example : Function.Injective double := by
  intro a b h
  have h2 : 2 * a = 2 * b := h
  omega
```

The word `by` starts a proof by tactics. Each tactic is one step, and Lean shows you the goal before and after each step. The tactic `intro a b h` is the first line of every proof of injectivity in @sec:injective-surjective: "let $a$ and $b$ be natural numbers with $\operatorname{double}(a) = \operatorname{double}(b)$". The hypothesis `h` says `double a = double b`. The line `have` restates it as `2 * a = 2 * b`, which is what `double` means. The tactic `omega` then finishes the proof. It is a decision procedure for linear equations and inequalities in the integers and natural numbers, and it finds that $2a = 2b$ forces $a = b$.

## A composite of injections

Now we prove @prop:comp-injective in Lean. The statement is for any three types `α`, `β`, `γ` and any functions `f : α → β` and `g : β → γ`:

```lean
example {α β γ : Type} (f : α → β) (g : β → γ)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    Function.Injective (g ∘ f) := by
  intro a b h      -- h : (g ∘ f) a = (g ∘ f) b
  apply hf         -- goal: f a = f b
  apply hg         -- goal: g (f a) = g (f b)
  exact h
```

Compare it with the proof of @prop:comp-injective, line by line.

- `intro a b h` says: let $a, b \in A$ with $(g \circ f)(a) = (g \circ f)(b)$.
- The goal is now `a = b`. The hypothesis `hf` says that `f a = f b` implies `a = b`. The tactic `apply hf` uses it backwards: to prove `a = b`, it is enough to prove `f a = f b`.
- In the same way `apply hg` reduces the goal `f a = f b` to `g (f a) = g (f b)`.
- This goal is the hypothesis `h`, since `(g ∘ f) a` is `g (f a)` by the definition of `∘`. The tactic `exact h` closes the proof.

The book proof moved forward, from $g(f(a)) = g(f(b))$ to $f(a) = f(b)$ to $a = b$. The Lean proof moves backward, from the goal $a = b$ to the hypothesis. Both directions are correct, and Lean users often work backward with `apply`. Mathlib has this result under the name `Function.Injective.comp`, so in practice the proof is one line, `hg.comp hf`. Mathlib also has `Function.Surjective.comp` for @prop:comp-surjective, and @exr:fun-lean-surjective-comp asks you to write its proof.

## Images, preimages and inverses

For a set `S : Set α`, Mathlib writes the image as `f '' S` and the preimage of `T : Set β` as `f ⁻¹' T`. The quote marks keep these symbols apart from the application `f x` of a function to an element. The rule "$a \in f^{-1}(T)$ means $f(a) \in T$" holds by definition, and Mathlib calls it `Set.mem_preimage`.

A left inverse is the statement `Function.LeftInverse g f`, which says `∀ x, g (f x) = x`. The first part of @prop:left-inverse-injective is the lemma `Function.LeftInverse.injective`. The theorem @thm:bijective-iff-inverse is `Function.bijective_iff_has_inverse`. Mathlib also builds a left inverse of an injective function, as in @sec:inverse-functions. That construction is `Function.invFun`, and it uses the axiom of choice to pick the elements.

::: check chk:fun-lean
1. What is the type of the function `fun n : ℕ => n + 1`? What does `#eval (fun n : ℕ => n + 1) 4` print?
2. Write the statement "the function $n \mapsto n + 1$ from $\mathbb{N}$ to $\mathbb{N}$ is injective" in Lean, with `Function.Injective`.
3. In the proof of the composite of injections, what is the goal after `apply hf`, if you start from the goal `a = b`?
:::
