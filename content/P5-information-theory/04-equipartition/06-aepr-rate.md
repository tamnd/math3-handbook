---
title: The entropy rate
---

The letters of a text are not independent. After "q" comes "u", and after a full stop comes a space. The lamp of @ex:entr-switch has the same property in a small form: it starts on or off with equal chances, and each day it changes with the chance $0.1$. Each day is a fair bit, but the record of $1000$ days has only $469.5$ bits, because
$$ H(X^{1000}) = H(X_1) + \sum_{k=2}^{1000} H(X_k \mid X^{k-1}) = 1 + 999 \cdot h(0.1) = 469.5 . $$ {#eq:aepr-lamp}
So one day costs $0.469$ bits in the long run. We want such a number for each source with a memory. It needs one condition: the rules of the source do not change with time.

::: definition def:aepr-stationary (Stationary source) {lean="none: Mathlib has the condition on the shift as MeasureTheory.MeasurePreserving"}
A source with the finite alphabet $\mathcal{X}$ is a sequence $X_1, X_2, \ldots$ of random variables with values in $\mathcal{X}$. It is stationary if for each $n \ge 1$ and each word $w \in \mathcal{X}^n$
$$ \mathbb{P}(X_2 X_3 \ldots X_{n+1} = w) = \mathbb{P}(X_1 X_2 \ldots X_n = w) . $$ {#eq:aepr-stationary}
:::

If we apply @eq:aepr-stationary again and again, we see that each block $X_{m+1} \ldots X_{m+n}$ has the same law as $X_1 \ldots X_n$. In particular all letters have the law of $X_1$. Independent letters with one law are stationary. So is the lamp: each word $w$ has the probability $\frac12 \cdot 0.1^j \cdot 0.9^{n - 1 - j}$, where $j$ is the number of changes in $w$, and this does not depend on the day on which the word starts. A lamp that is surely on at the first day is not stationary.

For a stationary source there are two natural numbers for the cost of one letter. The first is the mean $\frac1n H(X^n)$ over a long block. The second is $H(X_n \mid X^{n-1})$, the uncertainty of the next letter if all letters before it are known. They have the same limit.

::: theorem thm:aepr-rate-exists (Entropy rate) {lean="none: not in Mathlib"}
Let $X_1, X_2, \ldots$ be a stationary source with the finite alphabet $\mathcal{X}$.

1. The numbers $H(X_n \mid X^{n-1})$ do not increase with $n$. They have a limit $\overline H \ge 0$.
2. $\frac1n H(X^n) \to \overline H$. The number $\overline H$ is the **entropy rate** of the source. For all $n \ge 1$ we have $\frac1n H(X^n) \ge H(X_n \mid X^{n-1}) \ge \overline H$.
3. $\overline H \le H(X_1)$, with equality exactly if the letters $X_1, X_2, \ldots$ are independent.

For $n = 1$ we read $H(X_n \mid X^{n-1})$ as $H(X_1)$.
:::

::: proof
*Part 1.* Write $h_n = H(X_n \mid X^{n-1})$. Without $X_1$ in the condition the entropy can only grow, by @thm:entr-conditioning. Then we shift by one place:
$$ h_{n+1} = H(X_{n+1} \mid X_1 X_2 \ldots X_n) \le H(X_{n+1} \mid X_2 \ldots X_n) = H(X_n \mid X_1 \ldots X_{n-1}) = h_n . $$ {#eq:aepr-decrease}
The third step uses that the source is stationary, since a conditional entropy depends only on the joint law. A sequence that does not increase and stays $\ge 0$ has a limit $\overline H \ge 0$.

*Part 2.* By the chain rule (@thm:entr-chain-rule), $\frac1n H(X^n)$ is the mean of $h_1, \ldots, h_n$. Each of these numbers is at least $h_n$, and $h_n \ge \overline H$. This is the last claim. For the limit let $m \ge 1$ be fixed and $n > m$. The first $m$ numbers are at most $h_1$ and the others are at most $h_{m+1}$, so
$$ \overline H \le \frac1n H(X^n) \le \frac{m h_1 + (n - m) h_{m+1}}n . $$ {#eq:aepr-mean-limit}
For $n \to \infty$ the right side tends to $h_{m+1}$. For large $m$ this is as close to $\overline H$ as we like.

*Part 3.* We have $\overline H \le h_n \le h_1 = H(X_1)$ for all $n$. If the letters are independent, then $h_n = H(X_n) = H(X_1)$ for all $n$, and $\overline H = H(X_1)$. Now let $\overline H = H(X_1)$. Then $h_n = H(X_1) = H(X_n)$ for all $n$, that is $H(X_n \mid X^{n-1}) = H(X_n)$. By @thm:entr-conditioning the letter $X_n$ is independent of the word $X^{n-1}$. So $\mathbb{P}(X^n = x^n) = \mathbb{P}(X^{n-1} = x^{n-1}) \, \mathbb{P}(X_n = x_n)$. By induction the probability of each word is the product over its letters, which means that all letters are independent.
:::

The name is short for "entropy for each letter". The unit is bits for each letter, and $\overline H$ lies between $0$ and $\log \lvert \mathcal{X} \rvert$. By part 2, $H(X^n) \ge n \overline H$ for each $n$, so a finite block never costs less than the rate says.

::: example ex:aepr-two-extremes (Two sources with fair letters)
Let $X_1, X_2, \ldots$ be independent fair bits. Then $\overline H = 1$. Now let $B$ be one fair bit, and let $X_i = B$ for all $i$. This source is stationary, since each word $00 \ldots 0$ and $11 \ldots 1$ has the probability $\frac12$ for each start. Here $H(X_1) = 1$ and $H(X_n \mid X^{n-1}) = 0$ for $n \ge 2$. So $H(X^n) = 1$ for all $n$, and $\overline H = 0$. A letter of the second source is as uncertain as a letter of the first one. The rate sees the difference.
:::

@fig:aepr-rate shows both sequences of @thm:aepr-rate-exists for a machine that changes from the state $0$ to $1$ with the chance $0.1$ and from $1$ to $0$ with the chance $0.4$. The conditional entropy reaches its limit $0.569$ at the second letter. The mean needs much longer: it is $0.722$ for $n = 1$, $0.600$ for $n = 5$ and $0.577$ for $n = 20$. The next section computes these numbers.

::: figure fig:aepr-rate {fig=p5-aepr-rate width=1.0}
A stationary chain with two states. Points: $H(X_n \mid X^{n-1})$. Rings: the mean $\frac1n H(X^n)$. Dashed line: the entropy rate $0.569$. The points reach the limit at $n = 2$, since the source is a Markov chain. The mean is never below the points, and it tends to the limit slowly. The vertical axis starts at $0.5$.
:::

To find $\overline H$ from data, one can count the words of length $n$ in a long text and compute $H(X^n) - H(X^{n-1}) = H(X_n \mid X^{n-1})$. With exact frequencies this bounds the rate from above, by @eq:aepr-decrease. In a short text the counts usually give values that are too small. For $27$ signs there are already $27^4 = 531{,}441$ words of length $4$, so the text must be long. @sec:aepr-ergodic shows how Shannon went further with a different idea.

::: check chk:aepr-rate
1. A source repeats the block $011$ for ever, and the start in the block is chosen uniformly from the three places. Show that it is stationary, and find $H(X_1)$, $H(X_2 \mid X_1)$ and $\overline H$.
2. A stationary source has $H(X_1) = 1.5$ and $H(X_2 \mid X_1) = 1.2$. What do you know about $\overline H$ and about $H(X^{10})$?
3. Let $X_1, X_2, \ldots$ be stationary. Show that the source of the pairs $Y_i = (X_{2i-1}, X_{2i})$ is stationary, and that its rate is $2 \overline H$.
:::
