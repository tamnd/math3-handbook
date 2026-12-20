---
title: Rules for the existential quantifier
---

To prove "there is an $x$ with $P(x)$", F1 gives an object and shows that it has the property. To use such a statement, F1 says "let $c$ be an element with $P(c)$", reasons about $c$, and draws a conclusion that does not mention $c$. The rule ${\exists}\mathrm{I}$ is the first move, and ${\exists}\mathrm{E}$ is the second.

::: definition def:fnd-exists-rules (Rules for the existential quantifier)
Let $\varphi$ and $\psi$ be formulas, $x$ a variable and $t$ a term.

1. The rule ${\exists}\mathrm{I}$ infers $\exists x \, \varphi$ from $\varphi[t/x]$, for each term $t$ that is substitutable for $x$ in $\varphi$.
2. The rule ${\exists}\mathrm{E}$ has two premises, $\exists x \, \varphi$ and $\psi$, and the conclusion $\psi$. It discharges the open assumptions $\varphi$ with its label $n$ in the derivation of the second premise. Its eigenvariable is $x$, and its eigenvariable condition says that $x$ is not free in $\psi$ and not free in any other open assumption of the derivation of $\psi$.

$$ \dfrac{\varphi[t/x]}{\exists x \, \varphi}\ {\exists}\mathrm{I} \qquad \dfrac{\exists x \, \varphi \quad \begin{matrix} [\varphi]^{n} \\ \vdots \\ \psi \end{matrix}}{\psi}\ {\exists}\mathrm{E}^{n} $$
:::

::: lean def:fnd-exists-rules
:::

The rule ${\exists}\mathrm{I}$ is the second part of @cor:fol-instance read as a rule. The term $t$ is the witness. In ${\exists}\mathrm{E}$ the eigenvariable $x$ plays the role of the name $c$ of F1. The assumption $\varphi$ says that $x$ is a witness, and the condition says that the name is new: no other open assumption speaks about $x$, and the conclusion $\psi$ does not mention it. The first premise $\exists x \, \varphi$ is the major premise, and its derivation may have open assumptions in which $x$ is free; the condition does not look at them.

@fig:fnd-exists-elim draws the rule with a box around the derivation of the second premise. Inside the box, $x$ is the witness, and we may use $\varphi$ as often as we like. Outside the box, nothing may depend on the choice of $x$. This is the box of the layout in lines of @sec:pnd-checking, with the eigenvariable written at its top.

::: figure fig:fnd-exists-elim {fig=f2-fnd-exists-elim width=0.95}
The rule ${\exists}\mathrm{E}$ as "let $x$ be a witness". Top: the derivation of @ex:fnd-exists-and, with a box around the derivation of the second premise; the eigenvariable $x$ may be free only inside the box, where the assumption $[P(x) \wedge Q(x)]^1$ is in force. Below: the same proof in lines, with the box opened by "let $x$ be such that" and closed before line 6.
:::

::: example ex:fnd-exists-and (A witness used twice)
$\exists x \, (P(x) \wedge Q(x)) \vdash \exists x \, P(x) \wedge \exists x \, Q(x)$:
$$ \dfrac{\exists x \, (P(x) \wedge Q(x)) \qquad \dfrac{\dfrac{\dfrac{[P(x) \wedge Q(x)]^1}{P(x)}\ {\wedge}\mathrm{E}}{\exists x \, P(x)}\ {\exists}\mathrm{I} \quad \dfrac{\dfrac{[P(x) \wedge Q(x)]^1}{Q(x)}\ {\wedge}\mathrm{E}}{\exists x \, Q(x)}\ {\exists}\mathrm{I}}{\exists x \, P(x) \wedge \exists x \, Q(x)}\ {\wedge}\mathrm{I}}{\exists x \, P(x) \wedge \exists x \, Q(x)}\ {\exists}\mathrm{E}^1 $$
Both steps of ${\exists}\mathrm{I}$ use the witness $x$. The condition of ${\exists}\mathrm{E}$ holds: $x$ is bound in the conclusion, and the two leaves $P(x) \wedge Q(x)$ are the assumptions that the rule discharges.
:::

The converse fails. From $\exists x \, P(x)$ and $\exists x \, Q(x)$ we may take a witness for each, but the two witnesses must have different names. If we use ${\exists}\mathrm{E}$ on $x$ for both, the inner step has the open assumption $P(x)$ of the outer step in its derivation, and its condition fails. The structure with the universe $\{0, 1\}$, $P = \{0\}$ and $Q = \{1\}$ shows that no derivation can exist: it satisfies $\exists x \, P(x) \wedge \exists x \, Q(x)$ and not $\exists x \, (P(x) \wedge Q(x))$.

::: example ex:fnd-exists-faulty (The witness may not escape)
The tree
$$ \dfrac{\exists x \, P(x) \qquad [P(x)]^1}{P(x)}\ {\exists}\mathrm{E}^1 $$
is not a derivation, since $x$ is free in the conclusion. If it were, ${\forall}\mathrm{I}$ would give $\exists x \, P(x) \vdash \forall x \, P(x)$, because $x$ is not free in the open assumption $\exists x \, P(x)$. In the structure with $\{0, 1\}$ and $P = \{0\}$ this would infer a false sentence from a true one.
:::

The universe of a structure is not empty, and the rules agree with this. From $\forall x \, P(x)$, the rule ${\forall}\mathrm{E}$ with the term $x$ gives $P(x)$, and ${\exists}\mathrm{I}$ with the term $x$ gives $\exists x \, P(x)$. So $\forall x \, P(x) \vdash \exists x \, P(x)$, and the derivation uses the variable $x$ as an element. In the empty universe, which Chapter 5 excludes, the assumption would be true and the conclusion false.

::: check chk:fnd-exists
1. Derive $R(c, c) \vdash \exists x \, R(x, c)$ and $R(c, c) \vdash \exists x \, R(x, x)$. Give the formula $\varphi$ and the term $t$ of each step of ${\exists}\mathrm{I}$.
2. Derive $\exists x \, \forall y \, R(x, y) \vdash \exists x \, R(x, x)$, and check the condition of ${\exists}\mathrm{E}$.
3. In @ex:fnd-exists-and, write $z$ for $x$ in the two discharged assumptions and in the formulas above the steps of ${\exists}\mathrm{I}$. Is the result a derivation?
:::
