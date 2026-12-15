---
title: "Divisibility and inequalities"
---

Induction is not only for sums. Any statement about all whole numbers can be a row of dominoes, if each statement leads to the next one. This section proves facts about divisibility and inequalities between powers.

## Divisibility

For the step, write the expression for $n + 1$ as the expression for $n$ plus a part that is [[divisible]] by the same number.

::: proposition prop:dmn-three (A multiple of 3)
For every whole number $n \ge 1$, the number $n^3 + 2n$ is divisible by 3.
:::

::: proof
Base case. For $n = 1$, $n^3 + 2n = 3$, which is divisible by 3.

Induction step. Assume that $n^3 + 2n$ is divisible by 3 for some $n \ge 1$. We must show that $(n + 1)^3 + 2(n + 1)$ is divisible by 3. Expand:
$$ (n + 1)^3 + 2(n + 1) = n^3 + 3n^2 + 3n + 1 + 2n + 2 = (n^3 + 2n) + 3(n^2 + n + 1). $$
The first part is divisible by 3 by the induction hypothesis, and the second part is 3 times a whole number. So the sum is divisible by 3.

By induction, the statement is true for every $n \ge 1$.
:::

::: proposition prop:dmn-five (Powers of 5)
For every whole number $n \ge 1$, the number $5^n - 1$ is divisible by 4.
:::

::: proof
Base case. $5^1 - 1 = 4$.

Induction step. Assume that $5^n - 1$ is divisible by 4 for some $n \ge 1$. Then
$$ 5^{n + 1} - 1 = 5 \cdot 5^n - 5 + 4 = 5(5^n - 1) + 4. $$
Both parts are divisible by 4, so $5^{n + 1} - 1$ is divisible by 4. By induction, the statement is true for every $n \ge 1$.
:::

A second proof uses the [[geometric-sum]]: $5^n - 1 = (5 - 1)(5^{n - 1} + \dots + 5 + 1)$, and the first factor is 4.

## A row that starts later

Some statements are false for small $n$ and true from some point on. Then the row of dominoes starts at a later domino.

::: theorem thm:dmn-from-m (Induction from a start value)
Let $m$ be a whole number, and let $P(n)$ be a statement for each whole number $n \ge m$. If $P(m)$ is true, and for every $n \ge m$ the statement $P(n)$ implies $P(n + 1)$, then $P(n)$ is true for every $n \ge m$.
:::

::: proof
Let $Q(k)$ be the statement $P(m + k - 1)$ for $k \ge 1$. Then $Q(1)$ is $P(m)$, which is true. If $Q(k)$ is true, then $P(m + k - 1)$ is true, so $P(m + k)$ is true, and this is $Q(k + 1)$. By @thm:dmn-principle, $Q(k)$ is true for every $k \ge 1$, so $P(n)$ is true for every $n \ge m$.
:::

The start value can be 0. The inequality of Bernoulli in S18, $(1 + r)^n \ge 1 + nr$ for $r \ge -1$, was proved from $n = 0$ by this method (@prop:dbl-bernoulli). Look at that proof again: it has a base case, an induction hypothesis and an induction step.

## Powers against squares

Which is larger, $2^n$ or $n^2$? @fig:dmn-race shows the first values.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $2^n$ | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
| $n^2$ | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 |

The power wins at $n = 1$, ties at $n = 2$, loses at $n = 3$, ties at $n = 4$, and then wins at each $n$ in the table. The table cannot tell us about $n = 1000$, but induction from $m = 5$ can.

::: figure fig:dmn-race {fig=s20-dmn-race width=0.55}
The values of $2^n$, dots, and $n^2$, rings, for $n = 1$ to $8$. From $n = 5$ on, the dots are above the rings, and the gap grows.
:::

::: proposition prop:dmn-race (Powers of 2 beat squares)
For every whole number $n \ge 5$, $2^n > n^2$.
:::

::: proof
Base case. For $n = 5$, $2^5 = 32 > 25 = 5^2$.

Induction step. Assume $2^n > n^2$ for some $n \ge 5$. We must show $2^{n + 1} > (n + 1)^2$. By the induction hypothesis, $2^{n + 1} = 2 \cdot 2^n > 2n^2$. It is enough to show $2n^2 \ge (n + 1)^2$, that is, $n^2 \ge 2n + 1$. For $n \ge 5$, $n^2 = n \cdot n \ge 5n = 2n + 3n > 2n + 1$. So $2^{n + 1} > 2n^2 > (n + 1)^2$.

By @thm:dmn-from-m, $2^n > n^2$ for every $n \ge 5$.
:::

The step works for $n \ge 3$, but the statement is false for $n = 3$ and $n = 4$. A step without a true base case proves nothing. The base case must be checked at the start value, and the step must work from there on.

## Products against powers

Let $q_n = 1 \cdot 2 \cdot 3 \cdots n$ be the product of the first $n$ whole numbers. The first values are $1, 2, 6, 24, 120$. The powers $2^n$ are $2, 4, 8, 16, 32$.

::: proposition prop:dmn-product (Products beat powers of 2)
For every whole number $n \ge 4$, $1 \cdot 2 \cdots n > 2^n$.
:::

::: proof
Base case. For $n = 4$, $1 \cdot 2 \cdot 3 \cdot 4 = 24 > 16 = 2^4$.

Induction step. Assume $q_n > 2^n$ for some $n \ge 4$. Then $q_{n + 1} = q_n \cdot (n + 1) > 2^n (n + 1) > 2^n \cdot 2 = 2^{n + 1}$, because $n + 1 \ge 5 > 2$.

By @thm:dmn-from-m, $q_n > 2^n$ for every $n \ge 4$.
:::

In the step for $2^n$, each new factor is 2. In the step for $q_n$, each new factor is $n + 1$, which grows. That is why the product wins.

::: check chk:dmn-divisibility
1. Prove by induction that $3^n - 1$ is even for every $n \ge 1$.
2. Write $(n + 1)^3 - (n + 1)$ as $(n^3 - n)$ plus a second part. Which number divides the second part?
3. For which $n$ from 1 to 6 is $3^n > n^3 + 1$ true? Which start value would a proof by induction need?
4. Find the least whole number $m$ with $1 \cdot 2 \cdots m > 3^m$.
:::
