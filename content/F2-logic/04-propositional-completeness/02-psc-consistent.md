---
title: Consistent sets
---

Completeness says: if $\Gamma \models \varphi$, then $\Gamma \vdash \varphi$. We prove the contrapositive. If $\Gamma \nvdash \varphi$, we must find an assignment that satisfies $\Gamma$ and not $\varphi$, that is, an assignment that satisfies $\Gamma \cup \{\neg \varphi\}$. This section turns the hypothesis $\Gamma \nvdash \varphi$ into a property of the set $\Gamma \cup \{\neg \varphi\}$, the property of being consistent.

## Consistency

::: definition def:psc-consistent (Consistent set)
A **consistent set** of formulas is a set $\Gamma$ with $\Gamma \nvdash \bot$. A set $\Gamma$ with $\Gamma \vdash \bot$ is inconsistent.
:::

::: lean def:psc-consistent
:::

Consistency is a property of derivations, and satisfiability (@def:plf-satisfiable) is a property of assignments. The set $\{p, p \to q, \neg q\}$ is inconsistent: ${\to}\mathrm{E}$ gives $q$ from the first two formulas, and ${\to}\mathrm{E}$ with $\neg q = q \to \bot$ gives $\bot$. The empty set is consistent, since $\bot$ has the value $0$ under each assignment and soundness gives $\nvdash \bot$. The next proposition collects the facts that connect consistency with derivability.

::: proposition prop:psc-consistent-iff (Consistency and derivability)
For each set $\Gamma$ of formulas and each formula $\varphi$:

1. $\Gamma$ is inconsistent if and only if $\Gamma \vdash \psi$ for each formula $\psi$;
2. $\Gamma \nvdash \varphi$ if and only if $\Gamma \cup \{\neg \varphi\}$ is consistent;
3. $\Gamma \cup \{\varphi\}$ is inconsistent if and only if $\Gamma \vdash \neg \varphi$;
4. $\Gamma$ is consistent if and only if each finite subset of $\Gamma$ is consistent.
:::

::: proof
1. If $\Gamma \vdash \bot$, then ${\bot}\mathrm{E}$ gives $\Gamma \vdash \psi$ for each $\psi$. The converse is the case $\psi = \bot$.
2. Suppose that $\Gamma \cup \{\neg \varphi\} \vdash \bot$. Give the open leaves $\neg \varphi$ a new label $n$, as in the proof of @prop:pnd-move-assumption, and apply $\mathrm{RAA}^n$: this gives $\Gamma \vdash \varphi$. Conversely, let $\Gamma \vdash \varphi$. From a derivation of $\varphi$ and the leaf $\neg \varphi$, which is $\varphi \to \bot$, the rule ${\to}\mathrm{E}$ gives $\bot$. So $\Gamma \cup \{\neg \varphi\} \vdash \bot$.
3. By @prop:pnd-move-assumption, $\Gamma \cup \{\varphi\} \vdash \bot$ if and only if $\Gamma \vdash \varphi \to \bot$, and $\varphi \to \bot$ is $\neg \varphi$.
4. If $\Gamma \vdash \bot$, then $\Gamma_0 \vdash \bot$ for a finite $\Gamma_0 \subseteq \Gamma$ by @prop:pnd-finite-assumptions. Conversely, if a finite subset derives $\bot$, then so does $\Gamma$ by weakening (@prop:pnd-weakening).
:::

::: lean prop:psc-consistent-iff
:::

Part 2 is the only place in the proof of completeness where the rule RAA enters. It is the formal form of proof by contradiction: to derive $\varphi$, show that $\neg \varphi$ leads to $\bot$. Without RAA, part 2 fails, and so does completeness for the values $0$ and $1$. By @prop:psc-peirce-not-intuitionistic, the tautology $p \vee \neg p$ has no intuitionistic derivation.

## Satisfiable and consistent

::: corollary cor:psc-satisfiable-consistent (Satisfiable sets are consistent)
Each satisfiable set of formulas is consistent.
:::

::: proof
Let $v$ satisfy $\Gamma$. If $\Gamma \vdash \bot$, then $\Gamma \models \bot$ by @thm:psc-soundness, so $\overline{v}(\bot) = 1$. But $\overline{v}(\bot) = 0$.
:::

::: lean cor:psc-satisfiable-consistent
:::

So the set $\{p_n \to p_{n + 1} : n \in \mathbb{N}\}$ is consistent: the assignment with the value $1$ on each variable satisfies it. Here the infinite set causes no trouble, because one assignment handles all its formulas. The converse of @cor:psc-satisfiable-consistent is the hard direction, and it is the core of completeness.

::: proposition prop:psc-completeness-form (Two forms of completeness)
Suppose that each consistent set of formulas is satisfiable. Then $\Gamma \models \varphi$ implies $\Gamma \vdash \varphi$, for each set $\Gamma$ and each formula $\varphi$.
:::

::: proof
Suppose that $\Gamma \nvdash \varphi$. By part 2 of @prop:psc-consistent-iff, $\Gamma \cup \{\neg \varphi\}$ is consistent, so by the hypothesis some $v$ satisfies it. This $v$ satisfies $\Gamma$ and gives $\varphi$ the value $0$, so $\Gamma \not\models \varphi$.
:::

::: lean prop:psc-completeness-form
:::

The rest of the proof of completeness builds a satisfying assignment for a consistent set $\Gamma$. An assignment decides each variable, and so it decides each formula: for each $\varphi$, it makes $\varphi$ or $\neg \varphi$ true. A consistent set need not decide anything. The set $\{p \vee q\}$ is consistent, but it contains neither $p$ nor $\neg p$, and it does not derive either of them. The next section enlarges a consistent set until it decides each formula, and then the assignment can be read off.

::: check chk:psc-consistent
1. Is $\{p \to q, q \to r, p, \neg r\}$ consistent? Give a derivation or an assignment.
2. Show that $\Gamma \cup \{\varphi\}$ and $\Gamma \cup \{\neg \varphi\}$ cannot both be inconsistent when $\Gamma$ is consistent.
3. Let $\Gamma = \{p_0\} \cup \{p_n \to p_{n + 1} : n \in \mathbb{N}\}$. Which finite subset of $\Gamma$ derives $p_3$?
:::
