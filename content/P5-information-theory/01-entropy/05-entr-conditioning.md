---
title: Conditioning cannot increase entropy
---

More information cannot make you less sure. As a rule of life this is doubtful: a doctor's report can raise questions that you did not have before. As a theorem about the mean it is true. This section proves it, and then shows what a single observation can do.

::: theorem thm:entr-conditioning (Conditioning cannot increase entropy) {lean="none: planned"}
Let $X$, $Y$ and $Z$ have values in finite alphabets.

1. $H(X \mid Y) \le H(X)$, with equality exactly if $X$ and $Y$ are independent.
2. $H(X \mid Y, Z) \le H(X \mid Z)$. Equality holds exactly if for each $z$ with $p(z) > 0$ the variables $X$ and $Y$ are independent under the conditional law given $Z = z$, that is, $p(x, y \mid z) = p(x \mid z) \, p(y \mid z)$ for all $x$ and $y$.
:::

::: proof
*Part 1.* Let $p(y) > 0$. Take the law $p(\cdot \mid y)$ of $X$ given $Y = y$ and the law $q = p_X$ in Gibbs' inequality (@lem:entr-gibbs):
$$ H(X \mid Y = y) \le \sum_x p(x \mid y) \log \frac1{p(x)} . $$ {#eq:entr-column}
The right side is finite: if $p(x \mid y) > 0$, then $p(x) \ge p(x, y) > 0$. Multiply by $p(y)$ and sum over $y$. On the left we get $H(X \mid Y)$. On the right the letter $x$ gets the weight $\sum_y p(y) p(x \mid y) = p(x)$, and the sum is $H(X)$.

All numbers are finite, so $H(X \mid Y) = H(X)$ exactly if @eq:entr-column is an equality for each $y$ with $p(y) > 0$. By the lemma this means $p(x \mid y) = p(x)$ for all $x$ and all such $y$, that is, $p(x, y) = p(x) p(y)$. For $p(y) = 0$ both sides of the last equation are 0. So equality means independence.

*Part 2.* Fix $z$ with $p(z) > 0$, and use part 1 for the pair $(X, Y)$ under the conditional law given $Z = z$. This gives
$$ \sum_y p(y \mid z) \, H(X \mid Y = y, Z = z) \le H(X \mid Z = z) , $$
where the sum runs over $y$ with $p(y \mid z) > 0$. Multiply by $p(z)$ and sum over $z$. Since $p(z) p(y \mid z) = p(y, z)$, the left side becomes $H(X \mid Y, Z)$. Equality holds exactly if it holds for each such $z$.
:::

In the table of @ex:entr-table all three columns have less entropy than $H(X) = 1$. This is not always so.

::: pitfall pit:entr-one-value (One observation can increase the entropy)
A machine has a fault on one day in ten. A warning lamp is on whenever there is a fault, and on one more day in ten for no reason. Let $X = 1$ for a fault, and $Y = 1$ for the lamp:

| | lamp off | lamp on | total |
| --- | --- | --- | --- |
| no fault | 0.8 | 0.1 | 0.9 |
| fault | 0 | 0.1 | 0.1 |

In the morning, before you look at the lamp, $H(X) = h(0.1) = 0.469$. If the lamp is on, a fault has the chance $\frac12$, and $H(X \mid Y = 1) = 1$. The lamp has made you less sure than before. If the lamp is off, there is no fault, and $H(X \mid Y = 0) = 0$. The mean is $H(X \mid Y) = 0.2 \cdot 1 + 0.8 \cdot 0 = 0.2$, below 0.469. The theorem speaks about the mean, and not about a single value of $Y$.
:::

## Sums of entropies

::: corollary cor:entr-subadditivity (Subadditivity) {lean="none: planned"}
Let $X_1, \ldots, X_n$ have values in finite alphabets. Then
$$ H(X_1, \ldots, X_n) \le H(X_1) + \cdots + H(X_n) , $$
with equality exactly if $X_1, \ldots, X_n$ are independent.
:::

::: proof
By the chain rule (@thm:entr-chain-rule) and part 1 of @thm:entr-conditioning,
$$ H(X^n) = \sum_{i=1}^n H(X_i \mid X^{i-1}) \le \sum_{i=1}^n H(X_i) . $$
All numbers are finite, so equality holds exactly if $X_i$ is independent of the word $X^{i-1}$ for each $i \ge 2$. In this case $p(x^i) = p(x^{i-1}) p(x_i)$ for each word and each $i$, and so $p(x^n) = p(x_1) \cdots p(x_n)$. Conversely, if this product formula holds, sum it over $x_{i+1}, \ldots, x_n$. This gives $p(x^i) = p(x_1) \cdots p(x_i)$ for each $i$, so $X_i$ is independent of $X^{i-1}$.
:::

Pairs are not enough for the equality. Let $X$ and $Y$ be independent fair flips with the values 0 and 1, and let $Z = 1$ if $X \ne Y$, and $Z = 0$ otherwise. Each two of the three variables are independent, so each pair has the entropy 2. But $Z$ is a function of $(X, Y)$, so $H(X, Y, Z) = 2$ as well, and the sum of the three entropies is 3.

The conditional form is true too. By part 3 of the chain rule and part 2 of @thm:entr-conditioning, $H(X, Y \mid Z) \le H(X \mid Z) + H(Y \mid Z)$.

## Functions of a variable

A function can forget, but it cannot invent.

::: proposition prop:entr-functions (Entropy of a function) {lean="none: planned"}
Let $X$ have values in a finite alphabet, and let $f$ be a function on this alphabet. Then $H(f(X)) \le H(X)$, with equality exactly if $f$ is one-to-one on the support of $X$. More precisely,
$$ H(X) = H(f(X)) + H(X \mid f(X)) . $$
:::

::: proof
Given $X = x$, the value of $f(X)$ is sure, so $H(f(X) \mid X) = 0$. The chain rule in its two orders gives
$$ H(X) = H(X) + H(f(X) \mid X) = H(X, f(X)) = H(f(X)) + H(X \mid f(X)) . $$
The last term is at least 0. It is 0 exactly if for each $z$ with $\mathbb{P}(f(X) = z) > 0$ the conditional law of $X$ given $f(X) = z$ is a sure law, by @thm:entr-bounds. This means that only one letter of the support has the value $z$. So $f$ is one-to-one on the support.
:::

For the sum of two dice, the difference $5.170 - 3.274 = 1.896$ is the entropy of the pair given the sum.

If you know only a function of $Y$, you know less about $X$. The pair $(Y, f(Y))$ carries the same information as $Y$, so part 2 of @thm:entr-conditioning gives
$$ H(X \mid Y) = H(X \mid Y, f(Y)) \le H(X \mid f(Y)) . $$ {#eq:entr-less-known}

::: check chk:entr-conditioning
1. Let $X$ be a fair flip and $Y = X$. Compute both sides of part 1 of @thm:entr-conditioning.
2. Can $H(X \mid Y = y)$ be larger than $H(X)$ for each $y$ with $p(y) > 0$?
3. For which laws of $X$ on $\{-1, 0, 1\}$ does $H(X^2) = H(X)$ hold?
4. The entropy of the pair of two fair flips is 1.5 bits. Are the flips independent?
:::
