---
title: "The impredicative Prop"
---

By @prop:univ-imax-prop, a Π-type into `Prop` is a proposition whatever its domain. So `Prop` breaks the rule of the tower that a quantifier over a universe moves up a level. This section states the rule, shows what it gives, and shows the price: most propositions may not be taken apart to give data.

## A universe that holds its own quantifiers

A universe $U$ is an **impredicative universe** if $\Pi x{:}A.\,B : U$ whenever $B : U$ under $x : A$, for every type $A$ of every universe. The sort $*$ of the calculus of constructions is impredicative by the rule $(\square, *)$ (@def:dept-coc), and `Prop` takes its place in Lean.

::: proposition prop:univ-prop-impredicative (Prop is impredicative)
If $\Gamma \vdash A : \mathrm{Sort}\,u$ and $\Gamma, x : A \vdash B : \mathrm{Prop}$, then $\Gamma \vdash \Pi x{:}A.\,B : \mathrm{Prop}$, for every level $u$. In particular `∀ p : Prop, p → p` is a proposition, and so is
```lean
def PAnd (a b : Prop) : Prop := ∀ c : Prop, (a → b → c) → c
```
with `PAnd a b ↔ a ∧ b` for all propositions `a` and `b`.
:::

::: proof
By @def:univ-imax the Π-type lives in `Sort (imax u 0)`, and $\mathrm{imax}\,u\,0 = 0$, so it lives in `Prop`. The body of `PAnd` is a Π-type over `c : Prop` into a proposition, so it is a proposition, though `Prop : Type`. For the equivalence, a proof `h` of `PAnd a b` gives `h (a ∧ b) And.intro : a ∧ b`. Conversely, from `x : a` and `y : b` the term `fun c k => k x y` proves `PAnd a b`.
:::

::: lean prop:univ-prop-impredicative
:::

@fig:univ-prop sets the two kinds of quantifier side by side.

::: figure fig:univ-prop {fig=f7-univ-prop width=1.0}
Where a Π-type lands. On the left, `∀ α : Type, α → α` quantifies over `Type` and lands in `Type 1`, one level up, drawn with an arrow up the tower. On the right, `∀ α : Type, Nonempty α → Nonempty α` takes its variable from `Type` and lands in `Prop`, an arrow down, and `∀ p : Prop, p → p` takes its variable from `Prop` and stays there, a loop.
:::

## The gain

The encodings of Chapter 5 work inside `Prop`. The connectives of @prop:sysf-connectives, with $A \wedge B = \forall X.\,(A \to B \to X) \to X$ and $\bot = \forall X.\,X$, become the propositions `PAnd a b` and `∀ c : Prop, c` of Lean, with the same proofs. System F is the system λ2 of the cube, and λ2 sits inside the calculus of constructions, so each type of System F is a proposition of `Prop`.

The rule also lets a statement quantify over all statements. The law of the excluded middle, `∀ p : Prop, p ∨ ¬p`, is a proposition, so it can be an axiom or a hypothesis like any other.

## The cost

Reynolds showed that the types of System F have no model in which each type is a set of all its values (@thm:sysf-reynolds). For `Prop` Lean avoids the problem: proofs carry no information, and a model may read each proposition as a set with at most one element. A product of such sets has at most one element, so the impredicative rule is harmless there. This reading forbids one thing: a function that sends proofs of a proposition to data and tells two proofs apart.

The recursor of an inductive type sends its terms to a motive. For a type in `Prop`, a motive into `Sort u` with $u \ge 1$ would send proofs to data. An elimination of an inductive proposition into a universe other than `Prop` is a **large elimination**. Lean allows it only for the propositions of @sec:univ-irrelevance. For the others, the motive of the recursor must land in `Prop`: the type of `@Or.rec` that Lean prints begins with `∀ {a b : Prop} {motive : a ∨ b → Prop}`.

::: theorem thm:univ-no-large-or (No large elimination for Or)
Add to Lean a recursor for `Or` with a motive into every sort, and with its two ι-rules. Then `true ≡ false` in `Bool`, and every type has a term.
:::

::: proof
Let `f : True ∨ True → Bool` be the recursor with the motive `fun _ => Bool` and the cases `fun _ => true` and `fun _ => false`. By the ι-rules, `f (Or.inl trivial) ≡ true` and `f (Or.inr trivial) ≡ false`. The two proofs `Or.inl trivial` and `Or.inr trivial` have the same type, a proposition, so they are definitionally equal by proof irrelevance (@sec:univ-irrelevance). So `true ≡ f (Or.inl trivial) ≡ f (Or.inr trivial) ≡ false`. Then `rfl : true = false`, and the function `Bool.rec False True : Bool → Prop`, with the motive `fun _ => Prop`, sends `true` to `True` and `false` to `False`, so it turns a proof of `True` into a proof of `False`. From `False`, `False.rec` gives a term of every type.
:::

::: lean thm:univ-no-large-or
:::

The proof uses only proof irrelevance and two distinct closed proofs. With only propositional proof irrelevance (@prop:typ-proof-irrelevance), it gives `true = false` by `congrArg f`, and the conclusion is the same. Chapter 8 met the same argument for `Or` into `Type` (@exr:indt-paulinmohring1993). So Lean has to choose: either proofs are irrelevant, or the propositions with two constructors may eliminate into `Type`. It keeps irrelevance.

::: check chk:univ-prop
1. In which universe is `∀ α : Type 3, Nonempty α`?
2. Write `∃ x, p x` as an impredicative proposition, in the style of `PAnd`.
:::
