---
title: Cuts of infinite rank
---

In Chapter 4 the cuts of a derivation had finite ranks, with one bound $\rho$ for all of them. We removed the cuts of the largest rank, then those of the next smaller rank, and after $\rho$ steps no cut was left. Now a cut on a formula with $\forall X^1$ has a rank of at least $\omega$. If the cut ranks are the numbers $0, 1, 2, \dots$, all of them, then there is no largest rank to begin with. How do we start?

## The calculus with ordinal cut ranks

We write $\vdash^{\alpha}_{\rho} \Gamma$ as in @def:gent-omega-rule, now with the rules of @def:pdic-ramified and with an ordinal $\rho$: the height is at most $\alpha$, and each cut formula has a rank below $\rho$. With $\rho = 0$ there are no cuts. @lem:gent-inversion holds with the same proof, and we also have the inversion of the new quantifier:

$$ \text{if } \vdash^{\alpha}_{\rho} \Gamma, \forall X^{\beta} F(X^{\beta}) , \ \text{then } \vdash^{\alpha}_{\rho} \Gamma, F(A) \text{ for each set } A \text{ of a level below } \beta . $$ {#eq:pdic-inversion}

The proof is the one for $\forall x$, with sets in the place of numbers.

The heights no longer stay below $\varepsilon_0$. So we need the natural sum $\alpha \oplus \beta$ for all ordinals. It is defined as in @def:onot-natural-sum: write both ordinals in the normal form of Cantor, and sort all terms by size. The proof of @prop:onot-natural-sum compares such forms and does not use that the exponents are below $\varepsilon_0$. So the natural sum is commutative, it grows if one part grows, and $\alpha, \beta < \omega^{\gamma}$ gives $\alpha \oplus \beta < \omega^{\gamma}$.

::: lemma lem:pdic-reduction (Reduction with sets) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $C$ be a formula with $\operatorname{rk}(C) = \rho$. If $\vdash^{\alpha}_{\rho} \Gamma, C$ and $\vdash^{\beta}_{\rho} \Gamma, \neg C$, then $\vdash^{\alpha \oplus \beta}_{\rho} \Gamma$.
:::

::: proof
We follow the proof of @lem:gent-reduction, by induction on $\beta$. In its last case the new cut formula had the rank $\rho - 1$. All we need is that this rank is below $\rho$. The one new case is $C = \forall X^{\delta} F(X^{\delta})$, or the same with $C$ and $\neg C$ exchanged, where the last rule of the second derivation has the main formula $\neg C = \exists X^{\delta} \, \neg F(X^{\delta})$.

Its premise is $\Gamma, \neg C, \neg F(A)$ for some set $A$ of a level below $\delta$, with a height $\beta' < \beta$. The hypothesis of the induction removes $\neg C$ and gives $\vdash^{\alpha \oplus \beta'}_{\rho} \Gamma, \neg F(A)$. By @eq:pdic-inversion the first derivation gives $\vdash^{\alpha}_{\rho} \Gamma, F(A)$. Now make a cut on $F(A)$. By @lem:pdic-instance-rank its rank is below $\rho$, so the cut is allowed. Both heights are smaller than $\alpha \oplus \beta$.

If the main formula of the last rule is another one, then the rule is applied after the hypothesis, as in Case 2 there. This covers the rule for $\forall X^{\delta}$ with its many premises too.
:::

Here the levels do their work. If the rank of an instance $F(A)$ could be larger than the rank of $C$, we would only have replaced a cut by a worse one.

One step of the elimination now goes as before, and we use $\omega^{\alpha}$ in place of $2^{\alpha}$:

$$ \text{if } \vdash^{\alpha}_{\beta + 1} \Gamma , \ \text{then } \vdash^{\omega^{\alpha}}_{\beta} \Gamma . $$ {#eq:pdic-one-step}

The proof is an induction on $\alpha$. Only a last cut of the rank $\beta$ is of interest. Let $\gamma < \alpha$ be the larger one of the two heights above it. The hypothesis and @lem:pdic-reduction give the height $\omega^{\gamma} \oplus \omega^{\gamma} = \omega^{\gamma} \cdot 2 < \omega^{\gamma + 1} \le \omega^{\alpha}$.

## Infinitely many ranks at once

The function $\varphi_0$ belongs to one rank. We shall see that $\varphi_1$ belongs to $\omega$ ranks, $\varphi_2$ to $\omega^2$ ranks, and so on.

::: theorem thm:pdic-predicative-elimination (Predicative elimination of cuts) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $\alpha$, $\beta$ and $\gamma$ be ordinals. If $\vdash^{\alpha}_{\beta + \omega^{\gamma}} \Gamma$, then $\vdash^{\varphi_{\gamma}(\alpha)}_{\beta} \Gamma$.
:::

*Idea.* Go up from the axioms, and clean each cut as soon as you meet it. When we come to a cut, the two derivations above it are already clean. This one cut has a single rank $\beta + \sigma$, and $\sigma < \omega^{\gamma}$. So we need only a smaller case $\delta < \gamma$ of the theorem, finitely often. And $\varphi_{\gamma}(\alpha)$ is not moved by $\varphi_{\delta}$, so all this fits below it.

::: proof
We use induction on $\gamma$, for all $\alpha$, $\beta$ and $\Gamma$. The case $\gamma = 0$ is @eq:pdic-one-step. Let $\gamma > 0$, and let the theorem hold for all $\delta < \gamma$. Now we use induction on $\alpha$. An axiom has every height.

*The last rule is not a cut, or its cut formula has a rank below $\beta$.* Its premises have heights $\alpha_i < \alpha$. By the hypothesis on $\alpha$ they have derivations of the heights $\varphi_{\gamma}(\alpha_i)$ with cuts of rank below $\beta$. Since $\varphi_{\gamma}(\alpha_i) < \varphi_{\gamma}(\alpha)$, the same rule gives the claim.

*The last rule is a cut on $C$ with $\operatorname{rk}(C) = \beta + \sigma$, where $\sigma < \omega^{\gamma}$.* Let $\alpha_0 < \alpha$ be the larger one of the heights of the two premises. By the hypothesis on $\alpha$ both premises have derivations of the height $\varphi_{\gamma}(\alpha_0)$ with cuts of rank below $\beta$. We make the cut on $C$ again and get
$$ \vdash^{\eta}_{\beta + \sigma + 1} \Gamma \qquad \text{with } \eta = \varphi_{\gamma}(\alpha_0) + 1 . $$
Since $\gamma > 0$, also $\sigma + 1 < \omega^{\gamma}$. So there are $\delta < \gamma$ and a number $n$ with $\sigma + 1 \le \omega^{\delta} \cdot n$, by the normal form of Cantor. Hence the cuts have ranks below $\beta + \omega^{\delta} \cdot n$. The theorem for $\delta$, with $\beta + \omega^{\delta} \cdot (n - 1)$ in the place of $\beta$, gives the height $\varphi_{\delta}(\eta)$ and cuts below $\beta + \omega^{\delta} \cdot (n - 1)$. After $n$ such steps the cuts have ranks below $\beta$, and the height is $\varphi_{\delta}(\varphi_{\delta}(\dots \varphi_{\delta}(\eta) \dots))$.

It remains to see that this height is below $\varphi_{\gamma}(\alpha)$. First, $\varphi_{\gamma}(\alpha_0) < \varphi_{\gamma}(\alpha)$, and $\varphi_{\gamma}(\alpha)$ is a limit, so $\eta < \varphi_{\gamma}(\alpha)$. And if $\xi < \varphi_{\gamma}(\alpha)$, then $\varphi_{\delta}(\xi) < \varphi_{\delta}(\varphi_{\gamma}(\alpha)) = \varphi_{\gamma}(\alpha)$. So we stay below it in each of the $n$ steps.
:::

::: example ex:pdic-heights (A derivation of the height $\omega$)
Let $\vdash^{\omega}_{\rho} \Gamma$. The theorem with $\beta = 0$ gives derivations without cuts. The heights are values of the table in @sec:pdic-veblen.

| cut ranks below $\rho$ | $\gamma$ | cut formulas | height without cuts |
| --- | --- | --- | --- |
| $1 = \omega^0$ | 0 | literals | $\varphi_0(\omega) = \omega^{\omega}$ |
| $\omega = \omega^1$ | 1 | formulas of level 0 | $\varphi_1(\omega) = \varepsilon_{\omega}$ |
| $\omega^2$ | 2 | formulas of all finite levels | $\varphi_2(\omega)$ |

@fig:pdic-elimination shows the three rows of this table. For other bounds $\rho$ write $\rho$ in the normal form of Cantor and take away the last term first. For $\rho = \omega + 1$ the first step gives the height $\omega^{\omega}$ and cut ranks below $\omega$, and the second step gives the height $\varphi_1(\omega^{\omega}) = \varepsilon_{\omega^{\omega}}$.
:::

::: figure fig:pdic-elimination {fig=f13-pdic-elimination width=0.98}
Three ways down from a derivation of the height $\omega$, not to scale. To the left, how large the cut ranks may be. An arrow shows which cuts are taken away in one use of the theorem, and the box at its end has the new height.
:::

For $\mathsf{PA}$ this theorem gives less than Chapter 4. There a derivation has a height $\omega + m$ and one *finite* bound for its cut ranks, and finitely many steps lead to a height below $\varepsilon_0$. If we only say that all ranks are below $\omega$, then the theorem gives $\varepsilon_{\omega + m}$. The function $\varphi_1$ is for derivations in which the finite ranks have no common finite bound. They occur when formulas with $\forall X^1$ are cut, since a step for $\forall X^1$ has instances of all finite ranks above it.

::: check chk:pdic-elimination

1. A derivation has the height $\varepsilon_0$ and cuts of rank below $\omega \cdot 2$. Which height does the theorem give without cuts?
2. Where does the proof of the theorem use that $\varphi_{\gamma}(\alpha)$ is a *common* fixed point of the earlier functions?
3. What goes wrong with the proof of @lem:pdic-reduction if sets of level $\delta$ are allowed in the place of $X^{\delta}$?
:::
