---
title: A lower bound by counting
---

Section 2 gave the upper bound $R(k, k) < 4^{k-1}$. A lower bound needs a coloring of a large complete graph with no red $K_k$ and no blue $K_k$. One way is to build such a coloring by hand.

::: example ex:ram-blocks (A coloring by blocks)
Let $k \ge 2$ and $n = (k - 1)^2$. Split the vertices of $K_n$ into $k - 1$ blocks of $k - 1$ vertices each. Color an edge red if its ends lie in the same block, and blue otherwise. A red $K_k$ would lie inside one block, which has only $k - 1$ vertices. A blue $K_k$ would have its $k$ vertices in different blocks, and there are only $k - 1$ blocks. So $R(k, k) > (k - 1)^2$.
:::

This bound grows like $k^2$, while the upper bound grows like $4^k$. For decades nobody could build colorings that are much better. In 1947 P. Erdős proved that good colorings of exponential size exist, by an argument that builds none of them [@erdos1947].

## Most colorings are good

::: theorem thm:erdos-lower-bound (Erdős's lower bound)
For each $k \ge 3$, $R(k, k) > 2^{k/2}$.
:::

::: proof
Let $n = \lfloor 2^{k/2} \rfloor$. We count the colorings of the edges of $K_n$ in red and blue, with the vertices $1, \dots, n$. There are $\binom{n}{2}$ edges, so by the product rule (@thm:product-rule) there are $2^{\binom{n}{2}}$ colorings. Call a coloring bad if it has a red $K_k$ or a blue $K_k$.

Fix a set $S$ of $k$ vertices. The colorings in which $S$ is monochromatic give the $\binom{k}{2}$ edges inside $S$ one common color, red or blue, and the other edges any color. So there are $2 \cdot 2^{\binom{n}{2} - \binom{k}{2}}$ of them. Each bad coloring makes at least one of the $\binom{n}{k}$ sets $S$ monochromatic. So the number of bad colorings is at most
$$ \binom{n}{k} \cdot 2 \cdot 2^{\binom{n}{2} - \binom{k}{2}} = 2^{\binom{n}{2}} \cdot \binom{n}{k} \, 2^{1 - \binom{k}{2}} . $$
We show that the factor $\binom{n}{k} 2^{1 - \binom{k}{2}}$ is less than 1. Since $\binom{n}{k} \le n^k / k!$ and $n \le 2^{k/2}$,
$$ \binom{n}{k} \, 2^{1 - \binom{k}{2}} \le \frac{2^{k^2/2}}{k!} \cdot 2^{1 - k^2/2 + k/2} = \frac{2^{1 + k/2}}{k!} . $$ {#eq:ram-erdos-factor}
For $k = 3$ the right side is $2^{2.5}/6 < 5.7/6 < 1$. When $k$ grows by 1, the numerator grows by the factor $\sqrt{2}$ and the denominator by the factor $k + 1 \ge 4$. So the right side is less than 1 for every $k \ge 3$.

So fewer than $2^{\binom{n}{2}}$ colorings are bad, and some coloring of $K_n$ is good. Then $R(k, k) > n$. Since $R(k, k)$ is an integer and $n = \lfloor 2^{k/2} \rfloor$, this gives $R(k, k) \ge n + 1 > 2^{k/2}$.
:::

::: lean thm:erdos-lower-bound
:::

Together with @eq:ram-four-k,
$$ \sqrt{2}^{\,k} < R(k, k) < 4^{k} \quad \text{for } k \ge 3 . $$ {#eq:ram-diagonal}
Both bounds are exponential in $k$, but with different bases. For $k = 10$ they give $32 < R(10, 10) < 4^9 = 262\,144$. Closing this gap is one of the main open problems of combinatorics. In 2023 M. Campos, S. Griffiths, R. Morris and J. Sahasrabudhe lowered the base 4 of the upper bound to $4 - \varepsilon$ for a small fixed $\varepsilon > 0$ [@campos2026]. Nobody has raised the base $\sqrt{2}$ of the lower bound since 1947.

## The probabilistic view

The proof shows more than existence. For $k = 20$ and $n = 1024$, the factor of @eq:ram-erdos-factor is at most $2^{11}/20! < 10^{-15}$. So less than one coloring in $10^{15}$ is bad: almost every coloring of $K_{1024}$ has no monochromatic $K_{20}$. Yet nobody knows how to write down one such coloring. Each explicit construction known today is far weaker.

::: remark rem:ram-random (Counting as probability)
Choose the color of each edge by a fair coin, independently. Then each coloring has the probability $2^{-\binom{n}{2}}$, and the proof says that a random coloring is bad with a probability less than 1. This is the start of the probabilistic method, which Chapter 15 develops: @prop:dp-random-graph gives the same proof in the language of expectations.
:::

The proof gives an exponential bound because it never asks how a good coloring looks. It compares two numbers. The good colorings outnumber the bad ones, so a good one exists.

::: pitfall pit:ram-not-a-construction (A proof of existence is not an algorithm)
The counting proof does not tell you how to find a good coloring. You can pick a random coloring, and it is good with a high probability. But to check that it is good, you must test all $\binom{n}{k}$ sets of $k$ vertices. For $n = 1024$ and $k = 20$, that number has more than 40 digits.
:::

::: check chk:ram-erdos
1. Compute the bound of @ex:ram-blocks and the bound of @thm:erdos-lower-bound for $k = 4, 10, 20$. From which $k$ on is the counting bound larger?
2. In the proof with $k = 4$, $n = 4$: how many colorings does $K_4$ have, and how many make the set of all four vertices monochromatic?
3. Why does the proof need $n \le 2^{k/2}$ and not $n \le 2^{k}$?
:::
