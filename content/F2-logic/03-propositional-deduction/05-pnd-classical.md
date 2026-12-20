---
title: Classical reasoning
---

The rules of @sec:pnd-and-implies and @sec:pnd-or-negation do not derive each tautology. They give $\neg \neg (p \vee \neg p)$, as we shall see, but not $p \vee \neg p$. The missing rule is [[proof-by-contradiction|proof by contradiction]] of F1: to prove $A$, assume "not $A$" and derive a contradiction.

## The rule RAA

The rule **reductio ad absurdum**, RAA for short, derives $\varphi$ from a derivation of $\bot$ from the assumption $\neg \varphi$, and discharges that assumption:
$$ \dfrac{\begin{matrix} [\neg \varphi]^{n} \\ \vdots \\ \bot \end{matrix}}{\varphi}\ \mathrm{RAA}^{n} $$
Compare it with ${\to}\mathrm{I}$ applied to the same premise: that rule gives $\neg \varphi \to \bot$, which is $\neg \neg \varphi$. RAA goes one step further, from $\neg \neg \varphi$ to $\varphi$. The rule ${\bot}\mathrm{E}$ is the case of RAA that discharges nothing. @fig:pnd-rule-chart puts RAA in the row of $\bot$, but it is not an introduction rule for any connective.

::: proposition prop:pnd-excluded-middle (Excluded middle)
For each formula $\varphi$, $\vdash \varphi \vee \neg \varphi$.
:::

::: proof
Assume $[\neg (\varphi \vee \neg \varphi)]^1$. From $[\varphi]^2$ get $\varphi \vee \neg \varphi$ by ${\vee}\mathrm{I}$, and with assumption 1 get $\bot$ by ${\to}\mathrm{E}$. So $\neg \varphi$ by ${\to}\mathrm{I}^2$, and $\varphi \vee \neg \varphi$ by ${\vee}\mathrm{I}$. With assumption 1 again we get $\bot$, and $\mathrm{RAA}^1$ gives $\varphi \vee \neg \varphi$. The left tree of @fig:pnd-raa is this derivation for $\varphi = p$.
:::

::: lean prop:pnd-excluded-middle
:::

::: figure fig:pnd-raa {fig=f2-pnd-raa width=0.95}
Two trees with the same upper part, which derives $\bot$ from the assumption $\neg (p \vee \neg p)$. Left: RAA ends the tree with $p \vee \neg p$. Right: ${\to}\mathrm{I}$ ends it with $\neg \neg (p \vee \neg p)$. The right tree uses no RAA.
:::

::: proposition prop:pnd-double-negation (Double negation)
For each formula $\varphi$, $\vdash \neg \neg \varphi \to \varphi$.
:::

::: proof
$$ \dfrac{\dfrac{\dfrac{[\neg \neg \varphi]^1 \quad [\neg \varphi]^2}{\bot}\ {\to}\mathrm{E}}{\varphi}\ \mathrm{RAA}^2}{\neg \neg \varphi \to \varphi}\ {\to}\mathrm{I}^1 $$
:::

::: lean prop:pnd-double-negation
:::

::: proposition prop:pnd-peirce (Peirce's law)
For all formulas $\varphi$ and $\psi$, $\vdash ((\varphi \to \psi) \to \varphi) \to \varphi$.
:::

::: proof
Assume $[(\varphi \to \psi) \to \varphi]^1$ and $[\neg \varphi]^2$. From $[\varphi]^3$ and $[\neg \varphi]^2$ get $\bot$, then $\psi$ by ${\bot}\mathrm{E}$, then $\varphi \to \psi$ by ${\to}\mathrm{I}^3$. With assumption 1, ${\to}\mathrm{E}$ gives $\varphi$, and with assumption 2 it gives $\bot$. Then $\mathrm{RAA}^2$ gives $\varphi$, and ${\to}\mathrm{I}^1$ gives the formula:
$$ \dfrac{\dfrac{\dfrac{[\neg \varphi]^2 \quad \dfrac{[(\varphi \to \psi) \to \varphi]^1 \quad \dfrac{\dfrac{\dfrac{[\neg \varphi]^2 \quad [\varphi]^3}{\bot}\ {\to}\mathrm{E}}{\psi}\ {\bot}\mathrm{E}}{\varphi \to \psi}\ {\to}\mathrm{I}^3}{\varphi}\ {\to}\mathrm{E}}{\bot}\ {\to}\mathrm{E}}{\varphi}\ \mathrm{RAA}^2}{((\varphi \to \psi) \to \varphi) \to \varphi}\ {\to}\mathrm{I}^1 $$
:::

::: lean prop:pnd-peirce
:::

Peirce's law has only the connective $\to$, and still the derivation needs $\bot$ and RAA. Chapter 4 shows that each derivation of it uses RAA.

## Intuitionistic logic

::: definition def:pnd-intuitionistic (Intuitionistic derivation)
A derivation that does not use the rule RAA is intuitionistic. We write $\Gamma \vdash_{\mathrm{i}} \varphi$ if there is an intuitionistic derivation of $\varphi$ whose open assumptions have their formulas in $\Gamma$. The system of the nine rules other than RAA is **intuitionistic logic**, and the system with RAA is classical logic.
:::

::: lean def:pnd-intuitionistic
:::

Each intuitionistic derivation is a derivation, so $\Gamma \vdash_{\mathrm{i}} \varphi$ implies $\Gamma \vdash \varphi$. The derivations of @sec:pnd-and-implies and @sec:pnd-or-negation are intuitionistic, and so is the right tree of @fig:pnd-raa: $\vdash_{\mathrm{i}} \neg \neg (p \vee \neg p)$. The converse fails: $\nvdash_{\mathrm{i}} p \vee \neg p$, and $\nvdash_{\mathrm{i}} \neg \neg p \to p$. These are facts about all intuitionistic derivations, and Chapter 4 proves them with a table of three truth values in place of two.

Why would anyone give up RAA? Read a derivation as a construction. An intuitionistic derivation of $\varphi \vee \psi$ with no open assumptions can be turned into a derivation of $\varphi$ or one of $\psi$, and it shows which one. A derivation of $\exists x\, P(x)$ in the logic of Chapter 6 gives in the same way an $x$ with $P(x)$. RAA breaks this. The derivation of $p \vee \neg p$ in @fig:pnd-raa does not say which side holds; it only shows that $\neg (p \vee \neg p)$ leads to $\bot$. In mathematics, a proof by contradiction that some object exists may give no way to find it.

The difference matters in Lean (F4). Lean's own logic, without the axiom `Classical.choice`, is intuitionistic. The theorem `Classical.em : p ∨ ¬p` uses that axiom, and Lean marks each theorem that depends on it. @sec:pnd-lean shows the rules of this chapter as Lean terms. Lean's theorem `Classical.not_not` says that $\neg \neg p$ and $p$ are equivalent, the counterpart of @prop:pnd-double-negation. But the two are different statements: Lean's theorems are about the propositions of Lean, and the statements of this chapter are about derivations of formulas.

::: check chk:pnd-classical
1. Derive $\vdash \neg \neg \neg \varphi \to \neg \varphi$ without RAA.
2. Derive $\neg \varphi \to \psi \vdash \neg \psi \to \varphi$. Which step needs RAA?
3. A derivation uses ${\bot}\mathrm{E}$ but no RAA. Is it intuitionistic?
:::
