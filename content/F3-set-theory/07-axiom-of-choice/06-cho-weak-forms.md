---
title: Weak forms and the cost of choice
---

Many proofs in analysis make countably many choices, one for each natural number. They do not need the full axiom of choice. This section names two weaker axioms, states what each one proves, and gives the facts about the independence of choice.

::: definition def:cho-countable-choice (Countable choice)
The axiom of **countable choice**, $\mathsf{CC}$, says that each countable set of nonempty sets has a choice function.
:::

::: lean def:cho-countable-choice
:::

::: definition def:cho-dependent-choice (Dependent choice)
The axiom of **dependent choice**, $\mathsf{DC}$, says: let $R$ be a relation on a nonempty set $A$ such that for each $x \in A$ there is $y \in A$ with $x \mathrel{R} y$. Then there is a sequence $(x_n)_{n \in \omega}$ in $A$ with $x_n \mathrel{R} x_{n+1}$ for each $n$.
:::

::: lean def:cho-dependent-choice
:::

In dependent choice each choice may depend on the one before, as in a walk along $R$. The axiom of choice implies $\mathsf{DC}$: take a choice function $g$ for the nonempty subsets of $A$, and define $x_0 = g(A)$ and $x_{n+1} = g(\{y : x_n \mathrel{R} y\})$ by recursion on $\omega$. In turn, $\mathsf{DC}$ implies $\mathsf{CC}$ (@exr:cho-dc-cc). @fig:cho-weak-forms shows the three axioms and a statement that each one proves.

::: figure fig:cho-weak-forms {fig=f3-cho-weak-forms width=0.8}
The axiom of choice implies dependent choice, and dependent choice implies countable choice. Beside each axiom is a statement that it proves: the full axiom gives well-orders, Zorn's lemma and bases; dependent choice gives the test for well-foundedness by sequences; countable choice gives countable unions.
:::

## Countable unions

F1, Chapter 10 proved that a countable union of countable sets is countable (@prop:card-countable-union). The proof picks an enumeration of each set, and so it makes countably many choices.

::: proposition prop:cho-countable-union (Countable unions with countable choice)
Assume $\mathsf{CC}$. Let $(A_n)_{n \in \omega}$ be countable sets. Then $\bigcup_n A_n$ is countable.
:::

::: proof
We may drop the empty sets. For each $n$, the set $E_n$ of the surjections from $\omega$ onto $A_n$ is nonempty, since $A_n$ is countable and nonempty. By $\mathsf{CC}$, there is a choice function, which gives one surjection $f_n \in E_n$ for each $n$. The map $(n, k) \mapsto f_n(k)$ is a surjection from $\omega \times \omega$ onto the union. Composed with the inverse of Cantor's pairing (@alg:crd-cantor-pairing), it gives a surjection $s$ from $\omega$ onto the union. Then $x \mapsto \min s^{-1}[\{x\}]$ is an injection of the union into $\omega$, with no further choice.
:::

::: lean prop:cho-countable-union
:::

@fig:cho-countable-union shows the grid of the proof. The countably many enumerations $f_n$ are the countably many choices. Without them, ZF cannot do the proof: Chapter 6 noted that ZF does not prove this proposition, if ZF is consistent [@jech2003].

::: figure fig:cho-countable-union {fig=f3-cho-countable-union width=0.6}
The proof of @prop:cho-countable-union. Row $n$ lists $A_n$ in the enumeration $f_n$ that countable choice picks. The path lists the union diagonal by diagonal, in the order of Cantor's pairing.
:::

## Descending sequences

Chapter 4 proved that a well-founded relation has no infinite descending sequence, and said that the converse needs a principle of choice (@def:tfr-well-founded, @exr:tfr-descending). That principle is dependent choice.

::: proposition prop:cho-descending (Well-founded relations and descending sequences)
Assume $\mathsf{DC}$. A relation $R$ on a set $A$ is well-founded if and only if there is no sequence $(x_n)$ in $A$ with $x_{n+1} \mathrel{R} x_n$ for each $n$.
:::

::: proof
If $R$ is well-founded, the set of the terms of such a sequence would have no minimal element, so there is no such sequence. Conversely, suppose that $R$ is not well-founded. Then some nonempty $S \subseteq A$ has no minimal element: for each $x \in S$ there is $y \in S$ with $y \mathrel{R} x$. Apply $\mathsf{DC}$ to $S$ and the relation $x \mathrel{R'} y$ if and only if $y \mathrel{R} x$. It gives a sequence with $x_{n+1} \mathrel{R} x_n$ for each $n$.
:::

::: lean prop:cho-descending
:::

## The independence of choice

Is the axiom of choice a theorem of ZF, or is its negation one? Neither, if ZF is consistent. Gödel showed in 1938 that ZF does not refute choice: if ZF is consistent, then so is ZFC [@godel1938]. Cohen invented forcing in 1963, and used it to show that ZF does not prove choice either, if ZF is consistent [@cohen1963]. F9 tells the story of forcing.

Choice has consequences that look strange. With choice, Banach and Tarski proved in 1924 that a solid ball in space can be cut into finitely many pieces that rigid motions put together into two balls of the same size [@banachtarski1924]. The pieces are not measurable sets, so they have no volume, and the result does not contradict the measure of volume. Many theorems of algebra and analysis use choice. Moore's book tells the history of the debate [@moore1982].

::: check chk:cho-weak-forms
1. Which form of choice does each proof need? First, the choice of one point from each of $n$ nonempty sets. Second, a sequence $x_n \in A_n$ for nonempty sets $A_n$. Third, a sequence $x_0 > x_1 > \dots$ in a set with no minimal element.
2. Let $A_n = \{2n, 2n + 1\}$. Does the proof that $\bigcup A_n$ is countable need $\mathsf{CC}$?
3. Let $A_n$ be the set of the two square roots of $n + 2$ in $\mathbb{R}$. Give a choice function for the family $(A_n)$ with no axiom.
:::
