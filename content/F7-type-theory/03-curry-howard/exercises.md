---
title: Exercises
---

::: exercise exr:cuho-term-of-derivation {level=1}
Give the proof terms of these derivations in the text format of F2, by @alg:cuho-extract, and give the type of each term. Check your answers with `cuho -extract`.

1. `(impI 1 {(p → q) → ((p ∧ r) → (q ∧ r))} (impI 2 {(p ∧ r) → (q ∧ r)} (andI {q ∧ r} (impE {q} (hyp 1 {p → q}) (andE1 {p} (hyp 2 {p ∧ r}))) (andE2 {r} (hyp 2 {p ∧ r})))))`
2. `(impI 1 {(p ∨ q) → (q ∨ p)} (orE 2 3 {q ∨ p} (hyp 1 {p ∨ q}) (orI2 {q ∨ p} (hyp 2 {p})) (orI1 {q ∨ p} (hyp 3 {q}))))`
3. `(impI 1 {¬¬(p ∨ ¬p)} (impE {⊥} (hyp 1 {¬(p ∨ ¬p)}) (orI2 {p ∨ ¬p} (impI 2 {¬p} (impE {⊥} (hyp 1 {¬(p ∨ ¬p)}) (orI1 {p ∨ ¬p} (hyp 2 {p})))))))`
:::

::: exercise exr:cuho-derivation-of-term {level=1}
Draw the derivations of these closed terms, with a label on each assumption and on the rule that discharges it.

1. $\lambda x{:}p \to q \to r.\lambda y{:}q.\lambda z{:}p.x z y$
2. $\lambda f{:}p \to q.\lambda a{:}p.(\lambda g{:}p \to q.\lambda b{:}p.g b) f ((\lambda c{:}p.c) a)$

The second term has redexes. Find the detours in its derivation that they make, and give its normal form.
:::

::: exercise exr:cuho-three-p {level=1}
1. List the closed normal terms of the type $p \to p \to p$. How many normal derivations does the formula have, up to the names of the labels?
2. Show that the type $(p \to p) \to p \to p$ has infinitely many closed normal terms. Which lemma of Chapter 2 lists them?
:::

::: exercise exr:cuho-de-morgan {level=2}
1. Give closed terms of the types $\neg(p \vee q) \to \neg p \wedge \neg q$, $\neg p \wedge \neg q \to \neg(p \vee q)$ and $\neg p \vee \neg q \to \neg(p \wedge q)$.
2. Give a Kripke model with three worlds that refutes $\neg(p \wedge q) \to \neg p \vee \neg q$. Check it with `cuho -kripke`.
:::

::: exercise exr:cuho-remove-detour {level=2}
Let $M$ be the term
$$ \begin{aligned} &(\lambda f{:}(p \to p) \vee q \to q \vee (p \to p).f(\operatorname{inl}_q(\lambda y{:}p.y))) \\ &\quad (\lambda s{:}(p \to p) \vee q.\operatorname{case} s \operatorname{of} \operatorname{inl} u \Rightarrow \operatorname{inr}_q u \mid \operatorname{inr} v \Rightarrow \operatorname{inl}_{p \to p} v). \end{aligned} $$

1. Give the type of $M$, and draw its derivation.
2. Normalize $M$ with @alg:cuho-normalize. Give the kind of each detour and the derivation after each step.
3. Which side of the disjunction does the normal form prove? Check the trace with `cuho -normalize`.
:::

::: exercise exr:cuho-search-by-hand {level=2}
Run @alg:cuho-inhabit by hand on $((p \to q) \to r) \to q \to r$ and on $\neg\neg(\neg\neg p \to p)$. Draw the two search trees, give the terms, and compare them with the output of `cuho -inhabit`. In the second tree, which goals fail, and why?
:::

::: exercise exr:cuho-kripke-refute {level=2}
Find a Kripke model that refutes each formula, and say which world does not force it.

1. $(p \to q) \vee (q \to p)$
2. $((p \wedge q) \to r) \to (p \to r) \vee (q \to r)$
3. $\neg\neg(p \vee q) \to \neg\neg p \vee \neg\neg q$
4. $(\neg\neg p \to p) \to p \vee \neg p$

Check each model with `cuho -kripke`.
:::

::: exercise exr:cuho-disjunction-use {level=2}
1. Use @prop:cuho-disjunction and truth tables to show that $\nvdash_{\mathrm{i}} (p \to q) \vee (q \to p)$ and $\nvdash_{\mathrm{i}} \neg p \vee \neg\neg p$, although both formulas are classical tautologies.
2. Can the same argument show that $\nvdash_{\mathrm{i}} \neg\neg p \to p$? Which method of this chapter shows it?
:::

::: exercise exr:cuho-twenty {level=2 compute=true}
Run `cuho -twenty`, which prints a term or a countermodel for each of twenty formulas.

1. Check by hand that the countermodels of $(\neg q \to \neg p) \to p \to q$ and $((p \to q) \to q) \to (q \to p) \to p$ refute them.
2. Check by hand that the terms of $\neg\neg\neg p \to \neg p$ and $(\neg\neg p \to \neg\neg q) \to \neg\neg(p \to q)$ have these types.
3. Each of the five formulas without a term is a classical tautology. Show that its double negation is inhabited, for $(\neg p \to p) \to p$, with a term or with `cuho -inhabit`.
:::

::: exercise exr:cuho-lean-terms {level=2 lean=true}
In Lean, prove these propositions with terms, not tactics. Use `fun`, the anonymous constructor `⟨_, _⟩`, `.1`, `.2`, `Or.inl`, `Or.inr`, `Or.elim` and `absurd`.

1. `(p → q) ∧ (q → r) → p → r`
2. `p ∨ q → q ∨ p`
3. `¬(p ∨ q) → ¬p ∧ ¬q` and `¬p ∨ ¬q → ¬(p ∧ q)`
4. `p → ¬p → q`

Use `#print axioms` to check that no proof uses an axiom. Then prove `¬¬p → p` with `Classical.byContradiction`, and say what `#print axioms` prints for it and why.
:::

::: lean exr:cuho-lean-terms
:::

::: exercise exr:cuho-negative-compute {level=2 compute=true}
1. Compute $(p \wedge \neg q)^{\mathrm{N}}$, $(\neg\neg p \to p)^{\mathrm{N}}$ and $(p \vee \neg p)^{\mathrm{N}}$ by @def:cuho-negative, and check them with `Negative`.
2. The term of $(\neg\neg p \to p)^{\mathrm{N}}$ in @sec:cuho-classical contains an $\operatorname{abort}$. Find a shorter closed term of the same type without $\operatorname{abort}$.
3. Why does the search of @alg:cuho-inhabit find the longer term first?
:::

::: exercise exr:cuho-stable-facts {level=2}
Give closed terms of these types, for formulas $C$ and $D$. The first two are the facts in the proof of @lem:cuho-stable that have no term in the text.

1. $\neg\neg(C \wedge D) \to \neg\neg C$
2. $\neg\neg(C \to D) \to C \to \neg\neg D$
3. $\neg\neg C \wedge \neg\neg D \to \neg\neg(C \wedge D)$
:::

::: exercise exr:cuho-glue {level=3}
This exercise proves the disjunction property (@prop:cuho-disjunction) with Kripke models.

1. Let $w$ be a world of a Kripke model $K$, and let $K_w$ be the model with the worlds $v \geq w$, the order and the map $V$ of $K$. Prove that $v \Vdash A$ in $K_w$ if and only if $v \Vdash A$ in $K$, for each world $v$ of $K_w$.
2. Suppose that $\nvdash_{\mathrm{i}} A$ and $\nvdash_{\mathrm{i}} B$. Take finite models $K_1$ and $K_2$ with roots $r_1 \nVdash A$ and $r_2 \nVdash B$, with part 1 and @thm:cuho-kripke-complete. Make a model $K$ from the two, with no world in common, and a new root $r$ below both, with $V(r) = \emptyset$. Prove that $K$ is a Kripke model and that $r \nVdash A \vee B$.
3. Conclude that $\nvdash_{\mathrm{i}} A \vee B$.
:::

::: exercise exr:cuho-unravel {level=3}
Let $K = (W, \leq, V)$ be a finite Kripke model and $w \in W$. Let $T$ be the set of the finite sequences $(w_0, w_1, \dots, w_k)$ with $w_0 = w$ and $w_0 < w_1 < \dots < w_k$ in $K$. Order $T$ by the relation "is an initial part of", and give a sequence the variables $V(w_k)$ of its last world.

1. Prove that $T$ is a finite Kripke model whose order is a tree with the root $(w)$.
2. Prove that a sequence forces $A$ in $T$ if and only if its last world forces $A$ in $K$.
3. Conclude that a formula with a finite countermodel has a countermodel whose order is a finite tree.
:::

::: exercise exr:cuho-glivenko {level=3}
1. Let $w$ be a maximal world of a Kripke model: no other world is above it. Prove that $w \Vdash A$ if and only if $A$ is true under the valuation $V(w)$ of F2.
2. Prove that in a finite Kripke model each world has a maximal world above it.
3. Prove Glivenko's theorem: if $A$ is a classical tautology, then $\vdash_{\mathrm{i}} \neg\neg A$. Use part 2 and @thm:cuho-kripke-complete.
4. For $A = \neg\neg p \to p$ and $A = p \vee \neg p$, compare the formula $\neg\neg A$ of Glivenko's theorem with the translation $A^{\mathrm{N}}$ of @prop:cuho-double-negation.
:::

::: exercise exr:cuho-linear {level=3}
1. Prove that $(p \to q) \vee (q \to p)$ is forced at every world of every Kripke model whose order is linear.
2. Call a Kripke model directed if any two worlds above a world $w$ have a common world above them. Prove that $\neg p \vee \neg\neg p$ is forced at every world of a directed model.
3. Which of the models of @fig:cuho-kripke are linear, and which are directed?
:::

::: exercise exr:cuho-howard1980 {level=4 source=howard1980}
Howard extended the correspondence to first-order logic. Add to the proof terms the abstraction $\lambda x.M$ over an individual variable $x$, the application $M t$ to a term $t$ of the language, the pair $\langle t, M \rangle$ and $\operatorname{let} \langle x, y \rangle = M \operatorname{in} N$.

1. Write typing rules for these terms that match the rules of F2 for $\forall$ and $\exists$ (@def:fnd-forall-rules, @def:fnd-exists-rules), with the eigenvariable condition of @def:fnd-eigenvariable.
2. Give the detours of the kinds $\forall$ and $\exists$ and their reducts, and prove that the reducts keep the type.
3. In the rule for $M t$, the type of the term depends on the term $t$. Explain why this makes the types of first-order logic dependent types in the sense of Chapter 7.
:::

::: exercise exr:cuho-statman1979 {level=4 source=statman1979}
This exercise shows that the inhabitation problem for $\to$ only is PSPACE-hard. Statman's proof codes quantified Boolean formulas; the reduction here is a simpler one of the same kind. Let $\Phi$ be a closed quantified Boolean formula in which each variable is bound once, and in which $\neg$ occurs only in front of variables. For each variable $p$, take two atoms $t_p$ and $f_p$, and for each occurrence of a subformula $\varphi$, take an atom $a_\varphi$. Let $\Gamma$ contain these formulas:

1. $t_p \to a_\varphi$ if $\varphi$ is $p$, and $f_p \to a_\varphi$ if $\varphi$ is $\neg p$;
2. $a_\psi \to a_\chi \to a_\varphi$ if $\varphi = \psi \wedge \chi$, and $a_\psi \to a_\varphi$ and $a_\chi \to a_\varphi$ if $\varphi = \psi \vee \chi$;
3. $(t_p \to a_\psi) \to (f_p \to a_\psi) \to a_\varphi$ if $\varphi = \forall p.\psi$;
4. $(t_p \to a_\psi) \to a_\varphi$ and $(f_p \to a_\psi) \to a_\varphi$ if $\varphi = \exists p.\psi$.

Prove that $\Phi$ is true if and only if $\Gamma \vdash_{\mathrm{i}} a_\Phi$. Use induction on $\varphi$ and the shape of normal terms (@lem:cuho-normal-shape), with a set $\Delta$ that contains $t_p$ or $f_p$ for each variable bound above $\varphi$. Conclude that the problem is PSPACE-hard, since the truth of quantified Boolean formulas is PSPACE-complete.
:::
