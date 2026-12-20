---
title: Derivations as trees
---

This section fixes the shape of a proof. A proof is a tree of formulas. Its leaves are assumptions, its root at the bottom is the conclusion, and each inner node follows by a rule from the nodes directly above it. Some rules remove an assumption from the list of things that the proof depends on, and labels record which assumption each such rule removes.

## Rules

::: definition def:pnd-rule (Inference rule)
An **inference rule** is a scheme
$$ \dfrac{\varphi_1 \quad \dots \quad \varphi_k}{\varphi} $$
in which the formulas $\varphi_1, \dots, \varphi_k$ are the premises and $\varphi$ is the conclusion. The letters in a rule stand for any formulas, and each choice of formulas for them gives an instance of the rule. A rule may discharge an assumption in a premise: then it names a formula $\psi$ for that premise, written as $[\psi]$ above the premise with vertical dots between.
:::

The system of this chapter is **natural deduction**. Its rules are the ten rules of @fig:pnd-rule-chart, and @sec:pnd-and-implies, @sec:pnd-or-negation and @sec:pnd-classical explain them one connective at a time. For each connective there are rules that introduce it, in the left column, and rules that use it, in the right column. The rule ${\to}\mathrm{I}$, for example, reads: if you have derived $\psi$ from the assumption $\varphi$, you may conclude $\varphi \to \psi$, and the assumption $\varphi$ is no longer needed.

::: figure fig:pnd-rule-chart {fig=f2-pnd-rule-chart width=0.95}
The rules of natural deduction. The rules ${\to}\mathrm{I}$, ${\vee}\mathrm{E}$ and RAA discharge assumptions, shown in brackets with a label. Under each assignment that makes the premises true the conclusion is true, where a premise under a discharged assumption $[\alpha]$ counts as $\alpha \to$ premise. The program of the figure checks this for all eight assignments to $\varphi$, $\psi$ and $\chi$.
:::

The formulas are those of @def:plf-formula, with one convention. In this chapter $\neg \varphi$ stands for $\varphi \to \bot$, so that negation needs no rules of its own (@sec:pnd-or-negation).

## Derivations

A derivation must record, for each assumption, whether a rule below it has discharged it. We write a label, a natural number, beside each assumption and beside each rule that discharges. A rule with the label $n$ discharges the assumptions with the label $n$ above it in the premise that the rule names. The label $0$ is for assumptions that stay open.

::: definition def:pnd-derivation (Derivation)
The **derivations** of natural deduction, with the conclusion and the set of open assumptions of each, are defined by induction.

1. For each formula $\varphi$ and each natural number $n$, the tree with the one node $\varphi$ and the label $n$ is a derivation. Its conclusion is $\varphi$, and its set of open assumptions is $\{(\varphi, n)\}$.
2. Let $\dfrac{\varphi_1 \ \dots \ \varphi_k}{\varphi}$ be an instance of a rule, and let $D_i$ be a derivation with the conclusion $\varphi_i$ and the open assumptions $A_i$, for $i = 1, \dots, k$. If the rule discharges, choose a label $n \geq 1$ for it, two labels for ${\vee}\mathrm{E}$. Suppose that for each premise $i$ in which the rule discharges $\psi$ with the label $n$, each pair $(\chi, n)$ in $A_i$ has $\chi = \psi$. Then the tree with the root $\varphi$, the rule and its label under a bar, and the subtrees $D_1, \dots, D_k$ above the bar, is a derivation. Its conclusion is $\varphi$. Its open assumptions are the pairs of $A_1 \cup \dots \cup A_k$, except the pairs $(\psi, n)$ of each premise $i$ in which the rule discharges $\psi$ with the label $n$.
:::

::: definition def:pnd-open-assumption (Open and discharged assumptions)
The leaves of a derivation are its assumptions. An assumption is **discharged** if a rule below it removes its pair in step 2 of @def:pnd-derivation, and open otherwise. We write a discharged assumption $\varphi$ with the label $n$ as $[\varphi]^n$, and an open one as $\varphi$.
:::

The condition in step 2 rules out one fault: a rule with the label $n$ cannot meet an open assumption with the label $n$ and a different formula. The condition allows two things that may look odd. A rule may discharge several assumptions at once, if they carry the same formula and label. And a rule may discharge nothing, if no assumption with its label is open in that premise. Both happen in @fig:pnd-discharge.

::: figure fig:pnd-discharge {fig=f2-pnd-discharge width=0.95}
Left: the assumption $p$ has the label 1, and the rule ${\to}\mathrm{I}^1$ discharges it. The assumption $q$ has no rule with its label below it, so it stays open, and the tree derives $p \to (p \wedge q)$ from $q$. Right: the rule ${\to}\mathrm{I}^2$ discharges nothing, since no assumption carries the label 2, and ${\to}\mathrm{I}^1$ discharges $p$. The tree has no open assumptions.
:::

## Derivability

::: definition def:pnd-derivable (Derivable)
Let $\Gamma$ be a set of formulas and $\varphi$ a formula. Then $\varphi$ is **derivable** from $\Gamma$, written $\Gamma \vdash \varphi$, if there is a derivation with the conclusion $\varphi$ whose open assumptions all have their formulas in $\Gamma$. We write $\vdash \varphi$ when $\Gamma$ is empty, and $\varphi_1, \dots, \varphi_m \vdash \varphi$ for $\{\varphi_1, \dots, \varphi_m\} \vdash \varphi$.
:::

::: lean def:pnd-derivable
:::

The set $\Gamma$ may be infinite, and the derivation need not use all of it. The symbol $\vdash$ is read "derives" or "proves". It is the counterpart of $\models$ of @def:plf-consequence: $\Gamma \models \varphi$ is about truth assignments, and $\Gamma \vdash \varphi$ is about trees. Chapter 4 proves that the two relations are equal.

::: example ex:pnd-discharge (Reading the two trees)
In the left tree of @fig:pnd-discharge, the open assumptions are $\{(q, 0)\}$, so $q \vdash p \to (p \wedge q)$. The derivation in step 2 for ${\wedge}\mathrm{I}$ has the open assumptions $\{(p, 1), (q, 0)\}$, and the rule ${\to}\mathrm{I}$ with the label 1 discharges $p$ in its premise. The pair $(p, 1)$ has the formula $p$, as the condition needs. In the right tree, $\vdash p \to (q \to p)$. The rule ${\to}\mathrm{I}^2$ discharges nothing, and the pair $(p, 1)$ reaches the bottom rule ${\to}\mathrm{I}^1$, which discharges $p$. If the leaf had the label 2, the rule ${\to}\mathrm{I}^2$, which discharges $q$, would meet the pair $(p, 2)$ with $p \ne q$, and the tree would not be a derivation.
:::

The tree of @fig:pnd-opening has the open assumptions $\emptyset$, so $\vdash (p \to q) \to (\neg q \to \neg p)$. If we cut off its last step, the tree that remains has the open assumption $(p \to q, 3)$, so $p \to q \vdash \neg q \to \neg p$. The same tree shows a statement about each formula: we may replace $p$ and $q$ by any formulas $\varphi$ and $\psi$, since each step stays an instance of its rule. So $\vdash (\varphi \to \psi) \to (\neg \psi \to \neg \varphi)$ for all formulas $\varphi$ and $\psi$.

::: check chk:pnd-trees
1. Is the one-node tree $p$ with the label 0 a derivation? What does it show?
2. The tree $\dfrac{p \quad q}{p \wedge q}\ {\wedge}\mathrm{I}$ has the labels 0 on both leaves. Which statements $\Gamma \vdash p \wedge q$ does it show?
3. In the left tree of @fig:pnd-discharge, give the leaf $q$ the label 1. Is the result a derivation?
:::
