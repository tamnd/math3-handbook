---
title: Propositions as types
---

A statement is a type in `Prop`, and a proof is a term of that type. This section reads each connective of logic in this way. The rules of logic then become rules for building terms, and the check of a proof becomes the check of a type.

## Implication is a function type

A proof of $p \to q$ turns a proof of $p$ into a proof of $q$. In Lean that is a function, and the statement `p → q` is the function type from `p` to `q`. To use the proof, apply it; to make one, write a `fun`.

```lean
example (p q : Prop) (hp : p) (hpq : p → q) : q := hpq hp
example (p q r : Prop) : (p → q) → (q → r) → p → r :=
  fun hpq hqr hp => hqr (hpq hp)
```

The first line is modus ponens: the application `hpq hp` has the type `q`. The second line is the chain rule of implication, and its proof is the composition of two functions. Here the arrow means "implies" and "function" at once, and Lean does not tell the two apart.

::: definition def:typ-propositions-as-types (Propositions as types) {lean="none: a way to read the logic of Lean, not a declaration"}
**Propositions as types** is the reading in which each statement $p$ is a type, and a proof of $p$ is a term of type $p$. A statement is true when its type has a term, and false when it has a term of type $p \to$ `False`. To check a proof of $p$ is to check that a term has the type $p$.
:::

The reading is also called the Curry-Howard correspondence. Curry saw it for the axioms of implication in the 1930s, and Howard set it out for the whole of intuitionistic logic in a manuscript of 1969 [@howard1980]. In Lean, it is not a correspondence between two systems: there is one system, and logic is a part of it.

## The connectives

Each connective is a type, with rules to build a term of it (the *introduction*) and rules to use one (the *elimination*). @fig:typ-connectives-table lists them.

::: figure fig:typ-connectives-table {fig=f4-typ-connectives-table width=1.0}
The connectives as types. For each connective the table gives the Lean form, a term that proves it (introduction) and a way to use a proof of it (elimination). Implication and `∀` are function types, and `∧` is a type of pairs. The type `∨` has two constructors, and `False` has no terms. The type `¬p` is `p → False`, and `∃` is a type of pairs of a witness and a proof.
:::

A proof of $p \wedge q$ is a pair of a proof of $p$ and a proof of $q$. You build it with `And.intro hp hq`, or with the brackets `⟨hp, hq⟩`, and you take it apart with `h.1` and `h.2`.

```lean
#check @And.intro
example (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
```

```text
@And.intro : ∀ {a b : Prop}, a → b → a ∧ b
```

A proof of $p \vee q$ is a proof of $p$ with the tag "left", or a proof of $q$ with the tag "right": `Or.inl hp` or `Or.inr hq`. To use it, you give a proof of the goal in each case. That is the rule `Or.elim`, the proof by cases of F1.

```lean
#check @Or.elim
example (p q : Prop) (h : p ∨ q) : q ∨ p :=
  h.elim (fun hp => Or.inr hp) (fun hq => Or.inl hq)
```

```text
@Or.elim : ∀ {a b c : Prop}, a ∨ b → (a → c) → (b → c) → c
```

The statement `False` is a type with no terms, so it has no proof. From a proof of `False` anything follows: `False.elim h` has any type you ask for. Negation is not a new connective. The statement `¬p` is defined as `p → False`, a function that turns a proof of $p$ into a proof of `False`.

```lean
#print Not
example (p : Prop) (hp : p) : ¬¬p := fun hnp => hnp hp
example (p q : Prop) (hp : p) (hnp : ¬p) : q := (hnp hp).elim
example (p q : Prop) : p ∧ q ↔ q ∧ p :=
  ⟨fun h => ⟨h.2, h.1⟩, fun h => ⟨h.2, h.1⟩⟩
```

```text
@[implicit_reducible] def Not : Prop → Prop :=
fun a => a → False
```

The tag `@[implicit_reducible]` sets how readily Lean unfolds the definition, and does not change its meaning. The proof of $\neg\neg p$ from $p$ takes a proof `hnp` of $\neg p$, and applies it to `hp`. The converse, $\neg\neg p \to p$, has no proof by the rules of this section, since a function into `False` holds no proof of $p$ to take out. Lean proves it with `Classical.em`, the excluded middle, which follows from the axiom of choice (Chapter 3). An equivalence `p ↔ q` is a pair of the two implications.

A proof of $\exists x, P\,x$ is a pair of a witness $a$ and a proof of $P\,a$. To use one, you take the witness and the proof out of the pair, with `match` or with `obtain` in a tactic proof.

```lean
example : ∃ n : ℕ, n + n = 6 := ⟨3, rfl⟩
example (P : ℕ → Prop) (h : ∃ n, P n ∧ P (n + 1)) : ∃ n, P n :=
  match h with
  | ⟨n, hn, _⟩ => ⟨n, hn⟩
```

The last connective is `∀`. A proof of `∀ x, P x` is a dependent function (@sec:typ-dependent), and you use it by application.

## Tactics build terms

The tactic proofs of F1 also build terms. Each tactic adds a part of a term, and at the end Lean checks the whole term against the statement. The command `#print` shows the term.

```lean
theorem F4.and_swap (p q : Prop) (h : p ∧ q) : q ∧ p := by
  constructor
  · exact h.2
  · exact h.1

#print F4.and_swap
```

```text
theorem F4.and_swap : ∀ (p q : Prop), p ∧ q → q ∧ p :=
fun p q h => ⟨h.right, h.left⟩
```

The tactic `constructor` chose `And.intro`, and each `exact` filled one argument. Chapter 3 studies tactics in this light.

## Proof irrelevance

A type in `Type` can have many different terms, and the differences matter: `2 : ℕ` and `3 : ℕ` are not the same number. A statement can also have many proofs, but in Lean they are all equal. This is **proof irrelevance**: for `p : Prop`, any two terms `h₁ h₂ : p` are equal.

::: proposition prop:typ-proof-irrelevance (Proof irrelevance)
For each `p : Prop` and all `h₁ h₂ : p`, `h₁ = h₂`.
:::

::: proof
The proof is `rfl`. The kernel treats any two proofs of the same statement as the same term, so the equation holds by definition.

```lean
example (p : Prop) (h₁ h₂ : p) : h₁ = h₂ := rfl
#check @proof_irrel
```

```text
@proof_irrel : ∀ {a : Prop} (h₁ h₂ : a), h₁ = h₂
```
:::

::: lean prop:typ-proof-irrelevance
:::

The rule has a use. The terms of `Fin 3` are pairs of a number and a proof that it is less than 3. By proof irrelevance, two such pairs are equal when their numbers are equal, whatever the proofs. Without the rule, `Fin 3` could have more than three terms.

## A type checker

To check a proof is to compute the type of a term and compare it with the statement. For terms built from variables, `fun` and application, the computation follows three rules, one for each form. A *context* $\Gamma$ lists the variables in scope with their types.

::: algorithm alg:typ-type-check (Type checking simple terms)
1. given a context $\Gamma$ and a term $t$
2. if $t$ is a variable $x$, return the type of $x$ in $\Gamma$, or fail if $x$ is not in $\Gamma$
3. if $t$ is `fun (x : A) => b`
4. | check $b$ in $\Gamma$ with $x : A$ added, and get its type $B$
5. | return $A \to B$
6. if $t$ is an application $f\,u$
7. | check $f$, and get its type $F$; check $u$, and get its type $A$
8. | if $F$ is $A \to B$ for this $A$, return $B$; otherwise fail
:::

The program `examples/F4/stlc` does this in Go, for simple types: base types $p, q, r, \dots$, the arrow, the product $\times$ and the sum $+$. Pairs, projections, `inl`, `inr` and `case` have rules of the same form. The three rules above are the following lines.

```go file=examples/F4/stlc/stlc.go region=fun-app
case "var": // a variable has the type that the context gives it
    if a, ok := g[t.Name]; ok {
        return a, nil
    }
    return nil, fmt.Errorf("unknown variable %s", t.Name)
case "fun": // fun (x : A) => body has type A -> B if body : B when x : A
    b, err := Check(g.with(t.Name, t.Ann), t.A)
    if err != nil {
        return nil, err
    }
    return Arrow(t.Ann, b), nil
case "app": // f u has type B if f : A -> B and u : A
    f, err := Check(g, t.A)
    if err != nil {
        return nil, err
    }
    u, err := Check(g, t.B)
    if err != nil {
        return nil, err
    }
    if f.Kind != "->" {
        return nil, fmt.Errorf("%s is not a function type", f)
    }
    if !Equal(f.Left, u) {
        return nil, fmt.Errorf("argument has type %s but %s is expected", u, f.Left)
    }
    return f.Right, nil
```

Read the base types as statements, and the checker checks proofs in the logic of $\to$, $\wedge$ and $\vee$. The term `fun (x : p) => fun (y : q) => x` gets the type $p \to q \to p$, so it is a proof of that tautology. The tests of the program check five such proofs, and five wrong terms, each rejected with a message. The kernel of Lean does the same work, with more forms of term, universes and inductive types. Chapter 3 says what the kernel checks.

::: check chk:typ-propositions
1. Give a term of type `(p → q) → ¬q → ¬p`.
2. What is the type of `fun (h : p ∧ q) => h.1`?
3. Why can no term of `Prop` tell two proofs of one statement apart?
:::
