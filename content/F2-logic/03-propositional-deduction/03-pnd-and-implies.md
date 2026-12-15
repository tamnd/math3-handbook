---
title: Conjunction and implication
---

Each rule of @fig:pnd-rule-chart says how a proof in F1 uses or produces a statement of one form. A rule that has a connective in its conclusion, and builds a formula with that connective from its parts, is an **introduction rule** for it. A rule that has the connective in a premise, the major premise, and draws a conclusion from it is an **elimination rule**. This section treats $\wedge$ and $\to$.

## Conjunction

To prove "$A$ and $B$", prove $A$ and prove $B$. From "$A$ and $B$" we may use $A$, and we may use $B$. These are the three rules for $\wedge$:
$$ \dfrac{\varphi \quad \psi}{\varphi \wedge \psi}\ {\wedge}\mathrm{I} \qquad \dfrac{\varphi \wedge \psi}{\varphi}\ {\wedge}\mathrm{E} \qquad \dfrac{\varphi \wedge \psi}{\psi}\ {\wedge}\mathrm{E} $$
None of them discharges an assumption.

::: example ex:pnd-and-commute (Conjunction commutes)
From the one assumption $p \wedge q$ we derive $q \wedge p$:
$$ \dfrac{\dfrac{p \wedge q}{q}\ {\wedge}\mathrm{E} \qquad \dfrac{p \wedge q}{p}\ {\wedge}\mathrm{E}}{q \wedge p}\ {\wedge}\mathrm{I} $$
The assumption $p \wedge q$ occurs twice, as two leaves, and both are open with the label 0. So $p \wedge q \vdash q \wedge p$.
:::

## Implication

To prove "if $A$ then $B$" in F1, we assume $A$ and prove $B$; after that, the assumption $A$ is no longer in force. The rule ${\to}\mathrm{I}$ does the same, and the label shows which assumption it removes. To use "if $A$ then $B$", we prove $A$ and conclude $B$: this is modus ponens of F1 ([[modus-ponens]]), the rule ${\to}\mathrm{E}$.
$$ \dfrac{\begin{matrix} [\varphi]^{n} \\ \vdots \\ \psi \end{matrix}}{\varphi \to \psi}\ {\to}\mathrm{I}^{n} \qquad \dfrac{\varphi \to \psi \quad \varphi}{\psi}\ {\to}\mathrm{E} $$
In ${\to}\mathrm{I}$, the dots stand for a derivation of $\psi$, and the rule discharges each open assumption $\varphi$ with the label $n$ in it. The premise of ${\to}\mathrm{I}$ may have other open assumptions, and they stay open.

::: example ex:pnd-h1 (The first Hilbert axiom)
For all formulas $\varphi$ and $\psi$, $\vdash \varphi \to (\psi \to \varphi)$:
$$ \dfrac{\dfrac{[\varphi]^1}{\psi \to \varphi}\ {\to}\mathrm{I}^2}{\varphi \to (\psi \to \varphi)}\ {\to}\mathrm{I}^1 $$
The rule ${\to}\mathrm{I}^2$ discharges no assumption $\psi$, since none is open. This is the right tree of @fig:pnd-discharge with $\varphi$ and $\psi$ for $p$ and $q$. It matches the argument: assume $\varphi$; then $\varphi$ holds under any further assumption $\psi$.
:::

::: example ex:pnd-h2 (The second Hilbert axiom)
For all formulas $\varphi$, $\psi$ and $\chi$, $\vdash (\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi))$. Assume $\varphi \to (\psi \to \chi)$ with the label 1, $\varphi \to \psi$ with the label 2, and $\varphi$ with the label 3. Three steps of ${\to}\mathrm{E}$ give $\chi$:
$$ \dfrac{\dfrac{[\varphi \to (\psi \to \chi)]^1 \quad [\varphi]^3}{\psi \to \chi}\ {\to}\mathrm{E} \qquad \dfrac{[\varphi \to \psi]^2 \quad [\varphi]^3}{\psi}\ {\to}\mathrm{E}}{\chi}\ {\to}\mathrm{E} $$
Then ${\to}\mathrm{I}^3$ gives $\varphi \to \chi$, ${\to}\mathrm{I}^2$ gives $(\varphi \to \psi) \to (\varphi \to \chi)$, and ${\to}\mathrm{I}^1$ gives the formula. The assumption $\varphi$ is used twice, as two leaves with the same label, and ${\to}\mathrm{I}^3$ discharges both. @fig:pnd-checker in @sec:pnd-checking draws the whole tree.
:::

The two formulas of @ex:pnd-h1 and @ex:pnd-h2 are the first two axioms of the Hilbert system of @sec:pnd-hilbert. In natural deduction they are not axioms but derivable formulas, with short derivations.

## Conjunction and implication together

::: example ex:pnd-curry (Two premises or one conjunction)
For all $\varphi$, $\psi$ and $\chi$, $\varphi \to (\psi \to \chi) \vdash (\varphi \wedge \psi) \to \chi$:
$$ \dfrac{\dfrac{\dfrac{\varphi \to (\psi \to \chi) \quad \dfrac{[\varphi \wedge \psi]^1}{\varphi}\ {\wedge}\mathrm{E}}{\psi \to \chi}\ {\to}\mathrm{E} \qquad \dfrac{[\varphi \wedge \psi]^1}{\psi}\ {\wedge}\mathrm{E}}{\chi}\ {\to}\mathrm{E}}{(\varphi \wedge \psi) \to \chi}\ {\to}\mathrm{I}^1 $$
The converse $(\varphi \wedge \psi) \to \chi \vdash \varphi \to (\psi \to \chi)$ is @chk:pnd-and-implies. In a program, the step from one form to the other is called currying.
:::

How do we find such a derivation? Work from the bottom up. To derive an implication $\alpha \to \beta$, assume $\alpha$ with a new label and derive $\beta$. To derive a conjunction, derive both parts. When the goal is an atom or $\bot$, look at the assumptions and use an elimination rule on one of them. In @ex:pnd-curry the goal $(\varphi \wedge \psi) \to \chi$ is an implication, so we assume $\varphi \wedge \psi$. The goal $\chi$ is the end of the assumption $\varphi \to (\psi \to \chi)$, so we eliminate twice, and the two premises $\varphi$ and $\psi$ come from $\varphi \wedge \psi$ by ${\wedge}\mathrm{E}$.

An introduction followed at once by an elimination of the same connective is a detour. For example, ${\wedge}\mathrm{I}$ on derivations of $\varphi$ and $\psi$, followed by ${\wedge}\mathrm{E}$ to $\varphi$, gives back the derivation of $\varphi$ that we started with. Each elimination rule takes out of a formula what the introduction rule put in, no more and no less. The derivations without detours are studied in proof theory (F13), and they are the starting point of the calculus of sequents of @sec:pnd-hilbert.

::: check chk:pnd-and-implies
1. Derive $(\varphi \wedge \psi) \to \chi \vdash \varphi \to (\psi \to \chi)$.
2. Derive $\vdash (\varphi \wedge \psi) \to \varphi$ and $\vdash \varphi \to (\varphi \wedge \varphi)$.
3. Which rules of @fig:pnd-rule-chart are elimination rules, and what is the major premise of each?
:::
