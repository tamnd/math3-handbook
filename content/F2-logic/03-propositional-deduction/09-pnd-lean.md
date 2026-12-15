---
title: Natural deduction in Lean
---

## The rules as Lean terms {#sec:pnd-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. In Lean a proposition is a type, and a proof of it is a term of that type ([[propositions-as-types]], @def:typ-propositions-as-types). Each rule of natural deduction becomes a way to build a term, and a derivation becomes a term proof (@def:tac-term-proof). The table gives the rules of @fig:pnd-rule-chart with their Lean forms, for hypotheses `hp : p`, `hq : q` and so on.

| Rule | Lean term |
| --- | --- |
| ${\wedge}\mathrm{I}$ | `And.intro hp hq` |
| ${\wedge}\mathrm{E}$ | `h.left`, `h.right` for `h : p ∧ q` |
| ${\to}\mathrm{I}$ | `fun hp => ...`, a function of the assumption |
| ${\to}\mathrm{E}$ | `h hp` for `h : p → q`, the function applied |
| ${\vee}\mathrm{I}$ | `Or.inl hp`, `Or.inr hq` |
| ${\vee}\mathrm{E}$ | `Or.elim h f g` for `f : p → r`, `g : q → r` |
| ${\bot}\mathrm{E}$ | `False.elim h` for `h : False`, or `absurd hp hnp` |
| RAA | `Classical.byContradiction h` for `h : ¬p → False` |

The rule ${\to}\mathrm{I}$ is a function: `fun hp => t` takes a proof `hp` of `p` and returns the proof `t` of `q`. The name `hp` plays the role of the label, and the assumption is discharged where the `fun` ends. In Lean `¬p` is `p → False`, as in @sec:pnd-or-negation. The rule ${\vee}\mathrm{E}$ takes the two cases as two functions, each of which discharges its own assumption.

Here is the derivation of @fig:pnd-opening as a term. The names `h3`, `h2` and `h1` match the labels of the figure:

```lean
theorem contra (p q : Prop) : (p → q) → (¬q → ¬p) :=
  fun h3 h2 h1 => h2 (h3 h1)
```

Read the term from the inside. `h3 h1` is ${\to}\mathrm{E}$ from $p \to q$ and $p$, so a proof of $q$. `h2 (h3 h1)` is ${\to}\mathrm{E}$ from $\neg q$ and $q$, so a proof of `False`. The three `fun` are the three steps of ${\to}\mathrm{I}$. The command `#print axioms contra` reports that the proof depends on no axioms: it is intuitionistic.

The tactics of F1 (@def:tactic) build the same term step by step. The tactic `intro` is ${\to}\mathrm{I}$ read from the bottom up, and `exact` gives the rest of the term:

```lean
example (p q : Prop) : (p → q) → (¬q → ¬p) := by
  intro h3 h2 h1
  exact h2 (h3 h1)
```

The right tree of @fig:pnd-raa is a term with no axiom, and Peirce's law needs `Classical.byContradiction`, which depends on the axiom `Classical.choice`:

```lean
example (p : Prop) : ¬¬(p ∨ ¬p) :=
  fun h1 => h1 (Or.inr fun h2 => h1 (Or.inl h2))

example (p q : Prop) : ((p → q) → p) → p :=
  fun h1 => Classical.byContradiction fun h2 => h2 (h1 fun h3 => absurd h3 h2)
```

In the second term, `h2 : ¬p` is the assumption that RAA discharges, and `fun h3 => absurd h3 h2` is the derivation of $p \to q$ from it by ${\bot}\mathrm{E}$, as in the proof of @prop:pnd-peirce. This match of derivations and terms is the propositions-as-types correspondence of W. A. Howard [@howard1980]. The term is the proof term of the theorem (@def:tac-proof-term), and Lean's checker plays the role of @alg:pnd-check.
