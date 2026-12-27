---
title: Cuts that stay
---

A derivation without cuts tells the truth about itself: it contains only parts of its end (@cor:focl-subformula). We want to use this for theorems of $\mathsf{I}\Sigma_n$. But the theorem of Chapter 2 is about pure logic. A proof in $\mathsf{I}\Sigma_n$ uses axioms, and we can only write it as a derivation of $\neg B_1, \dots, \neg B_r, A$ with the axioms $B_i$ on the left out of the way. The negated axioms of induction can be long formulas, and their parts are spread over the whole derivation. In this section we make induction a rule. Then most cuts can be removed, and we can say exactly which ones stay.

## Induction as a rule

From now on $\mathsf{I}\Sigma_n$ has the signs of $\mathsf{PRA}$, as agreed at the end of @sec:frag-isigma-one.

::: definition def:frag-induction-rule (The calculus of $\mathsf{I}\Sigma_n$) {lean="none: Mathlib has no sequent calculus for arithmetic"}
Let $n \ge 1$. The calculus of $\mathsf{I}\Sigma_n$ has the six rules of @def:focl-calculus and two more.

- *Arithmetic axioms.* The sequents $\Gamma, \neg \, S(t) = 0$ and $\Gamma, \neg \, S(t) = S(u), t = u$, and $\Gamma, s = t$ for each instance $s = t$ of a defining equation of $\mathsf{PRA}$.
- *Induction rule.* From $\Gamma, \neg A(y), A(S(y))$ infer $\Gamma, \neg A(0), A(t)$, for $A$ in $\Sigma_n$ and each term $t$, if the variable $y$ is not free in the conclusion.

The variable $y$ is the eigenvariable of the rule, $\neg A(0)$ and $A(t)$ are its main formulas, and $\Gamma$ are its side formulas.
:::

In words the rule says: if $A(y)$ gives $A(S(y))$ for a number $y$ that nothing else speaks of, then $A(0)$ gives $A(t)$.

::: proposition prop:frag-induction-rule (Rule and schema) {lean="none: Mathlib has no sequent calculus for arithmetic"}
The calculus derives a sequent $\Gamma$ if and only if $\mathsf{I}\Sigma_n$ proves the disjunction of the formulas of $\Gamma$.
:::

::: proof
*From the calculus to the theory.* The arithmetic axioms are clear. For the rule, argue in $\mathsf{I}\Sigma_n$ from its premise. Fix values for the free variables of the conclusion and suppose that all formulas of $\Gamma$ are false. The variable $y$ does not occur in $\Gamma$. So the premise gives $A(y) \rightarrow A(S(y))$ for each $y$. If $A(0)$ holds, then $A(t)$ holds by the axiom of induction.

*From the theory to the calculus.* We derive the axiom of induction for $A$. Let $B$ be the formula $\exists x \, ( A(x) \wedge \neg A(S(x)) )$, which says that the step fails somewhere. By @lem:focl-identity there are derivations of $\neg A(y), A(y)$ and of $\neg A(S(y)), A(S(y))$. The rules for $\wedge$ and $\exists$ give $B, \neg A(y), A(S(y))$. The induction rule with the side formula $B$ and a new variable $z$ as $t$ gives $B, \neg A(0), A(z)$. The rules for $\forall$ and $\vee$ make the axiom from this. Now let $\mathsf{I}\Sigma_n$ prove the disjunction of $\Gamma$. By @cor:focl-complete there is a derivation of $\neg B_1, \dots, \neg B_r, \Gamma$ for some axioms $B_i$, and cuts on the $B_i$ remove them.
:::

The side formula $B$ was needed. Without side formulas the rule would ask for a proof of the step $A(y) \rightarrow A(S(y))$ from nothing. Such rules can be weaker than the axioms.

## Which cuts are free?

Why can one not remove all cuts? The induction rule always leaves the formula $\neg A(0)$ in its conclusion. If the end does not contain it, only a cut with a proof of $A(0)$ takes it away. The proof of @lem:focl-reduction does not help with this cut. That proof goes up until it meets the rule that made the formula, and here this is an induction with a variable $t$. We do not know how many steps to unfold.

So cuts on induction formulas stay. The good news is that all others go. To state this, we fix a class of formulas for which cuts are allowed.

::: definition def:frag-free-cut (Free cut) {lean="none: Mathlib has no sequent calculus for arithmetic"}
Let $\Phi$ be a set of formulas in negation normal form that contains all literals. Let it be closed under negation, under subformulas in the sense of Gentzen, and under the substitution of terms for variables. A cut is *free* for $\Phi$, or a **free cut**, if its cut formula is not in $\Phi$. The *rank over $\Phi$* of a formula $C$ is $\operatorname{rk}_\Phi(C) = 0$ if $C$ is in $\Phi$. Otherwise it is one more than the largest rank over $\Phi$ of the parts of $C$.
:::

For the calculus of $\mathsf{I}\Sigma_n$ let $\Phi_n$ be the set of all $\Sigma_n$ and $\Pi_n$ formulas. The conditions hold: a part of $\exists y_1 \, \exists y_2 \, A$ is a formula $\exists y_2 \, A[t/y_1]$ of the same class, and formulas without quantifiers are in $\Sigma_n$. For example, let $L$ be $\forall x \, \exists y \, P(x, y)$ with $P$ without quantifiers. $L$ is not in $\Phi_1$, and its rank over $\Phi_1$ is 1. The usual rank $\operatorname{rk}(L)$ counts also what is inside of $P$.

::: theorem thm:frag-free-cut (Free cuts can be removed) {lean="none: Mathlib has no sequent calculus for arithmetic"}

1. Let $\Phi$ be as in @def:frag-free-cut, and let it contain the main formulas of all arithmetic axioms and of all induction rules. Suppose that $\Gamma$ has a derivation of height at most $d$ in which each cut formula has rank at most $\rho$ over $\Phi$. Then $\Gamma$ has a derivation of height at most $2_\rho(d)$ without free cuts. If membership in $\Phi$ is primitive recursive, as for $\Phi_n$, then the new derivation is a primitive recursive function of the first one, and $\mathsf{PRA}$ proves that it is as claimed.
2. Let $n \ge 1$. If $\mathsf{I}\Sigma_n$ proves the sentence $\forall \vec{x} \, B(\vec{x})$ with $B$ in $\Sigma_n$, then it has a derivation in which each formula is in $\Sigma_n$ or $\Pi_n$, or is a part of this $\Pi_{n + 1}$ sentence. All cut formulas are in $\Sigma_n$ or $\Pi_n$.
3. In this case the sequent $B(\vec{x})$, with free variables, has a derivation in which all formulas are in $\Sigma_n$ or $\Pi_n$.
:::

The plan is to go through the proof of @thm:focl-cut-elimination again. Its lemmas follow a formula $C$ upwards to the rules that made it. We only use them for a $C$ outside $\Phi$. Such a formula is never a main formula of an arithmetic axiom or of an induction rule. So the two new kinds of steps carry $C$ along among their side formulas.

::: proof

1. *Substitution and weakening.* In a derivation we may put a term for a free variable, and we may add formulas to all sequents, with the same height and the same ranks of cuts. First give all eigenvariables new names. Then each step remains a step of the same kind, also for the two new rules.

   *Inversion.* Let $\Gamma, C$ have a derivation, and let $C$ be $A \wedge B$ or $\forall x \, A$ and not in $\Phi$. Then $\Gamma, A$ and $\Gamma, B$, or $\Gamma, A[t/x]$ for each $t$, have derivations with the same bounds. The proof is the one of @lem:focl-inversion: replace $C$ in the whole derivation. In an arithmetic axiom or an induction rule, $C$ is a side formula, and we can replace it there. If $t$ contains an eigenvariable, rename this eigenvariable first.

   *Reduction.* Let $\operatorname{rk}_\Phi(C) = \rho \ge 1$. Let $\Gamma, C$ and $\Gamma, \neg C$ have derivations of heights $a$ and $b$ in which all cut formulas have rank less than $\rho$ over $\Phi$. Then $\Gamma$ has one of height at most $a + b$ of the same kind. As in the proof of @lem:focl-reduction, let $C$ be the formula that is a conjunction or begins with $\forall$, and use induction on $b$. There are two new cases for the last step of the derivation of $\Gamma, \neg C$.

   - An arithmetic axiom. Its main formulas are in $\Phi$, so they are in $\Gamma$, and $\Gamma$ is an axiom.
   - An induction rule with the main formulas $\neg A(0)$ and $A(t)$. They are in $\Phi$, so they are in $\Gamma$. The premise lies in $\Gamma, \neg C, \neg A(y), A(S(y))$. Add $\neg A(y)$ and $A(S(y))$ to the derivation of $\Gamma, C$. The induction hypothesis gives $\Gamma, \neg A(y), A(S(y))$ with height at most $a + b - 1$. The same induction rule infers $\Gamma$. Its variable $y$ is not free in $\Gamma$.

   If $\neg C$ is the main formula of a rule for $\vee$ or $\exists$, the new cut has a part of $C$ as its formula. The rank of this part over $\Phi$ is smaller than $\rho$.

   *All free cuts.* Now the proof of @thm:focl-cut-elimination works word for word, with the rank over $\Phi$. It ends when all cut formulas have rank 0, and these are the formulas in $\Phi$. All steps are operations on finite trees, as in @rem:focl-primitive-recursive.

2. By @prop:frag-induction-rule there is a derivation of the sentence. All main formulas of arithmetic axioms and induction rules are in $\Phi_n$. By part 1 there is a derivation without free cuts. Go up from the end. In the rules for the logical signs, a new formula in a premise is a part of the main formula. In a cut or an induction rule it is in $\Phi_n$. And parts of formulas in $\Phi_n$ are in $\Phi_n$.

3. If $\mathsf{I}\Sigma_n$ proves the sentence, it also proves $B(\vec{x})$. Use the proof of part 2 for the sequent $B(\vec{x})$, which is itself in $\Phi_n$.
:::

::: example ex:frag-free-cut (One cut goes and one stays)
Let $L$ be $\forall x \, \exists y \, P(x, y)$ again, and let us derive that $2^5$ exists, from $L$. We derive $L$ by the induction rule: from $\neg \exists y \, P(0, y), \exists y \, P(x, y)$ and a cut with $\exists y \, P(0, y)$ we get $\exists y \, P(x, y)$, and the rule for $\forall$ gives $L$. Then a cut with $\neg L, \exists y \, P(\bar{5}, y)$ ends the proof.

The cut on $L$ is free. Reduction goes up on the side of $\neg L$ and finds the number 5, at which the proof uses $L$. So it puts $\bar{5}$ for $x$ in the derivation of $L$. The cut on $\exists y \, P(0, y)$ is not free, and it stays. @fig:frag-free-cut shows both derivations.
:::

::: figure fig:frag-free-cut {fig=f13-frag-free-cut width=1.0}
The derivation of @ex:frag-free-cut before and after the free cut is removed. The cut on the formula $L$ goes, and the number 5 moves into the induction. The cut on the start of the induction is in both derivations.
:::

## What the theorem costs

The rank $\rho$ of a formula over $\Phi$ has no bound that is good for all proofs. So the bound $2_\rho(d)$ is a tower whose height depends on the proof. For each fixed $\rho$ we need $\rho$ exponentials, but for all proofs together we need the function $\rho \mapsto 2_\rho(d)$. This function is primitive recursive, so $\mathsf{PRA}$ and $\mathsf{I}\Sigma_1$ can prove the theorem for all derivations at once. @sec:frag-consistency uses this. A theory such as $\mathsf{I}\Sigma_0$, where not even $2^x$ is total, cannot follow the proof.

::: pitfall pit:frag-free-cut (Free in which sense?)
We call a cut free or not by the class of its formula. Many books look instead at the place where the cut formula comes from, and call a cut free if the formula comes neither from an axiom nor from an induction. Then one can also remove some cuts on $\Sigma_n$ formulas. We do not need this. Our definition has the advantage that you can see from one formula whether a cut may stay.
:::

::: check chk:frag-free-cut

1. Which of these cut formulas are free for $\Phi_1$: $\exists y \, P(x, y)$, $\neg \exists y \, P(x, y)$, $\exists y \, P(0, y) \wedge \exists y \, P(\bar{1}, y)$?
2. Where does the proof of the theorem use that $\Phi$ is closed under subformulas?
3. The induction rule with the closed term $t = \bar{2}$ can be replaced by cuts. Which ones?
:::
