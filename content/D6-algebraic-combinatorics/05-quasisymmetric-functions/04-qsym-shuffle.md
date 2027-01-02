---
title: The shuffle product
---

The fundamental lemma turns questions about posets into questions about words. In this section we apply it to a poset made of two chains side by side. The result multiplies the functions $F_\alpha$, and the product has nonnegative coefficients in the basis $F_\alpha$.

## Shuffles of words

We use the descent set of @def:pst-descent for any word $u = u_1 \cdots u_k$ of distinct integers: $\operatorname{Des}(u)$ is the set of the $j \in \{1, \dots, k - 1\}$ with $u_j > u_{j+1}$. Let $u$ and $v$ be two such words with no common letter, of the lengths $k$ and $l$. A **shuffle** of $u$ and $v$ is a word of length $k + l$ that contains $u$ and $v$ as subsequences. So the letters of $u$ keep their order, and so do the letters of $v$. Let $\operatorname{Sh}(u, v)$ be the set of the shuffles. A shuffle is fixed by the set of the $k$ places that carry the letters of $u$, so $\operatorname{Sh}(u, v)$ has $\binom{k + l}{k}$ elements.

For $u = 21$ and $v = 3$, the letter $3$ can stand in three places. The shuffles are

$$ 213 , \qquad 231 , \qquad 321 , $$

with the descent sets $\{1\}$, $\{2\}$ and $\{1, 2\}$.

## The product rule

::: theorem thm:qsym-shuffle (The shuffle product) {lean="none: Mathlib has no quasisymmetric functions"}
Let $u$ and $v$ be words of distinct integers with no common letter, of the lengths $k$ and $l$. Let $n = k + l$.

1. The product of two fundamental functions is
$$ F_{k, \operatorname{Des}(u)} \, F_{l, \operatorname{Des}(v)} = \sum_{w \in \operatorname{Sh}(u, v)} F_{n, \operatorname{Des}(w)} . $$ {#eq:qsym-shuffle}
2. For each $S \subseteq \{1, \dots, n - 1\}$, the number of shuffles $w \in \operatorname{Sh}(u, v)$ with $\operatorname{Des}(w) = S$ depends only on $k$, $l$, $\operatorname{Des}(u)$ and $\operatorname{Des}(v)$.
:::

::: proof
For part 1, let $P$ be the disjoint union of the chains $a_1 <_P \dots <_P a_k$ and $b_1 <_P \dots <_P b_l$. No $a_i$ is comparable with a $b_j$. The letters of $u$ and $v$ are $n$ distinct integers. Let $\theta$ give $a_i$ the rank of $u_i$ among these $n$ integers, and $b_j$ the rank of $v_j$. Then $\theta \colon P \to \{1, \dots, n\}$ is a labeling, and the comparisons between the labels are the comparisons between the letters.

A map $\sigma$ on $P$ is a $(P, \theta)$-partition exactly when its restrictions to the two chains are P-partitions of the chains, with the labels that $\theta$ gives them. Only the comparisons between labels enter the definition. So we may replace these labels by $1, \dots, k$ and $1, \dots, l$ in the same order. The equivalence holds because the conditions of @def:qsym-p-partition only speak about comparable pairs, and these lie in one chain. The monomial of $\sigma$ is the product of the monomials of the two restrictions. So $K_{P, \theta}$ is the product of the functions of the two chains. By the case of a chain in @sec:qsym-p-partitions, these are $F_{k, \operatorname{Des}(u)}$ and $F_{l, \operatorname{Des}(v)}$.

A linear extension of $P$ keeps the order of the $a_i$ and the order of the $b_j$. It can mix the two lists in any way. Replace each $a_i$ by $u_i$ and each $b_j$ by $v_j$. This gives a bijection from the linear extensions to $\operatorname{Sh}(u, v)$. The word of the linear extension in $\mathcal{L}(P, \theta)$ has the same descents as the shuffle, since $\theta$ keeps the comparisons. So @thm:qsym-fundamental-lemma gives @eq:qsym-shuffle.

For part 2, let $c_S$ be the number of shuffles with the descent set $S$. By part 1, $\sum_S c_S F_{n, S}$ equals the left side of @eq:qsym-shuffle, which depends only on $k$, $l$, $\operatorname{Des}(u)$ and $\operatorname{Des}(v)$. The $F_{n, S}$ are linearly independent by part 4 of @prop:qsym-bases. So the coefficients $c_S$ are fixed by the left side.
:::

For $u = 21$ and $v = 3$ the theorem gives

$$ F_{2, \{1\}} \, F_{1, \varnothing} = F_{3, \{1\}} + F_{3, \{2\}} + F_{3, \{1, 2\}} . $$ {#eq:qsym-shuffle-example}

Part 2 can look strange at first. Take $u = 31$ and $v = 2$ instead. The descent sets are again $\{1\}$ and $\varnothing$. The shuffles are $231$, $321$ and $312$, a different set of words. But their descent sets $\{2\}$, $\{1, 2\}$ and $\{1\}$ are the same as before. The package checks @eq:qsym-shuffle-example with the poset of two chains and with its product of $M_\alpha$.

Each pair of sets occurs in the theorem. Given $D \subseteq \{1, \dots, k - 1\}$ and $E \subseteq \{1, \dots, l - 1\}$, choose a permutation $u \in S_k$ with the descent set $D$. For example, write $k, k - 1, \dots, 1$, cut this row after the places in $D$, and reverse each piece. Choose $v$ with the descent set $E$ in the letters $k + 1, \dots, k + l$ in the same way. So the theorem multiplies any two fundamental functions. The product of $F_\alpha$ and $F_\beta$ is a sum of $F_\gamma$ with coefficients $\ge 0$, and the sum of the coefficients is $\binom{k + l}{k}$.

## Permutations and the power of $h_1$

A word with one letter has no descent, and $F_{1, \varnothing} = h_1$. Apply part 1 of @thm:qsym-shuffle $n - 1$ times, to the words $1$, $2$, $\dots$, $n$. Their shuffles are all permutations of $\{1, \dots, n\}$, so

$$ h_1^n = \sum_{w \in S_n} F_{n, \operatorname{Des}(w)} . $$ {#eq:qsym-h1n}

This is also the fundamental lemma for an antichain with $n$ elements. We use one more fact about the coefficients. The monomial $x_1 x_2 \cdots x_n$ has the coefficient $1$ in each $F_{n, D}$. Indeed, its one weakly increasing sequence of indices is $1, 2, \dots, n$, and it increases strictly at each place. So for $f \in \operatorname{QSym}^n$ written as $\sum_D c_D F_{n, D}$, the coefficient of $x_1 \cdots x_n$ is $\sum_D c_D$. For $h_1^n$ this gives $n!$, the number of ways to expand the product.

::: check chk:qsym-shuffle
1. List the shuffles of $12$ and $3$, and expand $F_{2, \varnothing} F_{1, \varnothing}$ in the basis $F_\alpha$.
2. Use @eq:qsym-shuffle-example to write $F_{11} F_1$ as a sum of $F_\alpha$ with compositions $\alpha \vDash 3$.
3. List the six shuffles of $u = 21$ and $v = 43$ with their descent sets. Which descent set occurs twice?
:::
