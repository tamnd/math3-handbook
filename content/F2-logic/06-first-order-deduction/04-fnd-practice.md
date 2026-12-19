---
title: Working derivations
---

The search for a derivation from the bottom up, as in @sec:pnd-and-implies, extends to the quantifiers. To derive $\forall x \, \varphi$, derive $\varphi$ with no open assumption in which $x$ is free; rename $x$ first if needed. To derive $\exists x \, \varphi$, find a witness $t$ and derive $\varphi[t/x]$. An assumption $\exists x \, \varphi$ is best used early, by ${\exists}\mathrm{E}$, so that its witness is available in the rest of the derivation. An assumption $\forall x \, \varphi$ is used late, by ${\forall}\mathrm{E}$ with the terms that the goal needs.

## The negation laws

F1 proved the laws for a negation before a quantifier by the meaning of the quantifiers (@prop:negate-forall, @prop:negate-exists). Here they are derivable formulas.

::: proposition prop:fnd-quantifier-negation (Negation of quantifiers)
For each formula $\varphi$ and each variable $x$:

1. $\neg \forall x \, \varphi \vdash \exists x \, \neg \varphi$;
2. $\exists x \, \neg \varphi \vdash \neg \forall x \, \varphi$;
3. $\neg \exists x \, \varphi \vdash \forall x \, \neg \varphi$;
4. $\forall x \, \neg \varphi \vdash \neg \exists x \, \varphi$.

Parts 2, 3 and 4 have derivations without RAA.
:::

::: proof
For part 3, assume $\varphi$ with the label 1. Then ${\exists}\mathrm{I}$ with the term $x$ gives $\exists x \, \varphi$, which contradicts $\neg \exists x \, \varphi$:
$$ \dfrac{\dfrac{\dfrac{\neg \exists x \, \varphi \qquad \dfrac{[\varphi]^1}{\exists x \, \varphi}\ {\exists}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\neg \varphi}\ {\to}\mathrm{I}^1}{\forall x \, \neg \varphi}\ {\forall}\mathrm{I} $$
At ${\forall}\mathrm{I}$ the open assumption is $\neg \exists x \, \varphi$, in which $x$ is bound. Part 1 uses the same idea with RAA twice. Assume $\neg \exists x \, \neg \varphi$ with the label 2, and derive $\varphi$ by RAA from the assumption $\neg \varphi$ with the label 1:
$$ \dfrac{\dfrac{\neg \forall x \, \varphi \qquad \dfrac{\dfrac{\dfrac{[\neg \exists x \, \neg \varphi]^2 \qquad \dfrac{[\neg \varphi]^1}{\exists x \, \neg \varphi}\ {\exists}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\varphi}\ \mathrm{RAA}^1}{\forall x \, \varphi}\ {\forall}\mathrm{I}}{\bot}\ {\to}\mathrm{E}}{\exists x \, \neg \varphi}\ \mathrm{RAA}^2 $$
At ${\forall}\mathrm{I}$ the open assumptions of the premise are $\neg \exists x \, \neg \varphi$, discharged later by $\mathrm{RAA}^2$, and nothing else, since $\mathrm{RAA}^1$ has discharged $\neg \varphi$. The variable $x$ is bound in $\neg \exists x \, \neg \varphi$. Parts 2 and 4 are @exr:fnd-negation-laws.
:::

::: lean prop:fnd-quantifier-negation
:::

## Exchange of quantifiers

::: proposition prop:fnd-exchange (Exchange of quantifiers)
For each formula $\varphi$ and all variables $x$ and $y$, $\exists x \, \forall y \, \varphi \vdash \forall y \, \exists x \, \varphi$.
:::

::: proof
Use the assumption early, by ${\exists}\mathrm{E}$ with the eigenvariable $x$:
$$ \dfrac{\dfrac{\exists x \, \forall y \, \varphi \qquad \dfrac{\dfrac{[\forall y \, \varphi]^1}{\varphi}\ {\forall}\mathrm{E}}{\exists x \, \varphi}\ {\exists}\mathrm{I}}{\exists x \, \varphi}\ {\exists}\mathrm{E}^1}{\forall y \, \exists x \, \varphi} \ {\forall}\mathrm{I} $$
The steps ${\forall}\mathrm{E}$ and ${\exists}\mathrm{I}$ use the terms $y$ and $x$. At ${\exists}\mathrm{E}$, $x$ is bound in the conclusion $\exists x \, \varphi$, and the minor derivation has no other open assumption. At ${\forall}\mathrm{I}$, $y$ is bound in the open assumption $\exists x \, \forall y \, \varphi$.
:::

::: lean prop:fnd-exchange
:::

The converse $\forall y \, \exists x \, \varphi \vdash \exists x \, \forall y \, \varphi$ fails for $\varphi = R(x, y)$. Try to derive it. From the assumption, ${\forall}\mathrm{E}$ with $y$ gives $\exists x \, R(x, y)$, and ${\exists}\mathrm{E}$ gives the assumption $R(x, y)$. To reach $\forall y \, R(x, y)$, the step ${\forall}\mathrm{I}$ on $y$ would need an assumption in which $y$ is not free, and $R(x, y)$ is not one. The witness $x$ depends on $y$. A failed search proves nothing, but the structure of @fig:fnd-exchange does: by the soundness theorem of @sec:fnd-soundness, no derivation exists.

::: figure fig:fnd-exchange {fig=f2-fnd-exchange width=0.8}
A structure with two elements $a$ and $b$, in which $R$ is equality: each element has an arrow to itself and none to the other. Each $y$ has an $x$ with $R(x, y)$, namely $x = y$, so $\forall y \, \exists x \, R(x, y)$ is true. No $x$ has $R(x, y)$ for both values of $y$, so $\exists x \, \forall y \, R(x, y)$ is false.
:::

## The drinker formula

::: proposition prop:fnd-drinker (The drinker formula)
For each unary relation symbol $D$, $\vdash \exists x \, (D(x) \to \forall y \, D(y))$.
:::

Read $D(x)$ as "$x$ drinks", with the people in a bar as the universe. The formula says that there is a person such that if this person drinks, then everyone drinks. It sounds false, but it is valid, and the derivation shows why.

::: proof
By excluded middle (@prop:pnd-excluded-middle), $\vdash \forall y \, D(y) \vee \neg \forall y \, D(y)$, and ${\vee}\mathrm{E}$ splits the proof into the two cases of @fig:fnd-drinker. If $\forall y \, D(y)$ holds, each person is a witness: ${\to}\mathrm{I}$ gives $D(x) \to \forall y \, D(y)$ with no assumption discharged, and ${\exists}\mathrm{I}$ uses the term $x$. If $\neg \forall y \, D(y)$ holds, part 1 of @prop:fnd-quantifier-negation gives $\exists y \, \neg D(y)$, and ${\exists}\mathrm{E}$ takes a person $y$ who does not drink. For this $y$, the assumption $D(y)$ gives $\bot$ and then $\forall y \, D(y)$ by ${\bot}\mathrm{E}$, so ${\to}\mathrm{I}$ gives $D(y) \to \forall y \, D(y)$ and ${\exists}\mathrm{I}$ uses the term $y$. At ${\exists}\mathrm{E}$, $y$ is bound in the conclusion, and the only other open assumption of the minor derivation is discharged by ${\to}\mathrm{I}$.
:::

::: lean prop:fnd-drinker
:::

::: figure fig:fnd-drinker {fig=f2-fnd-drinker width=0.95}
The two cases of the drinker derivation. Left: if everyone drinks, take any $x$. Right: if not everyone drinks, take a $y$ who does not drink; then $D(y)$ is false, and the implication holds. The step marked (1) is part 1 of @prop:fnd-quantifier-negation. The ${\vee}\mathrm{E}$ step below, with excluded middle for $\forall y \, D(y)$, joins the two trees.
:::

The derivation does not name a drinker. The witness is $x$ in one case and $y$ in the other, and we cannot tell which case holds. This proof uses RAA twice, inside excluded middle and inside part 1 of @prop:fnd-quantifier-negation, and @exr:fnd-drinker-intuitionistic shows that no derivation can do without it. Since the universe is not empty, the first case has an element to take.

## A derivation from the axioms of groups

A derivation may use axioms as open assumptions. Take the language $\{\cdot, e\}$ with a binary function symbol and a constant symbol, and the axioms of groups:

- (G1) $\forall x \, \forall y \, \forall z \, ((x \cdot y) \cdot z = x \cdot (y \cdot z))$;
- (G2) $\forall x \, (x \cdot e = x \wedge e \cdot x = x)$;
- (G3) $\forall x \, \exists y \, (x \cdot y = e \wedge y \cdot x = e)$.

::: proposition prop:fnd-group-identity (The identity is unique)
$\mathrm{G2} \vdash \forall y \, (\forall x \, (y \cdot x = x) \to y = e)$.
:::

::: proof
In F1 the proof is one line: $y = y \cdot e = e$. As a derivation:
$$ \dfrac{\dfrac{\dfrac{\dfrac{\dfrac{\mathrm{G2}}{y \cdot e = y \wedge e \cdot y = y}\ {\forall}\mathrm{E}}{y \cdot e = y}\ {\wedge}\mathrm{E} \qquad \dfrac{[\forall x \, (y \cdot x = x)]^1}{y \cdot e = e}\ {\forall}\mathrm{E}}{y = e}\ {=}\mathrm{E}}{\forall x \, (y \cdot x = x) \to y = e}\ {\to}\mathrm{I}^1}{\forall y \, (\forall x \, (y \cdot x = x) \to y = e)}\ {\forall}\mathrm{I} $$
The two steps of ${\forall}\mathrm{E}$ use the terms $y$ and $e$. The step ${=}\mathrm{E}$ has $t = y \cdot e$, $u = y$ and $\varphi$ the formula $x = e$, so that $\varphi[t/x]$ is $y \cdot e = e$ and $\varphi[u/x]$ is $y = e$. At ${\forall}\mathrm{I}$ the open assumption is the sentence G2.
:::

::: lean prop:fnd-group-identity
:::

The derivation uses G2 only, and of G2 only the part $x \cdot e = x$. A derivation shows exactly which axioms a proof needs. @exr:fnd-inverse-unique derives in the same way that inverses are unique.

## Renaming

The name of a bound variable does not matter, and the rules can show it.

::: proposition prop:fnd-renaming (Renaming bound variables)
Let $y$ be a variable that does not occur in $\varphi$. Then $\forall x \, \varphi \vdash \forall y \, \varphi[y/x]$ and $\forall y \, \varphi[y/x] \vdash \forall x \, \varphi$, and the same holds for $\exists$.
:::

For example, $\forall x \, P(x) \vdash \forall y \, P(y)$ by ${\forall}\mathrm{E}$ with the term $y$ and then ${\forall}\mathrm{I}$ on $y$. The proof of the general case is @exr:fnd-renaming. With @prop:fnd-renaming and @prop:pnd-move-assumption, a bound variable can be renamed inside a formula, so the conditions "substitutable" of ${\forall}\mathrm{E}$, ${\exists}\mathrm{I}$ and ${=}\mathrm{E}$ cost nothing: rename first, then substitute.

::: check chk:fnd-practice
1. Derive $\forall x \, \forall y \, R(x, y) \vdash \forall x \, R(x, x)$ and $\exists x \, R(x, x) \vdash \exists x \, \exists y \, R(x, y)$.
2. In the derivation of part 1 of @prop:fnd-quantifier-negation, the assumption $[\neg \varphi]^1$ has $x$ free. Why does the step ${\forall}\mathrm{I}$ meet its condition?
3. Which axiom and which step of the derivation of @prop:fnd-group-identity would change if G2 were replaced by $\forall x \, (x \cdot e = x)$?
:::
