---
title: Cuts can go
---

A cut is a lemma in a proof. One premise proves $C$, the other uses it, and $C$ does not occur in the conclusion. This is what we met at the end of @sec:focl-opening: the terms that the proof uses can hide behind the lemma. In this section we remove the cuts one level of rank after another, and we count what this costs.

## One cut by hand

::: example ex:focl-one-cut (A lemma for two uses)
From $\forall x \, (P(x) \wedge Q(x))$ we prove $P(c) \wedge P(d)$ by the lemma $C = \forall x \, P(x)$. In one-sided form we derive the sequent $H, G$, where
$$ H = \exists x \, (\neg P(x) \vee \neg Q(x)), \qquad G = P(c) \wedge P(d). $$
The left premise of the cut proves the lemma, and the right premise uses it:

| Line | Sequent | Rule | Height |
| --- | --- | --- | --- |
| 1 | $P(y), \ \neg P(y) \vee \neg Q(y)$ | or, from the axiom $P(y), \neg P(y)$ | 1 |
| 2 | $H, \ P(y)$ | exists, with the term $y$ | 2 |
| 3 | $H, \ \forall x \, P(x)$ | for all, with the eigenvariable $y$ | 3 |
| 4 | $P(c), \ \exists x \, \neg P(x)$ | exists, from the axiom $P(c), \neg P(c)$ | 1 |
| 5 | $P(d), \ \exists x \, \neg P(x)$ | exists, from the axiom $P(d), \neg P(d)$ | 1 |
| 6 | $G, \ \exists x \, \neg P(x)$ | and, from lines 4 and 5 | 2 |
| 7 | $H, \ G$ | cut on $\forall x \, P(x)$, from lines 3 and 6 | 4 |

Lines 3 and 6 get the missing formula $G$ or $H$ by weakening. The cut formula has rank 1.

To remove the cut, go up on the right side. The steps there make $\exists x \, \neg P(x)$ from $\neg P(c)$ and from $\neg P(d)$. So the lemma is used for $c$ and for $d$ only. By inversion, line 3 gives $H, P(c)$ and $H, P(d)$ with height 2, where $c$ or $d$ replaces $y$. A cut on $P(c)$ with the axiom $P(c), \neg P(c)$ and a cut on $P(d)$ with $P(d), \neg P(d)$ now take the place of the two steps for $\exists$. The step for $\wedge$ follows. This derivation has height 4 again, but its cut formulas are literals.

The two cuts on literals do nothing: each conclusion $H, P(c)$ is already the first premise. Without them the height is 3. The result derives $H, P(c)$ and $H, P(d)$, each with its own step for $\exists$, and joins them by the rule for $\wedge$. The terms $c$ and $d$, which were hidden by the lemma, are now the terms of the steps for $\exists$.
:::

::: figure fig:focl-reduction {fig=f13-focl-reduction width=1.0}
The derivation of @ex:focl-one-cut before and after the first step. Before, there is one cut on $\forall x \, P(x)$ at the end. After, there are two cuts, on $P(c)$ and $P(d)$, and they stand above the step for $\wedge$. Dots stand for the derivations of height 2 that inversion gives.
:::

## The reduction lemma

The example has all that the general case needs. We go up on the side where the cut formula is a disjunction or begins with $\exists$. On this side the derivation says which part, or which instance, it uses. The other side can answer each such use by inversion.

::: lemma lem:focl-reduction (Reduction) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $C$ be a formula with $\operatorname{rk}(C) = \rho$. If $\vdash^{a}_{\rho} \Gamma, C$ and $\vdash^{b}_{\rho} \Gamma, \neg C$, then $\vdash^{a+b}_{\rho} \Gamma$.
:::

::: proof
*Case $\rho = 0$.* Then $C$ is a literal, and neither derivation has a cut. We use induction on $a + b$, for all $\Gamma$ at once. If both sequents are axioms, then the literals of $\Gamma$ together with $C$ are valid, and so are the literals of $\Gamma$ together with $\neg C$. By consequence (b) of @lem:focl-axioms, $\Gamma$ is an axiom. Otherwise one of the two is inferred by a rule. Say that it is $\Gamma, C$; the other case is the same. The main formula of the rule is not a literal, so it is not $C$ and lies in $\Gamma$. Each premise lies in $\Gamma, M, C$, where $M$ is its minor formula. By weakening
$$ \vdash^{a-1}_{0} \Gamma, M, C \quad \text{and} \quad \vdash^{b}_{0} \Gamma, M, \neg C. $$
The induction hypothesis gives $\vdash^{a+b-1}_{0} \Gamma, M$. We do this for each premise, and then the same rule infers $\Gamma$ with height at most $a + b$. If the rule is the one for $\forall$, its eigenvariable is not free in $\Gamma, C$, so the condition holds for $\Gamma$ too.

*Case $\rho > 0$.* The statement does not change if we exchange $C$ with $\neg C$ and $a$ with $b$. So we may assume that $C$ is a conjunction or begins with $\forall$. Then $\neg C$ is a disjunction or begins with $\exists$. We use induction on $b$, for all $\Gamma$ at once, and look at the last rule in the derivation of $\Gamma, \neg C$.

1. If $\Gamma, \neg C$ is an axiom, its literals lie in $\Gamma$. So $\Gamma$ is an axiom.
2. Let the rule be a cut, or a rule whose main formula is not $\neg C$. Each premise lies in $\Gamma, M, \neg C$, where $M$ is its minor formula, or $M$ is one of the two cut formulas. We have $\vdash^{b-1}_{\rho} \Gamma, M, \neg C$ and, by weakening, $\vdash^{a}_{\rho} \Gamma, M, C$. The induction hypothesis gives $\vdash^{a+b-1}_{\rho} \Gamma, M$. The same rule infers $\Gamma$ with height at most $a + b$. A cut keeps its cut formula, whose rank is less than $\rho$.
3. Let $\neg C$ be the main formula. Its minor formula has the form $\neg B$. Here $B$ is one of the two parts of $C$ if $C$ is a conjunction, and $B = A[t/x]$ for some term $t$ if $C = \forall x \, A$. In each case $\operatorname{rk}(B) < \rho$. The premise lies in $\Gamma, \neg B, \neg C$. As in case 2, the induction hypothesis for the context $\Gamma, \neg B$ gives
$$ \vdash^{a+b-1}_{\rho} \Gamma, \neg B. $$
Inversion (@lem:focl-inversion, part 3 or 4) of the other derivation gives $\vdash^{a}_{\rho} \Gamma, B$. A cut on $B$ infers $\Gamma$. Its height is at most $\max(a, a + b - 1) + 1 = a + b$, since $b \geq 1$.
:::

In step 3 the old cut goes up into the premise and a new cut on the smaller formula $B$ stands below it. The first cut disappears when it reaches the axioms. The bound is exact in the sense that nothing was rounded: $a = b = 0$ gives height 0. Here two choices in the definitions pay off. With height 1 for an axiom, the case of two axioms would need $1 \leq 1 + 1$, which is true but loses one step at each cut. And if the rule for $\vee$ had the one premise $\Gamma, A, B$, then step 3 would need two cuts, one for each part, and the bound would be $a + b + 1$.

## All cuts

::: theorem thm:focl-cut-elimination (Cut elimination) {lean="none: cut elimination for first-order logic is not in Mathlib"}
Let $d$ and $\rho$ be natural numbers.

1. If $\vdash^{d}_{\rho+1} \Gamma$, then $\vdash^{2^d}_{\rho} \Gamma$.
2. If $\vdash^{d}_{\rho} \Gamma$, then $\vdash^{2_\rho(d)}_{0} \Gamma$, where $2_0(d) = d$ and $2_{k+1}(d) = 2^{2_k(d)}$.
:::

::: proof
*Part 1.* We use induction on $d$. If $\Gamma$ is an axiom, there is nothing to do. Otherwise $d \geq 1$, and the premises of the last rule have derivations of height at most $d - 1$. By the induction hypothesis they have derivations of height at most $2^{d-1}$ with cut formulas of rank less than $\rho$.

If the last rule is not a cut on a formula of rank $\rho$, we use the same rule. The height is at most $2^{d-1} + 1 \leq 2^{d}$.

If the last rule is a cut on $C$ with $\operatorname{rk}(C) = \rho$, then @lem:focl-reduction gives $\Gamma$ with height at most $2^{d-1} + 2^{d-1} = 2^d$ and cut formulas of rank less than $\rho$.

*Part 2.* We use induction on $\rho$. For $\rho = 0$ there is nothing to prove. If $\vdash^{d}_{\rho+1} \Gamma$, then $\vdash^{2^d}_{\rho} \Gamma$ by part 1, and the induction hypothesis gives height at most $2_\rho(2^d) = 2_{\rho+1}(d)$ without cuts.
:::

We write $2_k$ for $2_k(1)$. The first values are
$$ 2_0 = 1, \quad 2_1 = 2, \quad 2_2 = 4, \quad 2_3 = 16, \quad 2_4 = 65536, $$
and $2_5 = 2^{65536}$ has 19729 decimal digits. So $2_\rho(d)$ is a tower of $\rho$ twos with $d$ on top. The number of formulas of large rank in the derivation does not matter for the height of the tower, only the largest rank does.

::: figure fig:focl-growth {fig=f13-focl-growth width=1.0}
The bound of @thm:focl-cut-elimination for a derivation of height 4 and cut rank 3. Each step removes the cuts of the largest rank and puts the old bound into the exponent. The scale of the picture counts how often one has to take the logarithm, since no common scale has room for the four numbers.
:::

::: pitfall pit:focl-height-size (Height is not size)
The theorem bounds the height. Each step has at most two premises, so a derivation of height $h$ has at most $2^{h+1} - 1$ sequents. It can have far fewer, and the number of sequents can even go down while the cuts are removed. @sec:focl-lower-bound has a table with an example.
:::

Together with @cor:focl-complete the theorem says that each valid sequent has a derivation without cuts.

## What a derivation without cuts looks like

The *subformulas* of a formula, in the sense of Gentzen, are the formula itself, the subformulas of $A$ and of $B$ for $A \wedge B$ and $A \vee B$, and the subformulas of all instances $A[t/x]$ for $\forall x \, A$ and $\exists x \, A$. A formula with a quantifier has infinitely many of them.

::: corollary cor:focl-subformula (Subformula property) {lean="none: the calculus is not in Mathlib"}
In a derivation of $\Gamma$ without cuts, each formula is a subformula of a formula of $\Gamma$. In particular:

1. a relation symbol, or the sign $=$, that does not occur in $\Gamma$ does not occur in the derivation;
2. if $\Gamma$ has no quantifiers, the derivation has none;
3. the empty sequent is not derivable.
:::

::: proof
In the rules 2 to 5 each minor formula is a subformula of the main formula, and the other formulas of a premise lie in the conclusion. So each formula of a premise is a subformula of a formula of the conclusion. An induction from the root up gives the first claim, since a subformula of a subformula is a subformula. Points 1 and 2 follow at once. For point 3, a derivation of the empty sequent would become one without cuts by @thm:focl-cut-elimination. But the empty set is not an axiom, and each rule other than the cut has a main formula in its conclusion.
:::

The notes to Chapter 6 of F2 said that this property needs another calculus than natural deduction with RAA; this is the calculus. Function symbols are not in the list of point 1. A step for $\exists$ may use a term with a symbol that the end does not have, as in $\exists x \, (P(x) \vee \neg P(x))$ with the term $g(c)$. This does no harm: we can replace each largest term that begins with a new symbol by one variable, and the derivation remains correct. (Rename the eigenvariables first, so that none of them is this variable.)

::: remark rem:focl-primitive-recursive (Finite means)
Point 3 is a proof that first-order logic is consistent, and it speaks only about finite trees. No model is used. Even the axioms are found by a computation, and consequence (b) of @lem:focl-axioms needs only the finite structures of its proof. The whole proof is a program: it changes derivations by primitive recursive functions, and @sec:focl-computing writes the program down. The bound $2_\rho(d)$ is primitive recursive as a function of $\rho$ and $d$. So the theorem can be proved in primitive recursive arithmetic, the theory for finite means of Chapter 1. But for each fixed number of exponentials the bound grows faster, when $\rho$ is not fixed. Chapter 8 comes back to this, with cuts that cannot be removed.
:::

::: check chk:focl-elimination
1. A derivation has height 3, and its cut formulas have ranks 0 and 2. Which bound does @thm:focl-cut-elimination give for the height without cuts?
2. In case 2 of the proof of @lem:focl-reduction the last rule can be a cut. Why does this cut not need to be removed?
3. Why does the proof of @lem:focl-reduction go up on the side of the disjunction or of $\exists$, and not on the other side?
4. A derivation of $P(c) \vee \neg P(c)$ contains the formula $\forall x \, Q(x)$. What can you say about it?
:::
