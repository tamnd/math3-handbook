---
title: Exercises
---

::: exercise exr:univ-nat-prop {level=1}
Find the universes of `ℕ → Prop` and of `ℕ → ℕ → Prop` by the rule of @def:univ-imax. Which one does Lean print for `#check ℕ → Prop`?
:::

::: exercise exr:univ-poly-id {level=1}
Find the universe of `∀ α : Type, α → α`. Then find the universe of `∀ α : Sort u, α → α` as a level expression, and simplify it with @prop:univ-imax-prop.
:::

::: exercise exr:univ-imax-1-0 {level=1}
Compute $\mathrm{imax}\,1\,0$ and $\mathrm{imax}\,0\,1$. For each, give a Π-type of Lean whose universe is `Sort` of that level.
:::

::: exercise exr:univ-constraint-fails {level=2}
Decide each constraint with @alg:univ-levels. For each one that fails, give a valuation at which it fails.

1. $2 \le \max\,1\,(u + 1)$.
2. $\max\,u\,(v + 1) \le \mathrm{imax}\,u\,(v + 1)$.
3. $\mathrm{imax}\,u\,(\mathrm{imax}\,v\,w) \le \mathrm{imax}\,(\mathrm{imax}\,u\,v)\,w$.
:::

::: exercise exr:univ-ulift {level=2}
Give the universes of `ULift.{2} Bool`, `ULift.{0} (Type 1)` and `PLift (2 + 2 = 4)`. Write maps between `Bool` and `ULift.{2} Bool` in both directions, and say which rule makes each round trip hold by `rfl`.
:::

::: exercise exr:univ-or-large {level=2}
Let `Ev : ℕ → Prop` have the constructors `zero : Ev 0` and `add_two : (n : ℕ) → Ev n → Ev (n + 2)`, as in Chapter 8. Explain why the proof of @thm:univ-no-large-or does not apply to `Ev 4`. Does Lean give `Ev.rec` a motive into `Sort u`?
:::

::: exercise exr:univ-subsingleton-test {level=2}
Apply @def:univ-subsingleton-elim to each declaration, and give the reason.

1. `inductive Box : Prop | mk : (p : Prop) → Box`
2. `inductive Wrap (a : Prop) : Prop | mk : (h : a) → Wrap a`
3. `inductive Pt (α : Type) : α → Prop | mk : (x : α) → Pt α x`
4. `inductive Sq (α : Type) : α → Prop | mk : (x : α) → (y : α) → Sq α x`
:::

::: exercise exr:univ-pand {level=2}
Define `POr (a b : Prop) : Prop` in the style of `PAnd` of @prop:univ-prop-impredicative, and prove `POr a b ↔ a ∨ b`. Can a proof of `POr a b` be used to compute a `Bool` that tells which side holds?
:::

::: exercise exr:univ-compute-levels {level=2 compute=true}
The declarations `def Arr.{w, z} (α : Type w) (β : Type z) : Type (max w z) := α → β`, `def Fam.{w} : Type (w + 1) := Type w → Type w` and `def Pred.{w} (α : Sort w) : Type := α → Prop` each ask that the universe of the body be the declared one. Write each request as an equation of levels, and run `univ -leq l -than m` in both directions on it. Which declaration does Lean reject, and with which level?
:::

::: exercise exr:univ-compute-hurkens {level=2 compute=true}
Run `univ -hurkens 20000 -every 1000`. Report the size of the term at the start and at each thousandth step. Is the size increasing at each report? What does the output say about the term in λC, and why?
:::

::: exercise exr:univ-lean-prop {level=2 lean=true}
Check `example : (∀ p : Prop, p → p) = (∀ p : Prop, p → p) := rfl` and `#check (∀ α : Type, α → α)` in Lean. Explain why the first statement is an equation between terms of `Prop`, and why the type in the second is not in `Type`.
:::

::: lean exr:univ-lean-prop
:::

::: exercise exr:univ-lean-lift {level=2 lean=true}
In Lean, `example (α : Type) : Type 1 := α` fails. Repair it with `ULift`, and prove `∀ (p : Prop) (h₁ h₂ : p), h₁ = h₂` once with `proof_irrel` and once with `rfl`.
:::

::: lean exr:univ-lean-lift
:::

::: exercise exr:univ-imax-prop-proof {level=3}
Prove @prop:univ-imax-prop. Then show that $\mathrm{imax}$ is not associative: find natural numbers $a$, $b$ and $c$ with $\mathrm{imax}\,a\,(\mathrm{imax}\,b\,c) \ne \mathrm{imax}\,(\mathrm{imax}\,a\,b)\,c$. Show also that $\mathrm{imax}\,a\,(\max\,b\,c) = \max\,(\mathrm{imax}\,a\,b)\,(\mathrm{imax}\,a\,c)$ for all $a$, $b$ and $c$.
:::

::: exercise exr:univ-level-decidable-proof {level=3}
Prove @thm:univ-level-decidable in full. Show by induction on $l$ that in a case $Z$ the form of step 2 of @alg:univ-levels has the value of $l$ at each valuation of the case. Then give the valuation that refutes $l \le m$ when step 3 fails.
:::

::: exercise exr:univ-subsingleton-proof {level=3}
Prove @thm:univ-subsingleton. Then show that for `h : a = a` and `x : C a`, the transport `h ▸ x` is definitionally equal to `x`, and name the two rules that the proof uses.
:::

::: exercise exr:univ-hurkens-steps {level=3}
Follow @thm:univ-hurkens step by step. Check the four β-steps behind @eq:univ-sigma-tau, and give the type of each subterm of $\ell_1$. Which rule of λU⁻ types $U$, and which types $\mathcal{P}\mathcal{P}U \to U$?
:::

::: exercise exr:univ-girard1972 {level=4 source=girard1972}
Girard's thesis of 1972 formalises the paradox of Burali-Forti in his system U, which has the sorts, axioms and rules of λU⁻ and one more rule, $(\triangle, *)$. Read the part of the thesis on the paradox, and say which order it shows to be smaller than itself. Why does the term of Hurkens not need the rule $(\triangle, *)$?
:::

::: exercise exr:univ-hurkens1995 {level=4 source=hurkens1995}
Hurkens's paper of 1995 builds a universe $U$ with maps $\sigma$ and $\tau$ that satisfy one equation, and then proves and refutes that one point of $U$ is well founded. State the equation in the notation of sets, and show that the terms of @eq:univ-hurkens-defs satisfy it up to β.
:::
