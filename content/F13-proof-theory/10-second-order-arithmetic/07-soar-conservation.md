---
title: Sets for free
---

The theory $\mathsf{ACA}_0$ speaks about real numbers and infinite trees, and $\mathsf{PA}$ does not. So $\mathsf{ACA}_0$ looks much stronger. Does it also know more about numbers? Take a sentence without sets, for example a claim about prime numbers. Perhaps $\mathsf{ACA}_0$ proves it by a detour through sets, and $\mathsf{PA}$ does not prove it.

This cannot happen. The reason is a construction of a few lines: we can add sets to a given model of $\mathsf{PA}$ and leave its numbers as they are.

## Adding the definable sets

Now we need models $(M, \mathcal{S})$ that may contain strange numbers. Let $M$ be a structure for the language $\mathcal{L}_A$ of arithmetic. A subset of $M$ is *definable* if a formula $D(x)$ of $\mathcal{L}_A$ defines it, where $D$ may contain members of $M$ as parameters. It is *$\Delta_1$-definable* if both a $\Sigma_1$ formula and a $\Pi_1$ formula define it in this way.

::: lemma lem:soar-definable-sets (Adding definable sets) {lean="none: Mathlib has no fragments of arithmetic and no theories of numbers and sets"}

1. If $M$ is a model of $\mathsf{I}\Sigma_1$ and $\mathcal{S}$ is the family of its $\Delta_1$-definable subsets, then $(M, \mathcal{S})$ is a model of $\mathsf{RCA}_0$.
2. If $M$ is a model of $\mathsf{PA}$ and $\mathcal{S}$ is the family of its definable subsets, then $(M, \mathcal{S})$ is a model of $\mathsf{ACA}_0$.
3. Let $(M, U)$ be a model of $\mathsf{PA}(X)$ (@def:gent-pax), with the set $U \subseteq M$ for the sign $X$. Let $\mathcal{S}$ be the family of all subsets that formulas of $\mathcal{L}_A(X)$ define in $(M, U)$, with parameters from $M$. Then $U \in \mathcal{S}$, and $(M, \mathcal{S})$ is a model of $\mathsf{ACA}_0$.
:::

@fig:soar-conservation shows part 2.

::: figure fig:soar-conservation {fig=f13-soar-conservation width=0.9}
A model of $\mathsf{PA}$ and the sets that we add. The numbers of the model stay the same: first the true numbers, then the strange ones. Each formula with one free variable, and perhaps with numbers of the model as parameters, gives one set. In the picture $c$ is an even strange number. The set of the true numbers, in the last row, does not belong to the family.
:::

::: example ex:soar-cut (A set that we do not get)
Let $M$ be a model of $\mathsf{PA}$ with strange numbers. The true numbers $0, 1, 2, \dots$ are a subset $N$ of $M$. Is $N$ in the family $\mathcal{S}$? It contains 0, and with $n$ it contains $n + 1$. If a formula $D(x)$ defined $N$, then the axiom of induction for $D$, which is true in $M$, would give $N = M$. So $N \notin \mathcal{S}$. If we added $N$, the induction axiom would become false. This is why we add the definable sets and not more.
:::

::: proof {of=lem:soar-definable-sets}
We argue about models. In each part $M$ is a model of $\mathsf{Q}$. So there are two things to check: comprehension, and induction for formulas with parameters from $\mathcal{S}$.

*Parts 2 and 3.* Let $A(n)$ be an arithmetical formula with parameters from $M$ and with set parameters $Z_1, \dots, Z_r \in \mathcal{S}$. Let $D_i$ be a formula that defines $Z_i$. Replace each atomic formula $t \in Z_i$ in $A(n)$ by $D_i(t)$. The result $A^*(n)$ is a formula of $\mathcal{L}_A$, or of $\mathcal{L}_A(X)$ in part 3. For example, let $Z$ be the set of the primes of $M$. Then $\exists y \, ( y \in Z \wedge n = y + y )$ becomes $\exists y \, ( D(y) \wedge n = y + y )$, where $D(y)$ says "$y$ is a prime number". The formula $A^*(n)$ is true for the same $n \in M$ as $A(n)$. So the set $\{ n : A(n) \}$ is in $\mathcal{S}$, and this is comprehension. Induction for $A$ is the same as induction for $A^*$, and this is an axiom of $\mathsf{PA}$ or $\mathsf{PA}(X)$. In part 3 the formula $X(x)$ defines $U$.

*Part 1.* We use the same replacement, but now we have to watch the class of the formula. We claim: each *bounded* formula $\theta$ of $\mathcal{L}_2$ with parameters from $M$ and $\mathcal{S}$ is equivalent in $M$ to a $\Sigma_1$ formula and also to a $\Pi_1$ formula of $\mathcal{L}_A$. We use induction on $\theta$.

- An atomic formula without sets is bounded, so it belongs to both classes. For $t \in Z$ take the two formulas that define $Z$.
- For $\neg \theta$ negate the two formulas of $\theta$. This exchanges the classes.
- For $\theta \wedge \theta'$ and $\theta \vee \theta'$ move the quantifiers to the front.
- Let the formula be $\forall x \le t \, \theta$. The $\Pi_1$ formula is immediate, since $\forall x \le t$ is one more universal quantifier. For the $\Sigma_1$ formula, $\forall x \le t$ stands in front of a $\Sigma_1$ formula. Here we need collection: $M$ satisfies $\mathsf{B}\Sigma_1$ by @thm:frag-collection, and so @lem:frag-bounded gives a $\Sigma_1$ formula. The case $\exists x \le t \, \theta$ follows by negation.

So in $M$ each $\Sigma^0_1$ formula with parameters from $\mathcal{S}$ is equivalent to a $\Sigma_1$ formula, and each $\Pi^0_1$ formula to a $\Pi_1$ formula. Induction for $\Sigma^0_1$ formulas is therefore true. If a $\Sigma^0_1$ formula and a $\Pi^0_1$ formula agree for all $n$, then they define a $\Delta_1$-definable set. So recursive comprehension is true.
:::

## The two theorems

::: theorem thm:soar-rca-conservative (RCA₀ and IΣ₁) {lean="none: Mathlib has no fragments of arithmetic and no theories of numbers and sets"}
Let $A$ be a sentence of $\mathcal{L}_A$. Then $\mathsf{RCA}_0 \vdash A$ if and only if $\mathsf{I}\Sigma_1 \vdash A$.
:::

::: proof
If $\mathsf{I}\Sigma_1$ proves $A$, then $\mathsf{RCA}_0$ proves it too, because it has the axioms of $\mathsf{I}\Sigma_1$. Now suppose that $\mathsf{I}\Sigma_1$ does not prove $A$. By the completeness theorem $\mathsf{I}\Sigma_1$ has a model $M$ in which $A$ is false. Add the $\Delta_1$-definable sets. By part 1 of @lem:soar-definable-sets we get a model $(M, \mathcal{S})$ of $\mathsf{RCA}_0$. The sentence $A$ speaks only about $M$, so it is still false. So $\mathsf{RCA}_0$ does not prove $A$.
:::

::: theorem thm:soar-aca-conservative (ACA₀ and PA) {lean="none: Mathlib has no Peano arithmetic with its proofs"}

1. Let $A$ be a sentence of $\mathcal{L}_A$. Then $\mathsf{ACA}_0 \vdash A$ if and only if $\mathsf{PA} \vdash A$.
2. Let $A(X)$ be a formula of $\mathcal{L}_2$ with the free set variable $X$, with no other set variable, free or bound, and with no free number variable. Then $\mathsf{ACA}_0 \vdash A(X)$ if and only if $\mathsf{PA}(X) \vdash A(X)$. Here $t \in X$ and $X(t)$ are two ways to write one atomic formula.
:::

::: proof
*Part 1.* $\mathsf{ACA}_0$ has induction for each arithmetical formula, so it proves all axioms of $\mathsf{PA}$ and all their consequences. If $\mathsf{PA}$ does not prove $A$, take a model $M$ of $\mathsf{PA}$ in which $A$ is false. By part 2 of the lemma, $M$ with its definable subsets is a model of $\mathsf{ACA}_0$. The sentence $A$ speaks only about $M$, so it is still false.

*Part 2.* $\mathsf{ACA}_0$ proves induction for all arithmetical formulas with the parameter $X$, so it proves the axioms of $\mathsf{PA}(X)$. Now suppose that $\mathsf{PA}(X)$ does not prove $A(X)$. Then there is a model $(M, U)$ of $\mathsf{PA}(X)$ in which it is false. Part 3 of the lemma gives a model $(M, \mathcal{S})$ of $\mathsf{ACA}_0$ with $U \in \mathcal{S}$. If the free variable $X$ has the value $U$, then $A(X)$ is false in this model. So $\mathsf{ACA}_0$ does not prove $A(X)$.
:::

Which sentences are covered? In @thm:soar-rca-conservative and in part 1 of @thm:soar-aca-conservative: *all* sentences without set variables, free or bound. The number of quantifiers over numbers does not matter, so this is more than a theorem on $\Pi_2$ sentences. But a sentence that mentions a set, such as "each bounded rising sequence has a limit", is not covered. $\mathsf{PA}$ cannot even write it.

Two consequences follow at once. $\mathsf{ACA}_0$ does not prove $\mathrm{Con}_{\mathsf{PA}}$, because $\mathsf{PA}$ does not. And $\mathsf{RCA}_0$ does not prove induction for all $\Sigma^0_2$ formulas, as we said in @sec:soar-omega-models. For $\mathsf{I}\Sigma_1$ does not prove all axioms of $\mathsf{I}\Sigma_2$ (@thm:frag-consistency), and these are sentences without set variables. All ω-models satisfy these sentences. So no ω-model could show us this gap.

## The ordinal of ACA₀

Chapter 4 measured $\mathsf{PA}$ by the ordinal $\varepsilon_0$. What is the ordinal of $\mathsf{ACA}_0$? One wants to say: "it proves the same as $\mathsf{PA}$, so it has the same ordinal". But this is too fast. By @def:gent-proof-theoretic-ordinal the ordinal is about proofs of the formula $\mathrm{TI}_\sqsubset(X)$, which says that induction along the order $\sqsubset$ holds for the set $X$. This formula has a set variable. So part 1 of @thm:soar-aca-conservative says nothing about it. We need part 2.

::: corollary cor:soar-aca-ordinal (The ordinal of ACA₀) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
The proof-theoretic ordinal of $\mathsf{ACA}_0$ is $\varepsilon_0$.
:::

::: proof
The definition speaks of theories in the language $\mathcal{L}_A(X)$. So let $T$ be the set of all sentences $A(X)$ of $\mathcal{L}_A(X)$ such that $\mathsf{ACA}_0 \vdash A(X)$, with $X$ as a free set variable. The ordinal of $\mathsf{ACA}_0$ means the ordinal of $T$. By part 2 of @thm:soar-aca-conservative, $T$ is the set of all theorems of $\mathsf{PA}(X)$. So $T$ contains the axioms of $\mathsf{PA}(X)$, its theorems are true in $(\mathbb{N}, U)$ for each $U \subseteq \mathbb{N}$, and its ordinal is that of $\mathsf{PA}(X)$. This is $\varepsilon_0$ by @cor:gent-ordinal-of-pa.
:::

A formula $A(X)$ with a free set variable is provable exactly if $\forall X \, A(X)$ is. So $\mathsf{ACA}_0$ does not prove the sentence "each set satisfies induction up to $\varepsilon_0$".

::: check chk:soar-conservation

1. Is the sentence $\forall X \, \exists Y \, \forall n \, ( n \in Y \leftrightarrow n \notin X )$ covered by @thm:soar-rca-conservative?
2. Part 1 of @lem:soar-definable-sets needs collection. Where do parts 2 and 3 need it?
3. A friend proves with $\mathsf{ACA}_0$ that a certain program halts on each input. Does $\mathsf{PA}$ prove it?
:::
