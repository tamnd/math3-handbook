---
title: Models with the true numbers
---

How do we show that $\mathsf{RCA}_0$ does *not* prove some theorem? We give a model in which the theorem is false. A model has numbers and sets, and nobody forces us to take strange numbers. In this section we keep the true numbers $\mathbb{N}$ and choose only the sets.

## Families of sets

::: definition def:soar-omega-model (ω-models) {lean="none: planned for the Lean module of this chapter, and not yet done"}
An **ω-model** is a nonempty family $\mathcal{S}$ of subsets of $\mathbb{N}$. A sentence of $\mathcal{L}_2$ is true in $\mathcal{S}$ if it is true in the structure $(\mathbb{N}, \mathcal{S})$. There the number variables run through $\mathbb{N}$ with the usual $S$, $+$, $\cdot$ and $<$, and the set variables run through $\mathcal{S}$.
:::

The letter ω is the old name for the set of the natural numbers. "Model" is said for each family here, and not only if a theory is true in it. We say "an ω-model *of* $T$" if all axioms of $T$ are true.

A sentence without set variables has the same truth value in each ω-model, since the numbers are the same. The induction axiom is true in each ω-model too, and so is induction for each formula. For if some $n$ fails to satisfy $A(n)$, then there is a least such $n$ among the true natural numbers. It is not 0, and so the step from $n - 1$ to $n$ fails. This argument takes place outside the theory. It uses that each nonempty set of natural numbers has a least member, for *all* sets, also for the ones that are not in $\mathcal{S}$.

So for an ω-model only comprehension is a question. For recursive comprehension the answer has the name of A. Turing.

::: definition def:soar-turing-ideal (Turing ideals) {lean="none: planned for the Lean module of this chapter, and not yet done"}
A **Turing ideal** is a nonempty family $\mathcal{S}$ of subsets of $\mathbb{N}$ with two properties:

1. if $X \in \mathcal{S}$ and $Y \le_T X$, then $Y \in \mathcal{S}$;
2. if $X \in \mathcal{S}$ and $Y \in \mathcal{S}$, then $X \oplus Y \in \mathcal{S}$.
:::

Recall from F5 that $Y \le_T X$ means: a program decides $Y$ if it may ask an [[oracle-machine|oracle]] about members of $X$ (@def:ahier-turing-reducible). The first property says that the family contains all that can be computed from one member. The second one allows us to ask two members at the same time.

::: example ex:soar-three-ideals (Three ideals and a family that is none)

1. The family $\mathrm{REC}$ of all computable sets is a Turing ideal. It is the smallest one: an ideal has some member $X$, and each computable set $Y$ satisfies $Y \le_T X$.
2. For each set $X$ the family of all $Y$ with $Y \le_T X$ is an ideal, since $Y \oplus Z \le_T X$ if $Y \le_T X$ and $Z \le_T X$. It is a countable family, because there are only countably many programs.
3. The family of all subsets of $\mathbb{N}$ is an ideal.
4. The computably enumerable sets are not an ideal. $K$ is one of them, and its complement is computable from $K$, but it is not computably enumerable.
:::

@fig:soar-ideals shows an ideal as a region.

::: figure fig:soar-ideals {fig=f13-soar-ideals width=0.8}
A Turing ideal among all sets. A set stands above another one if it can compute it. The computable sets are at the bottom. A set in the region brings all that is below it, and two sets in the region bring their join. The region need not have a highest point.
:::

## Comprehension is computation

The next lemma translates between formulas and programs. We say that a set $Y \subseteq \mathbb{N}$ is *$\Delta^0_1$ in $X$* if a $\Sigma^0_1$ formula and a $\Pi^0_1$ formula both define $Y$ in $\mathbb{N}$. They may have numbers and the set $X$ as parameters. We call them $A(n)$ and $B(n)$.

::: lemma lem:soar-delta-computable (Two descriptions of one class) {lean="none: Mathlib does not link the runs of oracle machines with formulas"}
$Y$ is $\Delta^0_1$ in $X$ if and only if $Y \le_T X$.
:::

::: proof
This is a proof about $\mathbb{N}$, outside the theories.

*From formulas to a program.* Let $A(n)$ be $\exists \vec{y} \, \theta$ and let $B(n)$ be $\forall \vec{y} \, \theta'$. For given numbers a program with the oracle $X$ decides the bounded formulas $\theta$ and $\theta'$, since a bounded quantifier needs finitely many tests, and a formula $t \in X$ is a question to the oracle. On the input $n$ the program goes through all lists of numbers $\vec{y}$, until it finds one with $\theta$ or one with $\neg \theta'$. In the first case it answers "$n \in Y$", in the second one "$n \notin Y$". One case occurs, since $A(n)$ or $\neg B(n)$ is true.

*From a program to formulas.* Let the oracle program $e$ decide $Y$ from $X$. A run asks only finitely many questions. So $n \in Y$ holds exactly if there are a finite string $\sigma$ of zeros and ones and a number $t$ such that

1. for each $i$ below the length of $\sigma$, the digit $\sigma(i)$ is 1 if and only if $i \in X$;
2. the run of $e$ on $n$ halts within $t$ steps with output 1, if $\sigma$ answers the questions (@prop:ahier-use).

Let the number $s$ code $\sigma$. By @prop:ahier-contraction each decidable relation on $\mathbb{N}$ is defined by a $\Sigma_1$ formula, and so is its complement. Condition 2 is a decidable relation of $n$, $s$ and $t$. In condition 1, "$\sigma(i) = 1$" is a decidable relation of $s$ and $i$, and the quantifier "for each $i$ below the length" does no harm: for finitely many $i$ one bound for all witnesses is enough. So "$n \in Y$" is $\Sigma^0_1$ in $X$. The same with output 0 gives a $\Sigma^0_1$ formula for $n \notin Y$, and its negation is a $\Pi^0_1$ formula for $Y$.
:::

::: theorem thm:soar-turing-ideals (ω-models of RCA₀) {lean="none: planned for the Lean module of this chapter, and not yet done"}
A family $\mathcal{S}$ of subsets of $\mathbb{N}$ is an ω-model of $\mathsf{RCA}_0$ if and only if it is a Turing ideal.
:::

::: proof
Again we argue outside the theories.

*An ideal is a model.* The axioms of $\mathsf{Q}$ and the induction axioms are true in each ω-model. Consider a comprehension axiom @eq:soar-delta-comprehension. Give its parameters values, which are some numbers and the sets $X_1, \dots, X_r$ in $\mathcal{S}$. Suppose that $A(n)$ and $B(n)$ agree for all $n$, and let $Y$ be the set that they define. Let $X = X_1 \oplus (X_2 \oplus \dots)$ be the join of the parameters. (If $r = 0$, take some $X \in \mathcal{S}$.) By property 2, $X \in \mathcal{S}$. An atomic formula $t \in X_i$ is a statement about $X$, so $Y$ is $\Delta^0_1$ in $X$. By @lem:soar-delta-computable, $Y \le_T X$, and by property 1, $Y \in \mathcal{S}$.

*A model is an ideal.* Let $\mathcal{S}$ be an ω-model of $\mathsf{RCA}_0$. It is nonempty by definition. If $X, Y \in \mathcal{S}$, then the bounded formula
$$ \exists m \le n \, \bigl( ( n = m + m \wedge m \in X ) \vee ( n = S(m + m) \wedge m \in Y ) \bigr) $$
defines $X \oplus Y$, so $X \oplus Y \in \mathcal{S}$. If $X \in \mathcal{S}$ and $Y \le_T X$, then $Y$ is $\Delta^0_1$ in $X$ by the lemma, and comprehension with the parameter $X$ gives $Y \in \mathcal{S}$.
:::

## What RCA₀ does not prove

Now we have the tool for the question of @sec:soar-opening.

::: example ex:soar-no-limit (A model without the limit)
In the ω-model $\mathrm{REC}$ of $\mathsf{RCA}_0$ take the sequence $c_0, c_1, \dots$ of @eq:soar-specker. It is computable, so it belongs to the model, as a function from numbers to rational numbers. In the model it is true that the sequence never falls and stays below 1. Suppose that some real number $x$ of the model were its limit. The sequence that represents $x$ is computable, and so $x$ would be a computable real number. This contradicts @prop:soar-specker.

So "each bounded rising sequence has a limit" is false in a model of $\mathsf{RCA}_0$, and $\mathsf{RCA}_0$ does not prove it.
:::

Note what this argument does. We know that the limit exists. The *model* does not know it, since the set is not among its sets.

Two warnings. First, a statement that is true in $\mathrm{REC}$, or in all Turing ideals, need not be provable in $\mathsf{RCA}_0$. All ω-models satisfy induction for all formulas, and $\mathsf{RCA}_0$ has it only for $\Sigma^0_1$ formulas. For example, $\mathsf{RCA}_0$ does not prove induction for all $\Sigma^0_2$ formulas, as we shall see from @thm:soar-rca-conservative. So for a proof *in* $\mathsf{RCA}_0$ we must look at each induction. Second, not each model is an ω-model. In @sec:soar-conservation we need models with numbers that are not in $\mathbb{N}$.

::: check chk:soar-omega-models

1. Is the family of all finite sets an ω-model of $\mathsf{RCA}_0$?
2. Is the sentence "there is a set that is not computable" true in the family of all $Y \le_T K$? Is it true in $\mathrm{REC}$? (Take for granted that it can be written in $\mathcal{L}_2$.)
3. In the proof of @thm:soar-turing-ideals, where do we use that the parameters may be sets?
:::
