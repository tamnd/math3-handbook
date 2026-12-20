---
title: Derived rules
---

So far we have built single derivations. This section proves facts about all derivations at once. We may add assumptions, we may put one derivation in place of an assumption of another, and we may use derived rules as if they were rules of the system. The tool is induction on derivations.

## Induction on derivations

::: lemma lem:pnd-induction-derivations (Induction on derivations)
Let $P$ be a property of derivations. Suppose that $P$ holds for each derivation with one node. Suppose also that for each rule, if $P$ holds for the derivations $D_1, \dots, D_k$ of its premises, then $P$ holds for the derivation that step 2 of @def:pnd-derivation builds from them. Then $P$ holds for each derivation.
:::

::: proof
By strong induction on the number of nodes. A derivation $D$ with one node has $P$. A larger derivation is built by step 2 from derivations $D_1, \dots, D_k$ with fewer nodes, which have $P$ by the hypothesis of the induction, so $D$ has $P$.
:::

::: lean lem:pnd-induction-derivations
:::

This is the same principle as induction on formulas (@thm:plf-induction-formulas), and it has the same reason: the derivations form the smallest set that contains the one-node trees and is closed under the rules. The first use is a remark on labels. Let $D$ be a derivation and $(\varphi, n)$ an open assumption of it. Give each leaf that carries this pair the label $0$ instead. By induction on $D$, the result is a derivation with the same conclusion, whose open assumptions are those of $D$ with $(\varphi, n)$ replaced by $(\varphi, 0)$. The condition of step 2 only looks at pairs whose label is the label of the rule, and $0$ is never such a label. So we may assume, when it helps, that all open assumptions have the label $0$.

::: proposition prop:pnd-weakening (Weakening)
If $\Gamma \vdash \varphi$ and $\Gamma \subseteq \Delta$, then $\Delta \vdash \varphi$.
:::

::: proof
A derivation of $\varphi$ whose open assumptions have their formulas in $\Gamma$ has them in $\Delta$.
:::

::: lean prop:pnd-weakening
:::

::: proposition prop:pnd-finite-assumptions (Finitely many assumptions)
If $\Gamma \vdash \varphi$, then $\Gamma_0 \vdash \varphi$ for a finite subset $\Gamma_0$ of $\Gamma$.
:::

::: proof
By @lem:pnd-induction-derivations, each derivation has finitely many leaves. Let $\Gamma_0$ be the set of the formulas of the open assumptions of a derivation of $\varphi$ from $\Gamma$.
:::

::: lean prop:pnd-finite-assumptions
:::

@prop:pnd-finite-assumptions has no counterpart in the tables that is as easy. The statement "if $\Gamma \models \varphi$, then $\Gamma_0 \models \varphi$ for a finite $\Gamma_0 \subseteq \Gamma$" is the compactness theorem of Chapter 4, and its proof there goes through completeness and @prop:pnd-finite-assumptions.

## Cut

::: proposition prop:pnd-cut (Cut)
If $\Gamma \vdash \varphi$ and $\Delta \cup \{\varphi\} \vdash \psi$, then $\Gamma \cup \Delta \vdash \psi$.
:::

::: proof
Let $D$ derive $\varphi$ from $\Gamma$, with all open assumptions labelled $0$, and let $E$ derive $\psi$ from $\Delta \cup \{\varphi\}$. Replace each open leaf of $E$ with the formula $\varphi$ by a copy of $D$, as in @fig:pnd-cut. We show by induction on $E$ that the result $E'$ is a derivation of $\psi$, whose open assumptions are those of $E$ without the leaves $\varphi$, together with those of $D$. A leaf of $E$ either stays or becomes $D$. At a step of $E$, the premises are derivations by the hypothesis of the induction, and the condition of step 2 holds. The pairs that the copies of $D$ add have the label $0$, so no rule of $E$ discharges them, and the condition does not look at them. The other pairs are those of $E$. So the open assumptions of $E'$ have their formulas in $\Gamma \cup \Delta$.
:::

::: lean prop:pnd-cut
:::

::: figure fig:pnd-cut {fig=f2-pnd-cut width=0.95}
A cut. The leaf $p$ of the derivation of $p \wedge r$ from $p$ and $r$ is replaced by the derivation of $p$ from $p \wedge q$. The result derives $p \wedge r$ from $p \wedge q$ and $r$.
:::

The labels inside $D$ cause no trouble: they belong to rules inside $D$, and they are discharged before the pairs of $D$ reach $E$. The open labels of $D$ could be caught by a rule of $E$ with the same label, which is why the proof first sets them to $0$. @fig:pnd-cut shows a small case. The derivation $E'$ can be larger than $D$ and $E$ together: $D$ is copied once for each leaf $\varphi$ of $E$.

::: proposition prop:pnd-move-assumption (Moving an assumption)
For each set $\Gamma$ and all formulas $\varphi$ and $\psi$: $\Gamma \cup \{\varphi\} \vdash \psi$ if and only if $\Gamma \vdash \varphi \to \psi$.
:::

::: proof
Let $D$ derive $\psi$ from $\Gamma \cup \{\varphi\}$. Choose a label $n \geq 1$ that occurs nowhere in $D$, and give each open leaf $\varphi$ the label $n$. As in the remark on labels, the result is a derivation, and no rule of it has the label $n$, so these leaves are still open. Then ${\to}\mathrm{I}^n$ discharges all of them and gives $\varphi \to \psi$ from $\Gamma$. Conversely, from a derivation of $\varphi \to \psi$ from $\Gamma$ and the new leaf $\varphi$, the rule ${\to}\mathrm{E}$ gives $\psi$ from $\Gamma \cup \{\varphi\}$.
:::

::: lean prop:pnd-move-assumption
:::

@prop:pnd-move-assumption is the counterpart of the semantic deduction of Chapter 1 (@prop:plf-semantic-deduction). Repeated, it gives $\varphi_1, \dots, \varphi_m \vdash \psi$ if and only if $\vdash \varphi_1 \to (\varphi_2 \to \dots (\varphi_m \to \psi) \dots)$.

## Derived rules

A rule $\dfrac{\varphi_1 \ \dots \ \varphi_k}{\varphi}$ that does not discharge is a derived rule if $\varphi_1, \dots, \varphi_k \vdash \varphi$ for each instance. By @prop:pnd-cut, used $k$ times, a derived rule can be used in derivations as if it were a rule of the system: it is a shorthand for its derivation. Here are three, with the derivations of @sec:pnd-or-negation and @sec:pnd-classical behind them:
$$ \dfrac{\varphi \to \psi \quad \neg \psi}{\neg \varphi}\ \mathrm{MT} \qquad \dfrac{\varphi}{\neg \neg \varphi}\ {\neg\neg}\mathrm{I} \qquad \dfrac{\neg \neg \varphi}{\varphi}\ {\neg\neg}\mathrm{E} $$
The first, modus tollens, is the tree of @fig:pnd-opening without its last two steps. The first two are intuitionistic, and the third needs RAA.

::: proposition prop:pnd-de-morgan (De Morgan's laws)
For all formulas $\varphi$ and $\psi$:

1. $\neg (\varphi \vee \psi) \vdash_{\mathrm{i}} \neg \varphi \wedge \neg \psi$ and $\neg \varphi \wedge \neg \psi \vdash_{\mathrm{i}} \neg (\varphi \vee \psi)$;
2. $\neg \varphi \vee \neg \psi \vdash_{\mathrm{i}} \neg (\varphi \wedge \psi)$;
3. $\neg (\varphi \wedge \psi) \vdash \neg \varphi \vee \neg \psi$.
:::

::: proof
The first part of 1 is @ex:pnd-de-morgan-or. For the second, assume $[\varphi \vee \psi]^1$. In the case $[\varphi]^2$, ${\wedge}\mathrm{E}$ gives $\neg \varphi$ from the assumption $\neg \varphi \wedge \neg \psi$, and ${\to}\mathrm{E}$ gives $\bot$; the case $[\psi]^3$ is the same. Then ${\vee}\mathrm{E}^{2, 3}$ gives $\bot$, and ${\to}\mathrm{I}^1$ gives $\neg (\varphi \vee \psi)$.

For 2, assume $[\varphi \wedge \psi]^1$. In the case $[\neg \varphi]^2$, get $\varphi$ by ${\wedge}\mathrm{E}$ and $\bot$ by ${\to}\mathrm{E}$; the case $[\neg \psi]^3$ is the same. ${\vee}\mathrm{E}^{2, 3}$ on $\neg \varphi \vee \neg \psi$ gives $\bot$, and ${\to}\mathrm{I}^1$ gives $\neg (\varphi \wedge \psi)$.

For 3, assume $[\neg (\neg \varphi \vee \neg \psi)]^1$. From $[\neg \varphi]^2$ get $\neg \varphi \vee \neg \psi$ by ${\vee}\mathrm{I}$, then $\bot$ with assumption 1, and $\varphi$ by $\mathrm{RAA}^2$. In the same way, with $[\neg \psi]^3$ and $\mathrm{RAA}^3$, get $\psi$. Then ${\wedge}\mathrm{I}$ gives $\varphi \wedge \psi$, and with $\neg (\varphi \wedge \psi)$ the rule ${\to}\mathrm{E}$ gives $\bot$. Finally $\mathrm{RAA}^1$ gives $\neg \varphi \vee \neg \psi$.
:::

::: lean prop:pnd-de-morgan
:::

The derivation for part 3 uses RAA three times, and RAA cannot be avoided: $\neg (p \wedge q) \nvdash_{\mathrm{i}} \neg p \vee \neg q$. The table of three values of Chapter 4 does not show this, and a proof uses the Kripke models of intuitionistic logic [@vandalen2013]. The tables of F1 do not see the difference, since both sides of each law have the same table (@prop:de-morgan-logic).

::: check chk:pnd-derived-rules
1. Write the derivation of the rule MT with the leaves $\varphi \to \psi$ and $\neg \psi$.
2. Use @prop:pnd-move-assumption to show that $\vdash \varphi \to (\psi \to \varphi \wedge \psi)$ from $\varphi, \psi \vdash \varphi \wedge \psi$.
3. If $\Gamma \vdash \varphi$ for an infinite $\Gamma$, does it follow that $\Gamma_0 \vdash \varphi$ for some $\Gamma_0$ with at most ten formulas?
:::
