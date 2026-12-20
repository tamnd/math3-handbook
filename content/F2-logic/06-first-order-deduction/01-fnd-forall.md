---
title: Rules for the universal quantifier
---

In F1 we use a statement "for all $x$, $P(x)$" by applying it to an object: if all numbers have a property, then $7$ has it. We prove such a statement by taking an arbitrary $x$ and proving $P(x)$ for it. This section turns the two moves into rules. The formulas in the rules are formulas of a first-order language $\mathcal{L}$, as in Chapter 5, and the rules of Chapter 3 stay as they are.

::: definition def:fnd-forall-rules (Rules for the universal quantifier)
Let $\varphi$ be a formula, $x$ a variable and $t$ a term.

1. The rule ${\forall}\mathrm{E}$ infers $\varphi[t/x]$ from $\forall x \, \varphi$, for each term $t$ that is substitutable for $x$ in $\varphi$.
2. The rule ${\forall}\mathrm{I}$ infers $\forall x \, \varphi$ from $\varphi$, if $x$ is not free in any open assumption of the derivation of the premise $\varphi$.

$$ \dfrac{\forall x \, \varphi}{\varphi[t/x]}\ {\forall}\mathrm{E} \qquad \dfrac{\varphi}{\forall x \, \varphi}\ {\forall}\mathrm{I} $$
Neither rule discharges an assumption.
:::

::: lean def:fnd-forall-rules
:::

The rule ${\forall}\mathrm{E}$ is the first part of @cor:fol-instance read as a rule. Its condition is needed. In the language $\{<\}$, the term $y$ is not substitutable for $x$ in $\exists y \, (x < y)$, and the formula $(\exists y \, (x < y))[y/x]$ of a careless replacement would be $\exists y \, (y < y)$. From the true sentence $\forall x \, \exists y \, (x < y)$ about the natural numbers we would then infer the false $\exists y \, (y < y)$. To use ${\forall}\mathrm{E}$ with such a term, first rename the bound variable: $\forall x \, \exists z \, (x < z)$ is derivable from $\forall x \, \exists y \, (x < y)$ (@prop:fnd-renaming), and $y$ is substitutable for $x$ in it.

The rule ${\forall}\mathrm{I}$ needs a condition of a new kind, a condition on the whole derivation above the step.

::: definition def:fnd-eigenvariable (Eigenvariable condition)
In a step of ${\forall}\mathrm{I}$ from $\varphi$ to $\forall x \, \varphi$, the variable $x$ is the *eigenvariable* of the step. The **eigenvariable condition** of the step says that $x$ is not free in any open assumption of the derivation of $\varphi$. The rule ${\exists}\mathrm{E}$ of @sec:fnd-exists has a condition of the same kind, also called the eigenvariable condition.
:::

::: lean def:fnd-eigenvariable
:::

The condition is the formal form of "arbitrary". An open assumption in which $x$ is free says something about $x$, so $x$ is not arbitrary while the assumption is in force. The condition looks only at the assumptions that are open in the derivation of the premise. An assumption that a rule above the step discharges does not count, and an assumption that a rule below the step discharges does count.

::: example ex:fnd-forall-and (A conjunction under a quantifier)
@fig:fnd-opening derives $\vdash \forall x \, (P(x) \wedge Q(x)) \to \forall x \, P(x)$. The step ${\forall}\mathrm{E}$ uses the term $x$ itself, with $\varphi[x/x] = \varphi$. At the step ${\forall}\mathrm{I}$ the only open assumption is $\forall x \, (P(x) \wedge Q(x))$, and $x$ is bound in it. So the condition holds, although the rule ${\to}\mathrm{I}^1$ below discharges this assumption later.
:::

::: example ex:fnd-swap (Two universal quantifiers commute)
$\forall x \, \forall y \, R(x, y) \vdash \forall y \, \forall x \, R(x, y)$:
$$ \dfrac{\dfrac{\dfrac{\dfrac{\forall x \, \forall y \, R(x, y)}{\forall y \, R(x, y)}\ {\forall}\mathrm{E}}{R(x, y)}\ {\forall}\mathrm{E}}{\forall x \, R(x, y)}\ {\forall}\mathrm{I}}{\forall y \, \forall x \, R(x, y)}\ {\forall}\mathrm{I} $$
The two steps of ${\forall}\mathrm{E}$ use the terms $x$ and $y$. The open assumption is a sentence, so both steps of ${\forall}\mathrm{I}$ meet their condition.
:::

## A faulty derivation

@fig:fnd-faulty-forall shows what goes wrong without the condition. The first step of ${\forall}\mathrm{I}$ concludes $\forall x \, P(x)$ from $P(x)$, while $P(x)$ is an open assumption. This is the argument "assume that $x$ has the property $P$; since $x$ was arbitrary, each element has $P$". The rest of the tree is correct, and it ends with the sentence $\forall x \, (P(x) \to \forall x \, P(x))$. This sentence is false in the structure with the universe $\{0, 1\}$ and $P = \{0\}$: for $x = 0$ the part $P(0)$ is true and $\forall x \, P(x)$ is false.

::: figure fig:fnd-faulty-forall {fig=f2-fnd-faulty-forall width=0.95}
Left: a tree that breaks the eigenvariable condition. At the step ${\forall}\mathrm{I}$ in colour, the assumption $P(x)$ is open and $x$ is free in it. The second step of ${\forall}\mathrm{I}$, at the bottom, is correct, since no assumption is open there. Right: a structure with two elements in which the conclusion is false; the filled element is in $P$.
:::

So a calculus without the condition would derive a sentence that some structure makes false. The soundness theorem of @sec:fnd-soundness shows that the calculus with the condition derives no such sentence. A free variable in a derivation stands for one fixed but unknown element, as a name in a proof does. Only when no open assumption speaks about it may we conclude that the claim holds for all elements.

A step of ${\forall}\mathrm{I}$ may also quantify a variable that is not free in the premise. From $P(c)$ the rule gives $\forall x \, P(c)$, which says the same as $P(c)$ in each structure. The condition holds as long as $x$ is not free in the open assumptions, and here $x$ may occur in no formula at all.

::: check chk:fnd-forall
1. Derive $\vdash \forall x \, P(x) \to P(f(c))$, and say which term ${\forall}\mathrm{E}$ uses.
2. Is this tree a derivation, and from which assumptions? $\dfrac{\dfrac{\forall x \, R(x, x)}{R(y, y)}\ {\forall}\mathrm{E}}{\forall y \, R(y, y)}\ {\forall}\mathrm{I}$
3. Why does ${\forall}\mathrm{E}$ not give $\exists y \, R(y, y)$ from $\forall x \, \exists y \, R(x, y)$?
:::
