---
title: The reflection principle
---

ZFC cannot prove that some stage $V_\alpha$ is a model of all of ZFC, unless ZFC is inconsistent, by the argument of Section 10.5. But each single statement that is true in $V$ is true in many stages. This is the **reflection principle**, and we now make it precise.

::: definition def:cum-reflects (A class reflects a formula)
Let $M$ be a class and let $\varphi(x_1, \dots, x_n)$ be a formula. The class $M$ *reflects* $\varphi$ if, for all $a_1, \dots, a_n \in M$,
$$
\varphi^M(a_1, \dots, a_n) \iff \varphi(a_1, \dots, a_n) .
$$ {#eq:cum-reflects}
:::

So $M$ reflects $\varphi$ when $\varphi$ has the same truth value in $M$ as in $V$, for each choice of the parameters in $M$. A transitive class reflects each formula whose quantifiers are all bounded, as $\exists y \in x$. For example, each $V_\alpha$ reflects "$x \subseteq y$" and "$x$ is transitive". The stage $V_{\omega + 1}$ does not reflect "$x$ has a power set": the formula is true of $\omega$ in $V$, but $\mathcal{P}(\omega)$ is not in $V_{\omega + 1}$.

::: theorem thm:cum-reflection (The reflection principle)
Let $\varphi_1, \dots, \varphi_k$ be formulas. For each ordinal $\beta$ there is a limit ordinal $\alpha > \beta$ such that $V_\alpha$ reflects each $\varphi_i$.
:::

This is a schema: one theorem of ZF for each finite list of formulas. It is not one statement about all formulas, and @cor:cum-not-finite shows that it cannot be.

::: proof
We may add to the list all the subformulas of the $\varphi_i$, and we may write $\forall$ as $\neg \exists \neg$. So the list is closed under subformulas, and its only quantifier is $\exists$.

For each formula $\exists y\, \psi(\bar x, y)$ in the list and each tuple $\bar x$, let $f_\psi(\bar x)$ be the least ordinal $\gamma$ such that, if some $y$ has $\psi(\bar x, y)$, then some $y \in V_\gamma$ has it. It exists by @thm:cum-foundation-hierarchy. For an ordinal $\delta$, let $g(\delta)$ be the least ordinal above $\delta$ and above $f_\psi(\bar x)$ for each $\psi$ in the list and each tuple $\bar x$ from $V_\delta$. It exists by replacement, since $V_\delta$ is a set. Let $\beta_0 = \beta$ and $\beta_{m+1} = g(\beta_m)$, and let $\alpha = \sup_m \beta_m$. Then $\alpha > \beta$ is a limit ordinal.

The stage $V_\alpha$ has this closing-off property: if $\bar x \in V_\alpha$ and some $y$ has $\psi(\bar x, y)$, then some $y \in V_\alpha$ has it. Indeed $\bar x$ lies in some $V_{\beta_m}$, and a witness lies in $V_{\beta_{m+1}} \subseteq V_\alpha$.

Now prove @eq:cum-reflects by induction on the formulas of the list. Atomic formulas mean the same in $V_\alpha$ and in $V$, and the steps for $\neg$ and $\wedge$ are direct. Let $\varphi = \exists y\, \psi$, with $\bar x \in V_\alpha$. If $\varphi^{V_\alpha}(\bar x)$, then some $y \in V_\alpha$ has $\psi^{V_\alpha}(\bar x, y)$, so $\psi(\bar x, y)$ by the induction, and $\varphi(\bar x)$. If $\varphi(\bar x)$, then by the closing-off property some $y \in V_\alpha$ has $\psi(\bar x, y)$, so $\psi^{V_\alpha}(\bar x, y)$ by the induction, and $\varphi^{V_\alpha}(\bar x)$.
:::

The proof gives more than one $\alpha$. Each limit $\alpha$ with $g(\delta) < \alpha$ for all $\delta < \alpha$ has the closing-off property. These $\alpha$ form a class that is closed and unbounded in the ordinals, like the clubs of Chapter 9. @fig:cum-reflection draws such a club of stages.

::: figure fig:cum-reflection {fig=f3-cum-reflection width=0.85}
A formula $\varphi$ reflected at a club of stages. The ordinals run to the right. Each sequence $\beta_0 < \beta_1 < \beta_2 < \dots$ of the proof climbs to a limit $\alpha$, in colour, and $V_\alpha$ reflects $\varphi$. The limits of such stages reflect $\varphi$ as well.
:::

::: corollary cor:cum-not-finite (ZFC has no finite set of axioms)
If ZFC is consistent, then no finite list of theorems of ZFC proves all the axioms of ZFC.
:::

::: proof
Suppose that $\sigma$ is the conjunction of a finite list of theorems of ZFC, and that $\sigma$ proves each axiom of ZFC. Apply @thm:cum-reflection to $\sigma$: ZFC proves that some $V_\alpha$ reflects $\sigma$. Since $\sigma$ is true, ZFC proves that $\sigma$ is true in $V_\alpha$. A model of $\sigma$ is a model of ZFC, and ZFC proves this fact. So ZFC proves that the set $V_\alpha$ is a model of ZFC, and so that ZFC is consistent. By @thm:inc-second, ZFC is inconsistent.
:::

So the axiom schemas of separation and replacement cannot be replaced by finitely many of their cases.

::: check chk:cum-reflection
1. Does $V_\omega$ reflect the formula "$x$ has a member"? Does it reflect "there is an infinite set"?
2. Let $\varphi$ be "for each $x$, the power set of $x$ exists". Is $\varphi$ true in $V_{\omega + \omega}$? Does $V_{\omega + \omega}$ reflect $\varphi$?
3. Why does the proof of @cor:cum-not-finite not show that ZFC proves the consistency of ZFC?
:::
