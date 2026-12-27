---
title: First logic, then quantifiers
---

The derivation of the drinker in @sec:focl-skolem had a special form. At the top was one sequent without quantifiers, and below it only steps for quantifiers. Gentzen found that each derivation of prenex formulas can be brought into this form. He called the result the sharpened Hauptsatz.

::: theorem thm:focl-midsequent (Midsequent theorem) {lean="none: the calculus is not in Mathlib"}
Let $\Gamma$ be a derivable finite set of prenex formulas. Then $\Gamma$ has a derivation without cuts that contains a sequent $\Delta$ without quantifiers such that

1. above $\Delta$ there are only axioms and steps for $\wedge$ and $\vee$;
2. below $\Delta$ there are only steps for $\forall$ and $\exists$.
:::

The sequent $\Delta$ is the *midsequent*. The steps for quantifiers have one premise, so below $\Delta$ the derivation is a chain. The **midsequent theorem** holds with equality and with free variables. For the proof we start from any derivation without cuts, take its steps for quantifiers, and do them one after the other. The only danger is the condition on the eigenvariables, and so the order must be right.

::: proof
By @thm:focl-cut-elimination there is a derivation without cuts of $\Gamma$. First we make it *regular*: each step for $\forall$ has its own eigenvariable, and this variable is free only in sequents above the step. To do this, take one step for $\forall$ after the other. By part 2 of @lem:focl-inversion, a variable that occurs nowhere else can take the place of the eigenvariable in the derivation of the premise. The tree does not change its form.

Let $S_1, \dots, S_N$ be all steps for quantifiers, in an order such that a step comes before each step that stands below it. Let $E_i$ be the minor formula of $S_i$ and $F_i$ its main formula. Let $\Delta_0$ be the set of the formulas without quantifiers among the formulas of $\Gamma$ and the $E_i$. By @lem:focl-instances $\Delta_0$ is valid, and by @lem:focl-quantifier-free it has a derivation with steps for $\wedge$ and $\vee$ only.

Now we define $\Delta_i$ for $i = 1, \dots, N$. If $E_i$ is not in $\Delta_{i-1}$, let $\Delta_i = \Delta_{i-1}$. Otherwise infer $\Delta_i$ from $\Delta_{i-1}$ by the rule of $S_i$: put $F_i$ in the place of $E_i$, but keep $E_i$ if it is in $\Gamma$ or equal to $E_j$ for some $j > i$. We claim:

> Each formula of $\Delta_i$ is in $\Gamma$ or is equal to $E_j$ for some $j > i$.

For $\Delta_0$ this is clear from the definition. In the step from $i - 1$ to $i$ the formula $E_i$ goes, unless the claim allows it to stay. The new formula is $F_i$. In the given derivation $F_i$ is in the conclusion of $S_i$. Follow it down to the root. Either it is still there at the end, and then it is in $\Gamma$, or it is the minor formula of a step below $S_i$. That step is not one for $\wedge$ or $\vee$, since its main formula would be a prenex formula of the form $A \wedge B$ or $A \vee B$ with a quantifier inside. So it is a step $S_j$ with $j > i$, and $F_i = E_j$.

Next we check the condition when $S_i$ is a step for $\forall$ with the eigenvariable $y$. We must show that $y$ is not free in $\Delta_i$. It is not free in $\Gamma$. If $E_j$ with $j > i$ had $y$ free, then the premise of $S_j$ would be a sequent above $S_i$, since the derivation is regular. Then $S_j$ would be above $S_i$ too, against $j > i$. So by the claim, no formula of $\Delta_i$ has $y$ free.

By the claim for $i = N$, all formulas of $\Delta_N$ are in $\Gamma$. A formula $F$ in $\Gamma$ can be missing, if the given derivation never used it. Then we add its matrix to $\Delta_0$ and to all sequents $\Delta_i$, with a new variable for each quantifier. At the end we put the quantifiers in front of it, from the inside out. The variables are new, so each step for $\forall$ is correct.
:::

::: example ex:focl-midsequent (Steps change their order)
At the end of @ex:focl-one-cut we had a derivation of $H, G$ without cuts, with $H = \exists x \, (\neg P(x) \vee \neg Q(x))$ and $G = P(c) \wedge P(d)$. Its last step is the one for $\wedge$, and two steps for $\exists$ stand above it. The minor formulas of these steps are $\neg P(c) \vee \neg Q(c)$ and $\neg P(d) \vee \neg Q(d)$. So the midsequent is
$$ \neg P(c) \vee \neg Q(c), \quad \neg P(d) \vee \neg Q(d), \quad P(c) \wedge P(d). $$
Two steps for $\exists$ below it, first with $c$ and then with $d$, give $H, G$. @fig:focl-midsequent shows both derivations. The old one splits early, and each branch needs one instance. The new one has all instances in one sequent.
:::

::: figure fig:focl-midsequent {fig=f13-focl-midsequent width=1.0}
The derivation of @ex:focl-midsequent before and after the exchange. On the left the step for $\wedge$ is the last one. On the right it stands above the midsequent, which is marked, and the two steps for $\exists$ are the last ones. $H_c$ and $H_d$ are the two instances of the matrix of $H$.
:::

If all formulas of $\Gamma$ begin with $\exists$ or have no quantifiers, then the midsequent is a Herbrand disjunction. If there are also quantifiers $\forall$, it is a Herbrand disjunction in which variables stand for the values of the Herbrand functions. The chain below it says in which order these variables were chosen. So @thm:focl-midsequent is a second form of the theorem of Herbrand, and it needs no new function symbols.

The theorem is false for formulas that are not prenex. Take $\forall x \, P(x) \vee \exists x \, \neg P(x)$. Its last step must be one for $\vee$ in each derivation without cuts, and steps for quantifiers must stand above it. For such formulas one first takes a prenex form.

::: check chk:focl-midsequent
1. What is the midsequent of the derivation of the drinker sentence in @sec:focl-skolem?
2. In the proof, why do we need that a step comes in the list before each step below it?
3. Can a midsequent contain a formula of $\Gamma$?
:::
