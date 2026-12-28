---
title: What a predicative mind can reach
---

The language of levels has one level for each ordinal $\beta$. Who tells us which ordinals there are? Suppose that a person accepts sets only level by level. To climb to level $\beta$, this person has to know that $\beta$ is a well-order, for otherwise the definitions along $\beta$ could go round in a circle after all. But "each nonempty set has a first member" speaks about all sets. So the climb needs a rule that says when a level may be used.

## Only what is proved

G. Kreisel proposed such a rule: *use an ordinal as a level only after you have proved, with the levels that you have so far, that it is a well-order.* This is called *autonomy*. The person who climbs has to build the ladder too.

We study a simple model of this idea with the derivations of the last section. A derivation $\vdash^{\alpha}_{\rho} \Gamma$ uses ordinals in two places. The height $\alpha$ says how far its infinite tree is well-founded. The bound $\rho$ says which levels it may use, since a cut formula of level $\beta \ge 1$ has a rank of at least $\omega \cdot \beta$. So $\omega \cdot \beta < \rho$ for all levels $\beta$ in the cuts. We demand that both ordinals were reached before.

Let $\sqsubset$ be a primitive recursive linear order of a primitive recursive set of numbers. The formula $\mathrm{TI}_\sqsubset(X)$ of @eq:gent-ti says that induction along $\sqsubset$ works for the set $X$, and here $X$ is free: it stands for any set, whatever its level may be.

::: definition def:pdic-reachable (Reachable ordinals) {lean="none: planned in math3-lean for a calculus as an inductive type"}
The set of the *reachable* ordinals is the smallest set of ordinals with these two properties:

1. each ordinal $\alpha < \varepsilon_0$ is in it;
2. if $\vdash^{\alpha}_{\rho} \mathrm{TI}_\sqsubset(X)$ for some $\sqsubset$ as above, and $\alpha$ and $\rho$ are in it, then the type of $\sqsubset$ and all smaller ordinals are in it.
:::

In part 2 the order $\sqsubset$ has a type. Indeed, by @thm:pdic-predicative-elimination there is a derivation without cuts. Its end formula $\mathrm{TI}_\sqsubset(X)$ has no set quantifier, so no formula in it has one, and it is a derivation of Chapter 4. So $\mathrm{TI}_\sqsubset(X)$ is true for every set $X$. By @prop:gent-ti-truth the relation $\sqsubset$ is well-founded.

This definition is made for this book. It keeps the idea of Kreisel and leaves out much: it does not ask *how* a person would come to an infinite derivation. The systems of the literature follow below. We begin with the ordinals below $\varepsilon_0$, because Peano arithmetic proves for each of them that induction works (@thm:gent-lower).

*The first step.* Let $\prec$ be the order of the codes below $\varepsilon_0$. In @exr:pdic-epsilon-reachable you find a derivation of $\mathrm{TI}_\prec(X)$ of a height below $\omega \cdot 4$, and all cut ranks are below $\omega + 1$. It uses sets of level 0 and the quantifier $\forall X^1$. The height and the bound for the ranks are below $\varepsilon_0$, so $\varepsilon_0$ is reachable. In $\mathsf{PA}$ itself we could not get there. One quantifier over sets was enough.

## A bound for all steps

::: theorem thm:pdic-gamma-upper (Below Γ₀ one stays below Γ₀) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Each reachable ordinal is smaller than $\Gamma_0$.
:::

::: proof
The set of all ordinals below $\Gamma_0$ has the property 1, since $\varepsilon_0 = \varphi_1(0) < \Gamma_0$. We show that it has the property 2. Then the smallest set with both properties is a part of it.

Let $\alpha, \rho < \Gamma_0$ and $\vdash^{\alpha}_{\rho} \mathrm{TI}_\sqsubset(X)$.

1. *Take the cuts away.* We have $\rho \le \omega^{\rho} = 0 + \omega^{\rho}$. So @thm:pdic-predicative-elimination with $\beta = 0$ and $\gamma = \rho$ gives $\vdash^{\eta}_{0} \mathrm{TI}_\sqsubset(X)$ with $\eta = \varphi_{\rho}(\alpha)$. By @prop:pdic-gamma-closed $\eta < \Gamma_0$.
2. *The sets are gone.* In a derivation without cuts each formula in a premise is a part, or an instance of a part, of a formula in the conclusion. The formula $\mathrm{TI}_\sqsubset(X)$ has no set quantifier. So no set quantifier occurs anywhere, and we have a derivation in the calculus of Chapter 4.
3. *Read off the type.* Let $P$ be the formula $\mathrm{Prog}_\sqsubset(X)$. By @lem:gent-inversion we get $\vdash^{\eta}_{0} \neg P, X(n)$ for each number $n$. @thm:gent-boundedness with $k = 0$ and $\beta = 0$ says that the place of $n$ in the order is below $2^{\eta}$. This holds for all $n$, so the type of $\sqsubset$ is at most $2^{\eta} \le \omega^{\eta} = \varphi_0(\eta)$. By @prop:pdic-gamma-closed this is below $\Gamma_0$ again.
:::

Steps 1 and 3 are where the functions of Veblen come in. The levels give the index, the height gives the argument, and no use of $\varphi$ on ordinals below $\Gamma_0$ leads out of $\Gamma_0$.

In the first step above, take the two uses of the theorem at the end of @ex:pdic-heights, with $\alpha > \omega$ in the place of $\omega$. They give the height $\varphi_1(\omega^{\alpha})$. This is far above $\varepsilon_0$. So the bound for the type is not sharp, but nothing in the climb needs a sharp one.

## The systems of Feferman and Schütte

A person writes finite proofs. For an ordinal $\alpha$, given by a code, there is a theory $\mathsf{RA}_{\alpha}$ with variables $X^{\beta}$ for $\beta \le \alpha$. Here $\beta = 0$ is allowed too. The axioms say that the sets of each kind are closed under certain definitions. In the smallest model $X^{\beta}$ stands for the sets of levels below $\beta$, as in @sec:pdic-ramified, and there is no set $X^0$. But the axioms also hold for larger collections. So what is proved for $X^0$ can be used for the sets of each level that one comes to accept.

Now call an ordinal *predicatively provable* if it comes from 0 by the following rule. Let $\alpha$ be predicatively provable, and let $\mathsf{RA}_{\alpha}$ prove for a computable linear order that each nonempty set $X^0$ has a first member. Then the type of this order is predicatively provable. This is the rule of Kreisel, as Feferman states it [@feferman2005].

::: theorem thm:pdic-gamma-lower (Feferman and Schütte: the exact limit) {lean="none: stated without proof"}
The first ordinal that is not predicatively provable is $\Gamma_0$.
:::

This is not proved here. S. Feferman [@feferman1964] and K. Schütte [@schutte1965] found it independently, and Chapter VIII of Schütte's book has a full account [@schutte1977]. One half is an elimination of cuts as above. The other half needs, for each $\alpha < \Gamma_0$, a proof inside the systems that goes further. @exr:pdic-epsilon-numbers shows for our model how such a proof looks: it reaches all ordinals below $\varphi_2(0)$. We do not claim for our model that each ordinal below $\Gamma_0$ is reachable.

::: theorem thm:pdic-atr (The ordinal of ATR₀) {lean="none: stated without proof"}
The proof-theoretic ordinal of $\mathsf{ATR}_0$ is $\Gamma_0$.
:::

This is not proved here either. It is Theorem 5.10 in the survey of M. Rathjen and W. Sieg [@rathjensieg2024], and it is the line for $\mathsf{ATR}_0$ in the table of @sec:soar-five. It does not say that $\mathsf{ATR}_0$ is a predicative theory. Its axiom speaks of all well-orders, and "well-order" speaks of all sets. It says that the theory proves, for the orders of this kind, as much as all the predicative systems together.

## A theorem and a thesis

@thm:pdic-gamma-lower is a theorem about certain systems. "Predicative mathematics ends at $\Gamma_0$" is a sentence of another kind. It says that these systems catch what the word *predicative* means, if the natural numbers are given. No proof can settle this, as no proof settles that the computable functions are those of Turing machines. One can only give reasons.

Feferman's survey [@feferman2005] tells the history of the notion from Russell and Poincaré on, and gives reasons for the thesis. It also names other systems, made without levels for the same idea, that have the same limit. N. Weaver argues against it. He says that $\Gamma_0$ "has nothing to do with predicativism", and that larger ordinals can be reached by predicative means [@weaver2005]. His text is on arXiv, first sent there in 2005 and last changed in 2009. The page names no journal (28 December 2026). This book takes no side. What it proves is @thm:pdic-gamma-upper, for the model that we defined.

::: check chk:pdic-gamma

1. Let $\alpha = \varepsilon_0$ and $\rho = \omega$ be reached. Which bound does the proof of @thm:pdic-gamma-upper give for the type of $\sqsubset$, if you take $\gamma = 1$?
2. Suppose that $\vdash^{\alpha}_{\rho} \forall X^1 \, \mathrm{TI}_\sqsubset(X^1)$ with reachable $\alpha$ and $\rho$. Why is the type of $\sqsubset$ reachable?
3. Suppose that somebody shows that every reachable ordinal is below $\varphi_3(0)$. Would this contradict @thm:pdic-gamma-lower?
:::
