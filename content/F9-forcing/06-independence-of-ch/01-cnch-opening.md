---
title: Two reals, a million reals, $\omega_2$ reals
---

Take the finite partial functions from $2 \times \omega$ to $2$. Such a condition decides finitely many entries in a table with two rows. For example, let
$$ p = \{((0, 0), 1),\ ((0, 1), 0),\ ((1, 0), 1)\} . $$
In row $0$ we know the first two entries, $1$ and $0$. In row $1$ we know the first entry, $1$. So far the rows agree. Now add the pair $((1, 1), 1)$. We get a stronger condition, and it says that the rows differ in column $1$. (Recall that a stronger condition is a *larger* function. It leaves less open, and in the order of the poset it is the *smaller* one.)

## Two rows, then many

In the whole chapter $M$ is a countable transitive model of ZFC, if nothing else is said. Let $G$ be generic over $M$ on this poset. The poset is $\operatorname{Fn}(2 \times \omega, 2)$, and it is in $M$. The function $g = \bigcup G$ fills the whole table (@prop:fpos-generic-function). Write $g_0$ and $g_1$ for the two rows. What we did with $p$ we can do with each condition. It is finite, so some column $n$ is empty in both rows. There we put $0$ in row $0$ and $1$ in row $1$. So the set of the conditions that make the rows different is dense. It is in $M$, and $G$ meets it. Hence $g_0 \ne g_1$ in $M[G]$.

For a table with a million rows we need one dense set for each pair of rows. These are about $5 \cdot 10^{11}$ sets, and $G$ meets them all, since it meets each dense set in $M$. Nothing in the argument asks how many rows there are.

::: lemma lem:cnch-rows (New reals in rows)
Let $\kappa \in M$ be an infinite cardinal of $M$. Let $G$ be generic on $\operatorname{Fn}(\kappa \times \omega, 2)$ over $M$, let $g = \bigcup G$, and let $g_\alpha(n) = g(\alpha, n)$ for $\alpha < \kappa$ and $n \in \omega$.

1. The reals $g_\alpha$ with $\alpha < \kappa$ are pairwise different.
2. No $g_\alpha$ is in $M$.

So in $M[G]$ the map $\alpha \mapsto g_\alpha$ is a one-to-one function from $\kappa$ into $2^\omega$.
:::

::: proof
*Part 1.* Let $\alpha \ne \beta$. The set of the conditions $p$ with $p(\alpha, n) \ne p(\beta, n)$ for some $n$ is in $M$. It is dense, since we can use a column in which $p$ decides nothing. So $G$ meets it.

*Part 2.* Let $x \in 2^\omega$ be in $M$. The set of the conditions $p$ with $p(\alpha, n) \ne x(n)$ for some $n$ is in $M$, since $M$ contains $x$. It is dense: take an $n$ for which $p(\alpha, n)$ is not decided, and add the value $1 - x(n)$. So $G$ meets it, and $g_\alpha \ne x$.

The function $g$ is in $M[G]$, and $M[G]$ is a model of ZFC. So the map $\alpha \mapsto g_\alpha$ is in $M[G]$.
:::

@fig:cnch-opening at the start of the chapter shows the table and one condition.

## Too many reals for CH?

The [[continuum-hypothesis]] says $2^{\aleph_0} = \aleph_1$: each infinite set of reals has the size of $\omega$ or the size of the whole line. To make it false we want $\aleph_2$ different reals. So take $\kappa = \omega_2^M$, the ordinal that $M$ calls $\omega_2$. By the lemma, $M[G]$ has a one-to-one map from $\omega_2^M$ into its reals. If $\omega_2^M$ is also the second uncountable cardinal *in* $M[G]$, then
$$ 2^{\aleph_0} \ge \aleph_2 \quad \text{is true in } M[G], $$
and CH is false there.

The "if" is the danger. The set $\omega_2^M$ is an ordinal. Being a cardinal means that there is *no* map of a certain kind, and $M[G]$ has more maps than $M$. A new map could go from $\omega$ onto $\omega_1^M$. Then $\omega_2^M$ would be at most $\omega_1^{M[G]}$, and we would have proved nothing about CH.

This is not an empty fear. The poset $\operatorname{Fn}(\omega, \omega_1^M)$ gives a map $g$ from $\omega$ onto $\omega_1^M$, and in its extension $\omega_1^M$ is a countable ordinal. How is this poset different from ours? Look at the questions that a person in $M$ can ask.

- For $\operatorname{Fn}(\omega, \omega_1^M)$ ask: "what is $g(0)$?" The conditions $\{(0, \alpha)\}$ with $\alpha < \omega_1^M$ give $\aleph_1$ different answers, and any two of them are incompatible.
- For $\operatorname{Fn}(\kappa \times \omega, 2)$ ask: "what is $g(5, 0)$?" There are two answers. Ask: "in which column does row $5$ have its first $1$?" There are countably many answers.

Different answers come from incompatible conditions. So the number of answers is at most the size of an antichain. This gives our aim for the next two sections:

- in Section 6.2 we show that all antichains of $\operatorname{Fn}(\kappa \times \omega, 2)$ in $M$ are countable in $M$, for each $\kappa$;
- in Section 6.3 we show that such a poset leaves every cardinal a cardinal.

::: pitfall
Do not say "$\kappa$ is large in $M$, so we add uncountably many reals to $M$". Seen from outside, $\kappa$ is a countable ordinal, since $M$ is a countable set, and so $M[G]$ has only countably many reals. The statement "$2^{\aleph_0} \ge \aleph_2$" is a statement *in* $M[G]$. It says that $M[G]$ contains no map from its $\omega_1$ onto its reals.
:::

::: check chk:cnch-opening
1. Let $p$ be the condition at the start of this section. How many conditions with four elements extend $p$, use only the columns $0$, $1$ and $2$, and make the rows different?
2. For $\kappa$ rows, show that each finite sequence of zeros and ones is the start of some row $g_\alpha$.
3. Name a question about the function $g$ of $\operatorname{Fn}(\kappa \times \omega, 2)$ that has exactly four answers, and give the four conditions.
4. Which of these are true: $\omega_1^M \le \omega_1^{M[G]}$ for each poset; $\omega_1^M = \omega_1^{M[G]}$ for each poset; $\omega_2^M$ is a countable set in $\mathbf{V}$?
:::
