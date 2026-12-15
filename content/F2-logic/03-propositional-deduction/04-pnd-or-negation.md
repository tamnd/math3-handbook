---
title: Disjunction, falsum and negation
---

## Disjunction

To prove "$A$ or $B$", it is enough to prove one of the two. To use "$A$ or $B$" for a goal $C$, we prove $C$ twice: once under the assumption $A$, and once under the assumption $B$. This is [[proof-by-cases|proof by cases]] of F1. The rule ${\vee}\mathrm{E}$ has three premises: the disjunction, a derivation of $\chi$ from the first case, and a derivation of $\chi$ from the second. It discharges the two cases with two labels.
$$ \dfrac{\varphi}{\varphi \vee \psi}\ {\vee}\mathrm{I} \qquad \dfrac{\psi}{\varphi \vee \psi}\ {\vee}\mathrm{I} \qquad \dfrac{\varphi \vee \psi \quad \begin{matrix} [\varphi]^{m} \\ \vdots \\ \chi \end{matrix} \quad \begin{matrix} [\psi]^{n} \\ \vdots \\ \chi \end{matrix}}{\chi}\ {\vee}\mathrm{E}^{m, n} $$
The label $m$ discharges $\varphi$ in the second premise only, and $n$ discharges $\psi$ in the third premise only. An assumption $\varphi$ in the first premise is not discharged by this step.

::: example ex:pnd-or-cases (A proof by cases)
@fig:pnd-or-elim derives $p$ from $(p \wedge q) \vee (p \wedge r)$. In each case, ${\wedge}\mathrm{E}$ gives $p$, and ${\vee}\mathrm{E}^{1, 2}$ joins the two cases. The open assumptions are $\{((p \wedge q) \vee (p \wedge r), 0)\}$.
:::

::: figure fig:pnd-or-elim {fig=f2-pnd-or-elim width=0.7}
A proof by cases. The disjunction stands on the left. Each case has its own branch, with its own assumption and label, and ends with the same formula $p$. The rule ${\vee}\mathrm{E}^{1, 2}$ discharges $[p \wedge q]^1$ in the first branch and $[p \wedge r]^2$ in the second.
:::

::: example ex:pnd-or-commute (Disjunction commutes)
$$ \dfrac{p \vee q \quad \dfrac{[p]^1}{q \vee p}\ {\vee}\mathrm{I} \quad \dfrac{[q]^2}{q \vee p}\ {\vee}\mathrm{I}}{q \vee p}\ {\vee}\mathrm{E}^{1, 2} $$
So $p \vee q \vdash q \vee p$. The second ${\vee}\mathrm{I}$ uses the left form of the rule and the first uses the right form.
:::

## Falsum

The formula $\bot$ is false under each assignment, and no rule introduces it. We reach $\bot$ by elimination rules, most often by ${\to}\mathrm{E}$ from $\varphi$ and $\varphi \to \bot$. To use $\bot$, we may conclude any formula:
$$ \dfrac{\bot}{\varphi}\ {\bot}\mathrm{E} $$
This rule is called ex falso: from a contradiction, anything follows. It is sound, since no assignment makes the premise true.

## Negation and equivalence

We read $\neg \varphi$ as $\varphi \to \bot$. Then negation needs no new rules. To prove $\neg \varphi$, assume $\varphi$ and derive $\bot$: this is ${\to}\mathrm{I}$, and some books call it ${\neg}\mathrm{I}$. From $\neg \varphi$ and $\varphi$ we get $\bot$ by ${\to}\mathrm{E}$, also called ${\neg}\mathrm{E}$. The reading agrees with the tables, since $\varphi \to \bot$ and $\neg \varphi$ have the same value under each assignment. In the same way, $\varphi \leftrightarrow \psi$ stands for $(\varphi \to \psi) \wedge (\psi \to \varphi)$, so its rules are those of $\wedge$ and $\to$.

::: example ex:pnd-negation (Three derivations with negation)
1. $\vdash \varphi \to \neg \neg \varphi$. Assume $[\varphi]^1$ and $[\neg \varphi]^2$; ${\to}\mathrm{E}$ gives $\bot$; ${\to}\mathrm{I}^2$ gives $\neg \neg \varphi$, and ${\to}\mathrm{I}^1$ gives the formula.
2. $\neg \varphi \vdash \varphi \to \psi$. From $[\varphi]^1$ and $\neg \varphi$ get $\bot$ by ${\to}\mathrm{E}$, then $\psi$ by ${\bot}\mathrm{E}$, then $\varphi \to \psi$ by ${\to}\mathrm{I}^1$.
3. $\vdash \neg (\varphi \wedge \neg \varphi)$. From $[\varphi \wedge \neg \varphi]^1$ get $\varphi$ and $\neg \varphi$ by ${\wedge}\mathrm{E}$, then $\bot$ by ${\to}\mathrm{E}$, then the formula by ${\to}\mathrm{I}^1$.
:::

The derivation of @fig:pnd-opening is a derivation with negation of this kind: from $p \to q$ and $\neg q$ it derives $\neg p$, by the assumption $p$ and two steps of ${\to}\mathrm{E}$. This is the contrapositive of F1 (@prop:contrapositive) in one direction.

::: example ex:pnd-de-morgan-or (A De Morgan law)
$\neg (\varphi \vee \psi) \vdash \neg \varphi \wedge \neg \psi$. For $\neg \varphi$: from $[\varphi]^1$ get $\varphi \vee \psi$ by ${\vee}\mathrm{I}$, then $\bot$ with $\neg (\varphi \vee \psi)$ by ${\to}\mathrm{E}$, then $\neg \varphi$ by ${\to}\mathrm{I}^1$. In the same way we get $\neg \psi$, and ${\wedge}\mathrm{I}$ joins them:
$$ \dfrac{\dfrac{\dfrac{\neg (\varphi \vee \psi) \quad \dfrac{[\varphi]^1}{\varphi \vee \psi}\ {\vee}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\neg \varphi}\ {\to}\mathrm{I}^1 \qquad \dfrac{\dfrac{\neg (\varphi \vee \psi) \quad \dfrac{[\psi]^2}{\varphi \vee \psi}\ {\vee}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\neg \psi}\ {\to}\mathrm{I}^2}{\neg \varphi \wedge \neg \psi}\ {\wedge}\mathrm{I} $$
The other three laws of De Morgan are in @prop:pnd-de-morgan. One of them needs the rule of @sec:pnd-classical.
:::

::: check chk:pnd-or-negation
1. Derive $p \vdash \neg \neg (p \vee q)$.
2. Derive $\varphi \vee \psi, \neg \varphi \vdash \psi$. Which rule handles the case $\varphi$?
3. In ${\vee}\mathrm{E}^{1, 1}$, both cases use the label 1. Is that allowed by @def:pnd-derivation?
:::
