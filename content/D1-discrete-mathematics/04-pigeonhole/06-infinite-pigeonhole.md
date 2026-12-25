---
title: The infinite pigeonhole principle
---

Put infinitely many objects into finitely many boxes. Then some box gets infinitely many of them. This is the infinite form of the principle. It counts nothing, but it has the same shape as @thm:pigeonhole, and it is the first step of Ramsey theory in Chapter 14.

::: theorem thm:pigeonhole-infinite (Infinite pigeonhole principle)
Let $A$ be an [[infinite-set|infinite set]], $B$ a [[finite-set|finite]] set, and $f : A \to B$ a function. Then some fiber $f^{-1}(b)$ with $b \in B$ is infinite.
:::

::: lean thm:pigeonhole-infinite
:::

This is the **infinite pigeonhole principle**. In other words: a finite union of finite sets is finite.

::: proof
Suppose that each fiber $f^{-1}(b)$ is finite. The fibers are disjoint and their union is $A$, so by @thm:sum-rule the set $A$ is finite with $\lvert A \rvert = \sum_{b \in B} \lvert f^{-1}(b) \rvert$. This contradicts the assumption that $A$ is infinite.
:::

The proof does not say which fiber is infinite, and often nobody knows. Write out the decimal digits of $\pi = 3.14159\ldots$. There are infinitely many places and ten digits, so some digit occurs at infinitely many places. Since $\pi$ is irrational, its decimal expansion does not end in a repeated block, so at least two digits occur infinitely often. But no one has proved that the digit 7 occurs infinitely often. Mathlib states @thm:pigeonhole-infinite as `Finite.exists_infinite_fiber`.

For sequences, the theorem reads as follows.

::: corollary cor:pig-constant-subsequence (A constant subsequence)
Let $(a_n)_{n \ge 1}$ be a sequence that takes only finitely many values. Then $(a_n)$ has a constant subsequence.
:::

::: proof
Apply @thm:pigeonhole-infinite to the map $n \mapsto a_n$ from the positive integers to the finite set of values. Some value $v$ has an infinite fiber $\{n_1 < n_2 < n_3 < \cdots\}$, and $a_{n_1}, a_{n_2}, \dots$ is a subsequence with all terms equal to $v$.
:::

::: lean cor:pig-constant-subsequence
:::

## Infinite monotone subsequences

The Erdős-Szekeres theorem has an infinite form. Its proof uses @thm:pigeonhole-infinite again and again, and this repeated use is the pattern of the infinite Ramsey theorem in Chapter 14.

::: proposition prop:pig-infinite-monotone (Infinite monotone subsequences)
Every sequence $(a_n)_{n \ge 1}$ of real numbers has a subsequence that is strictly increasing or one that does not increase.
:::

::: proof
For indices $i < j$ call the pair $(i, j)$ *up* if $a_i < a_j$, and *down* if $a_i \ge a_j$. We choose indices $i_1 < i_2 < \cdots$ and infinite sets $S_0 \supseteq S_1 \supseteq \cdots$ step by step.

Start with $S_0 = \{1, 2, 3, \dots\}$. At step $k \ge 1$ let $i_k$ be the least element of $S_{k-1}$. Each $j$ in $S_{k-1}$ with $j > i_k$ makes the pair $(i_k, j)$ up or down; this is a map from an infinite set to a set of two colours. By @thm:pigeonhole-infinite one colour, call it $c_k$, has an infinite fiber, and we let $S_k$ be that fiber. Then $S_k \subseteq S_{k-1}$, all elements of $S_k$ are larger than $i_k$, and the pair $(i_k, j)$ has the colour $c_k$ for each $j \in S_k$.

Since $i_l \in S_{l-1} \subseteq S_k$ for $l > k$, each pair $(i_k, i_l)$ with $k < l$ has the colour $c_k$: the colour depends only on the first index. Now apply @thm:pigeonhole-infinite once more, to the map $k \mapsto c_k$. Some colour $c$ is the colour $c_k$ for infinitely many $k$, say $k_1 < k_2 < \cdots$. If $c$ is up, then $a_{i_{k_1}} < a_{i_{k_2}} < \cdots$; if $c$ is down, then $a_{i_{k_1}} \ge a_{i_{k_2}} \ge \cdots$.
:::

::: lean prop:pig-infinite-monotone
:::

N1 Chapter 3 proves the same fact with peaks, terms that are at least as large as every later term, and uses it for the Bolzano-Weierstrass theorem. The proof here uses no order on the real numbers beyond the comparison of two terms, so it works for any rule that gives each pair one of two colours. That is the infinite Ramsey theorem for pairs, and Chapter 14 proves it with the same steps.

@thm:erdos-szekeres is a finite form of the proposition with a bound: $rs + 1$ terms are enough. The infinite form has no bound to state. In Chapter 14 the two forms come together again in the Ramsey numbers.

::: check chk:pig-infinite
1. Show that among any infinitely many integers, infinitely many have the same remainder on division by 7.
2. Does @thm:pigeonhole-infinite hold when $B$ is infinite? Give an example.
3. Run the proof of @prop:pig-infinite-monotone for three steps on $a_n = (-1)^n/n$. Which colours $c_1, c_2, c_3$ come out, and which monotone subsequence does the proof give?
:::
