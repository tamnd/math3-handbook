---
title: Heyting arithmetic
---

To compare proofs with and without evidence we need two theories that differ in one point only. The axioms about numbers are the same in both. The logic differs: one theory may argue by contradiction, and the other may not.

## The theory

We use the language of $\mathsf{PRA}$ from @def:hilp-pra. It has the equality sign, $0$, $S$, and one function sign for each definition of a primitive recursive function. So $+$, $\cdot$ and the difference $\mathbin{\dot -}$ are there, and so is a sign for the remainder after division by 2. The connectives are $\wedge$, $\vee$, $\rightarrow$ and $\bot$, the quantifiers are $\forall$ and $\exists$, and $\neg A$ stands for $A \rightarrow \bot$. As before, $x \le y$ is the equation $x \mathbin{\dot -} y = 0$.

::: definition def:dial-heyting-arithmetic (Heyting arithmetic) {lean="none: Mathlib has no intuitionistic arithmetic"}
**Heyting arithmetic** $\mathsf{HA}$ is the following system of natural deduction in the language of $\mathsf{PRA}$.

1. *Logic.* The nine intuitionistic rules for the connectives (@def:pnd-intuitionistic), the rules for the quantifiers (@def:fnd-forall-rules, @def:fnd-exists-rules) and the rules for equality (@def:fnd-equality-rules).
2. *Axioms.* $S(x) = 0 \rightarrow \bot$, $S(x) = S(y) \rightarrow x = y$ and the defining equations of all function signs, with any terms in the place of the variables.
3. *Induction.* From a derivation of $A(0)$ and a derivation of $A(S(x))$ that may use the open assumption $A(x)$, infer $A(t)$ for any term $t$. The assumption $A(x)$ is discharged. The variable $x$ must not occur free in the other open assumptions.

We write $\Gamma \vdash_{\mathsf{HA}} A$ if there is a derivation of $A$ with open assumptions in the finite set $\Gamma$, and $\mathsf{HA} \vdash A$ if $\Gamma$ is empty.
:::

In this chapter $\mathsf{PA}$ is the same system with the rule RAA in addition, which infers $A$ from a derivation of $\bot$ that may use $\neg A$. It has more function signs than the theory of @def:pa-peano-arithmetic. This changes nothing about the sentences in the old language: $\mathsf{PA}$ in the old language proves for each new sign that its graph is the graph of a function with the right equations (see the discussion after @def:hilp-contains-pra). So each new sign can be read as an abbreviation. In the new language a bounded formula is equivalent to an equation, and each $\Pi_2$ sentence has the form $\forall x \, \exists y \, P(x, y)$ with $P$ without quantifiers.

The rule of induction gives the usual axiom $A(0) \wedge \forall x \, (A(x) \rightarrow A(S(x))) \rightarrow \forall x \, A(x)$: take this premise as an open assumption, and use the rule. Conversely the axiom gives the rule. We prefer the rule, since the proofs below go through a derivation rule by rule.

What does $\mathsf{HA}$ lose? It has no general law $A \vee \neg A$. But a law that fails for all formulas together can hold for the simple ones.

::: lemma lem:dial-decidable (Formulas without quantifiers) {lean="none: Mathlib has no intuitionistic arithmetic"}
Let $P$ be a formula without quantifiers. Then $\mathsf{HA} \vdash P \vee \neg P$. So $\mathsf{HA}$ proves $\neg \neg P \rightarrow P$, and all classical laws for formulas without quantifiers hold in $\mathsf{HA}$.
:::

::: proof
For an equation this is @exr:dial-equality-decidable. Two inductions are enough, and their solution uses only @def:dial-heyting-arithmetic. The formula $\bot$ is refuted, since $\bot \rightarrow \bot$ is derivable. If $P$ and $Q$ are both decided, then so are $P \wedge Q$, $P \vee Q$ and $P \rightarrow Q$: there are four cases, and in each case the truth table is an intuitionistic derivation. For instance, from $\neg P$ we get $P \rightarrow Q$ with the rule for $\bot$.

If $P \vee \neg P$ holds and $\neg \neg P$ too, then the second case gives $\bot$, and so $P$ holds.
:::

The lemma is a statement about evidence. A program can compute both sides of an equation and compare them. With a quantifier this is no longer possible, and we will see in @sec:dial-realizability that the law fails there.

## Classical proofs in intuitionistic clothes

Section 3.7 of F7 has a translation of classical propositional logic into intuitionistic logic (@def:cuho-negative). We extend it to arithmetic. The formula $A^N$ comes from $A$ by the clauses
$$ \begin{aligned} (t = u)^N &= (t = u) , & (A \wedge B)^N &= A^N \wedge B^N , & (A \vee B)^N &= \neg (\neg A^N \wedge \neg B^N) , \\ \bot^N &= \bot , & (A \rightarrow B)^N &= A^N \rightarrow B^N , & (\exists x \, A)^N &= \neg \forall x \, \neg A^N , \\ & & (\forall x \, A)^N &= \forall x \, A^N . & & \end{aligned} $$ {#eq:dial-negative}
F7 puts two negations before each atom. Here we can leave them out, since an equation $P$ is equivalent to $\neg \neg P$ in $\mathsf{HA}$. The new clause for $\exists$ follows the clause for $\vee$. It does not claim that there is a witness. It claims only that not all numbers fail.

::: example ex:dial-even-negative (Even or odd)
The sentence that will go with us through the chapter says that each number is even or odd:
$$ E = \forall x \, \bigl( \exists y \, (x = 2y) \vee \exists y \, (x = 2y + 1) \bigr) . $$ {#eq:dial-even}
From the inside to the outside, the clauses give
$$ E^N = \forall x \, \neg \bigl( \neg \neg \forall y \, \neg (x = 2y) \wedge \neg \neg \forall y \, \neg (x = 2y + 1) \bigr) . $$
In the lemma below we see that $\neg \neg \forall y \, \neg P$ is equivalent to $\forall y \, \neg P$. So $E^N$ says: for no $x$ do all $y$ fail on both sides. The evidence for $E$ is a side and a half of $x$. The translation has dropped both.
:::

::: lemma lem:dial-stable (The translated formulas are stable) {lean="none: Mathlib has no intuitionistic arithmetic"}
For each formula $A$ we have $\mathsf{HA} \vdash \neg \neg A^N \rightarrow A^N$.
:::

::: proof
Induction on $A$. For equations this is @lem:dial-decidable. For $\bot$, $\wedge$, $\rightarrow$ and $\vee$ the proof of @lem:cuho-stable works without a change. The formula $(\exists x \, A)^N$ is a negation, and $\neg \neg \neg C \rightarrow \neg C$ holds in intuitionistic logic. For $(\forall x \, A)^N = \forall x \, A^N$, suppose $\neg \neg \forall x \, A^N$. If $\neg A^N$, then $\neg \forall x \, A^N$, which is a contradiction. So $\neg \neg A^N$, and by the induction hypothesis $A^N$. The variable $x$ is not free in the assumption, so we may conclude $\forall x \, A^N$.
:::

::: theorem thm:dial-negative (The negative translation) {lean="none: Mathlib has no intuitionistic arithmetic"}
1. $\Gamma \vdash_{\mathsf{PA}} A$ if and only if $\Gamma^N \vdash_{\mathsf{HA}} A^N$, where $\Gamma^N$ is the set of all $B^N$ with $B$ in $\Gamma$.
2. If $\vee$ and $\exists$ do not occur in $A$, then $\mathsf{PA} \vdash A$ if and only if $\mathsf{HA} \vdash A$.
3. If one of the theories $\mathsf{PA}$ and $\mathsf{HA}$ proves $\bot$, then so does the other.
:::

::: proof
*Part 1, from left to right.* We use induction on the derivation in $\mathsf{PA}$ and look at the last rule. An open assumption goes to itself. The rules for $\wedge$ and $\rightarrow$, the rule for $\bot$ and the two rules for $\forall$ go to the same rules, since the translation keeps these signs and $A(t)^N$ is $A^N(t)$. The same holds for the two rules for equality. The axioms contain neither $\vee$ nor $\exists$, so they are their own translations. The rule of induction goes to the rule of induction for the formula $A^N$. The rules for $\vee$ and the rule RAA are treated in the proof of @prop:cuho-double-negation. With @lem:dial-stable in the place of @lem:cuho-stable that proof works here too. Two rules are left.

- *Introduction of $\exists$.* We have $A^N(t)$ and need $\neg \forall x \, \neg A^N(x)$. Assume $\forall x \, \neg A^N(x)$. Then $\neg A^N(t)$, which is a contradiction.
- *Elimination of $\exists$.* We have $\neg \forall x \, \neg A^N(x)$, and a derivation of $C^N$ from $A^N(x)$ and other assumptions in which $x$ is not free. Assume $\neg C^N$. Then $A^N(x)$ leads to a contradiction, so $\neg A^N(x)$. The variable $x$ is free in no open assumption, and so $\forall x \, \neg A^N(x)$. This contradicts the first premise. We have shown $\neg \neg C^N$, and $C^N$ follows by @lem:dial-stable.

*Part 1, from right to left.* Each derivation in $\mathsf{HA}$ is one in $\mathsf{PA}$. And in $\mathsf{PA}$ each formula $A$ is equivalent to $A^N$, since the clauses only use the classical equivalences of $\vee$ with $\neg (\neg \cdot \wedge \neg \cdot)$ and of $\exists$ with $\neg \forall \neg$.

*Part 2.* If $\vee$ and $\exists$ do not occur in $A$, then $A^N = A$. *Part 3* is part 2 for $A = \bot$.
:::

The theorem is due to Gödel and to Gentzen, who found it independently in 1933. Two consequences are worth a pause. First, $\mathsf{HA}$ is not a safer theory than $\mathsf{PA}$. If one is consistent, then so is the other, and we need no ordinals to see it. The proof is a recipe that changes a derivation line by line, so already $\mathsf{PRA}$ proves that the two consistency statements are equivalent. Second, all theorems of $\mathsf{PA}$ of the form $\forall \vec{x} \, P$ with $P$ without quantifiers are theorems of $\mathsf{HA}$: replace each $P \vee Q$ inside by $\neg (\neg P \wedge \neg Q)$, which is allowed by @lem:dial-decidable. In particular $\mathsf{HA}$ proves all theorems of $\mathsf{PRA}$ without quantifiers, for example all laws of $+$, $\cdot$ and $\le$.

::: figure fig:dial-translations {fig=f13-dial-translations width=0.95}
The theories of this chapter and the ways between them. The negative translation leads from $\mathsf{PA}$ to $\mathsf{HA}$. The Friedman translation leads from $\mathsf{HA}$ to itself. Three readings of evidence lead from there to programs and to terms of System T.
:::

What the theorem does not give is a witness. From a proof of $\exists y \, P(y)$ in $\mathsf{PA}$ we get a proof of $\neg \forall y \, \neg P(y)$ in $\mathsf{HA}$, and this is a statement without evidence. @sec:dial-friedman brings the witness back. Before that we look at what a proof in $\mathsf{HA}$ has to offer.

::: check chk:dial-heyting
1. Translate $\exists x \, \forall y \, (f(x) \le f(y))$ with @eq:dial-negative. Say in words what the result claims.
2. Which rule of $\mathsf{PA}$ is the only one that is missing in $\mathsf{HA}$? Where does the proof of @thm:dial-negative treat it?
3. $\mathsf{HA}$ proves $\neg \neg (A \vee \neg A)$ for each formula $A$. Why does this not contradict the fact that it does not prove $A \vee \neg A$ for each $A$?
:::
