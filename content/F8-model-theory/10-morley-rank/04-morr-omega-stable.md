---
title: Few types
---

Section 10.3 described a type with a rank by one formula. A theory in which each formula has a rank thus has few types. This section also proves the converse: a formula without a rank produces a tree, and the tree produces too many types.

::: definition def:morr-omega-stable (ω-stable and totally transcendental theories)
Let $T$ be a complete theory with infinite models.

1. Let $\kappa$ be an infinite cardinal. $T$ is *$\kappa$-stable* if $\lvert S_1(A) \rvert \leq \kappa$ for each model $\mathfrak{M}$ of $T$ and each $A \subseteq M$ with $\lvert A \rvert \leq \kappa$. An **ω-stable theory** is an $\aleph_0$-stable theory.
2. $T$ is a **totally transcendental theory** if each formula with parameters in a model of $T$ has a Morley rank different from $\infty$.
:::

A structure is called ω-stable if its theory is. The definition counts types in one variable. This is enough.

::: lemma lem:morr-stable-tuples (From one variable to many)
Let $T$ be $\kappa$-stable, $\mathfrak{M} \models T$ and $A \subseteq M$ with $\lvert A \rvert \leq \kappa$. Then $\lvert S_n(A) \rvert \leq \kappa$ for each $n \geq 1$.
:::

::: proof
We use induction on $n$. Let the claim hold for $n$. By @prop:mtyp-realize some elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ realizes each $p \in S_n(A)$. Choose a realization $b_p$ of each $p$. Let $q(x, y) \in S_{n+1}(A)$, where $x$ has length $n$, and let $p \in S_n(A)$ be the set of the formulas in $q$ without $y$. If $\theta_1, \dots, \theta_m \in q$, then the formula $\exists y \, (\theta_1 \wedge \dots \wedge \theta_m)$ is in $p$, so $b_p$ satisfies it. So the formulas $\theta(b_p, y)$ with $\theta \in q$ form a partial type. They form a complete type $q^* \in S_1(A \cup b_p)$, since $\theta$ or $\neg \theta$ is in $q$ for each $\theta(x, y)$. The pair $(p, q^*)$ determines $q$. There are at most $\kappa$ types $p$, and for each of them at most $\kappa$ types $q^*$. So $\lvert S_{n+1}(A) \rvert \leq \kappa \cdot \kappa = \kappa$.
:::

::: theorem thm:morr-totally-transcendental (Ranks and the number of types)
Let $T$ be a complete $\mathcal{L}$-theory with infinite models.

1. If $T$ is totally transcendental, then $\lvert S_n(A) \rvert \leq \max(\lvert A \rvert, \lvert \mathcal{L} \rvert)$ for each $n \geq 1$ and each subset $A$ of a model of $T$. So $T$ is $\kappa$-stable for each $\kappa \geq \lvert \mathcal{L} \rvert$.
2. If $T$ is not totally transcendental, then there are a countable subset $A$ of a model and an $n \geq 1$ with $\lvert S_n(A) \rvert \geq 2^{\aleph_0}$. So $T$ is not ω-stable.
3. Let $\mathcal{L}$ be countable. Then $T$ is ω-stable if and only if $T$ is totally transcendental, and then $T$ is $\kappa$-stable for each infinite $\kappa$.
:::

::: proof
*Part 1.* For $p \in S_n(A)$ choose a formula $\varphi_p \in p$ of rank $\operatorname{MR}(p)$ and degree $\operatorname{MD}(p)$. Let $\varphi_p = \varphi_q$. Both types contain this formula, and both have its rank. By part 1 of @prop:morr-type-formula they are equal. So $p \mapsto \varphi_p$ is injective. The number of the $\mathcal{L}(A)$-formulas is at most $\max(\lvert A \rvert, \lvert \mathcal{L} \rvert)$.

*Part 2.* Let $\varphi$ be a formula in $n$ variables with rank $\infty$. We may take its parameters in an $\aleph_0$-saturated model $\mathfrak{M}$. The ranks of the definable subsets of $M^n$ that are ordinals form a set, so some ordinal $\beta$ is larger than all of them. So a definable subset of $M^n$ of rank at least $\beta$ has rank $\infty$.

Let $\operatorname{MR}(X) = \infty$. Then $\operatorname{MR}(X) \geq \beta + 1$, so $X$ contains two disjoint definable sets of rank at least $\beta$. Both have rank $\infty$. So $X$ is the disjoint union of two definable sets of rank $\infty$: one of these two and its complement in $X$. We apply this again and again, starting with $\varphi_\emptyset = \varphi$. This gives a formula $\varphi_s$ of rank $\infty$ for each finite binary string $s$, such that $\varphi_s$ is equivalent to $\varphi_{s0} \vee \varphi_{s1}$ and no element satisfies both $\varphi_{s0}$ and $\varphi_{s1}$. @fig:morr-tree shows the tree.

Let $A$ be the set of the parameters of all $\varphi_s$. It is countable. For an infinite binary sequence $f$ let $f|k$ be the string of its first $k$ entries. The formulas $\varphi_{f|k}$ with $k \in \mathbb{N}$ imply each other downward: each $\varphi_{f|k}$ has solutions and implies $\varphi_{f|j}$ for $j \leq k$. So they form a partial type, and it lies in some $p_f \in S_n(A)$. If $f \neq g$, let $k$ be the first place where they differ, and let $s = f|k = g|k$. Then $p_f$ and $p_g$ contain the two formulas $\varphi_{s0}$ and $\varphi_{s1}$, one each. So $p_f \neq p_g$, and there are $2^{\aleph_0}$ types. By @lem:morr-stable-tuples, $T$ is not ω-stable.

*Part 3* follows from parts 1 and 2, with $\lvert \mathcal{L} \rvert = \aleph_0$.
:::

::: figure fig:morr-tree {fig=f8-morr-tree width=0.85}
The tree of formulas from a formula of rank $\infty$. Each formula is the disjunction of the two below it, and these two exclude each other. The tree has countably many formulas and $2^{\aleph_0}$ infinite paths. The marked path stands for one type. The picture stops after three levels.
:::

Chapter 12 studies theories that are $\kappa$-stable for some $\kappa$ only.

::: example ex:morr-stable-examples (Four theories)

1. *Algebraically closed fields.* Let $A$ be a countable subset of an algebraically closed field, and let $k$ be the subfield that it generates. Then $k$ is countable, and so is $k[x]$. A prime ideal of $k[x]$ is $0$ or is generated by one irreducible polynomial. So $S_1(k)$ is countable by @prop:mtyp-prime-ideals. Each type over $A$ extends to a type over $k$, so $S_1(A)$ is countable. The theories $\operatorname{ACF}_0$ and $\operatorname{ACF}_p$ are ω-stable. So they are totally transcendental, and each definable set has a rank.
2. *One equivalence relation with infinitely many infinite classes.* Let $A$ be a countable set. A type over $A$ makes $x$ an element of $A$, a new element in the class of some $a \in A$, or an element of no such class. As in @ex:morr-classes there are no other types, so the theory is ω-stable.
3. *Dense orders.* The set $S_1(\mathbb{Q})$ has $2^{\aleph_0}$ elements (@exr:mtyp-count-cuts), so the theory of $(\mathbb{Q}, <)$ is not ω-stable. By part 1 of the theorem some formula has no rank, in line with @ex:morr-dense-order.
4. *An uncountable language.* Let $\mathcal{L}$ have constants $c_i$ for $i \in \mathbb{R}$, and let $T$ say that they are different. As in a set without structure, all ranks are finite (Section 10.7), so $T$ is totally transcendental. But $S_1(\emptyset)$ contains the $2^{\aleph_0}$ types $x = c_i$, and $T$ is not ω-stable. In an uncountable language only one direction holds, by part 2.
:::

To show that a theory is not ω-stable, find a tree, for example from the cosets of a descending chain of definable groups, as @exr:morr-integers shows for $(\mathbb{Z}, +)$.

::: pitfall pit:morr-unstable-definable (One bad formula is enough)
Being ω-stable is a property of all definable sets together. The field $\mathbb{C}$ with a predicate for $\mathbb{R}$ is not ω-stable. The order of $\mathbb{R}$ is definable in it, and this is enough by @exr:morr-orders: $x < y$ if and only if $y - x$ is a nonzero square of an element of $\mathbb{R}$.
:::

::: check chk:morr-omega-stable

1. Show directly from the definition that the theory of an infinite set in the empty language is $\kappa$-stable for each infinite $\kappa$. How many $1$-types are there over a set $A$?
2. Let $T$ be ω-stable. Show that $T$ is small in the sense of @def:omty-small-theory if its language is countable.
:::
