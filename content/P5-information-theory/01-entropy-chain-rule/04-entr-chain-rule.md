---
title: The chain rule
---

You are told a pair of letters $(X, Y)$. You can learn it in one step, or first $X$ and then $Y$. The surprise is the same on both ways, since $p(x, y) = p(x) \, p(y \mid x)$ and the logarithm turns the product into a sum. The mean of this equation is the most used formula of the book.

::: definition def:entr-conditional (Joint and conditional entropy) {lean="none: planned, with a joint law on a finite product"}
Let $X$ and $Y$ be variables with values in finite alphabets. The **joint entropy** $H(X, Y)$ is the entropy of the pair $(X, Y)$. For $x$ with $p(x) > 0$ let
$$ H(Y \mid X = x) = \sum_{y : p(y \mid x) > 0} p(y \mid x) \log \frac1{p(y \mid x)} , $$
the entropy of the conditional law of $Y$ given $X = x$. The **conditional entropy of a random variable** $Y$ given $X$ is the mean
$$ H(Y \mid X) = \sum_{x : p(x) > 0} p(x) \, H(Y \mid X = x) . $$
:::

Two things have similar names here. $H(Y \mid X = x)$ is the uncertainty about $Y$ after one observation. $H(Y \mid X)$ is one number, the mean over all observations. Put $p(x) p(y \mid x) = p(x, y)$ into the definition:
$$ H(Y \mid X) = \sum_{(x, y) : p(x, y) > 0} p(x, y) \log \frac1{p(y \mid x)} . $$ {#eq:entr-conditional}

If $X$ and $Y$ are independent, then $p(y \mid x) = p(y)$, and $H(Y \mid X) = H(Y)$. If $Y = f(X)$, then each conditional law is a sure law, and $H(Y \mid X) = 0$.

A variable in the condition can be a pair or a longer word. So $H(Y \mid X, Z)$ is the conditional entropy of $Y$ given the pair $(X, Z)$, and the left variable can be a pair too, as in $H(X, Y \mid Z)$.

::: theorem thm:entr-chain-rule (Chain rule) {lean="none: planned"}
Let all variables have values in finite alphabets.

1. $H(X, Y) = H(X) + H(Y \mid X) = H(Y) + H(X \mid Y)$.
2. $H(X_1, \ldots, X_n) = \displaystyle\sum_{i=1}^{n} H(X_i \mid X^{i-1})$, where the first term is $H(X_1)$.
3. $H(X_1, \ldots, X_n \mid Z) = \displaystyle\sum_{i=1}^{n} H(X_i \mid X^{i-1}, Z)$, where the first term is $H(X_1 \mid Z)$. For two variables this is $H(X, Y \mid Z) = H(X \mid Z) + H(Y \mid X, Z)$.
:::

This is the **chain rule for entropy**.

::: proof
*Part 1.* Let $p(x, y) > 0$. Then $p(x) > 0$, and the logarithm of $p(x, y) = p(x) \, p(y \mid x)$ gives
$$ \log \frac1{p(x, y)} = \log \frac1{p(x)} + \log \frac1{p(y \mid x)} . $$
Multiply by $p(x, y)$, and sum over all pairs with $p(x, y) > 0$. The left side becomes $H(X, Y)$. The last term becomes $H(Y \mid X)$, by @eq:entr-conditional. In the middle term, the sum of $p(x, y)$ over $y$ is $p(x)$, so it becomes $\sum_x p(x) \log(1/p(x)) = H(X)$. For the second equation exchange $X$ and $Y$.

*Part 2.* For $n = 1$ this is $H(X_1) = H(X_1)$. Let $n \ge 2$, and let the formula hold for $n - 1$ variables. Part 1 for the pair of $X^{n-1}$ and $X_n$ gives $H(X^n) = H(X^{n-1}) + H(X_n \mid X^{n-1})$. The formula for $n - 1$ variables ends the proof.

*Part 3.* Let $p(z) > 0$, and use part 2 under the conditional law given $Z = z$. For a word $w$ with $p(w \mid z) > 0$, the law of $X_i$ given $X^{i-1} = w$ is then the law given $X^{i-1} = w$ and $Z = z$. So
$$ H(X^n \mid Z = z) = \sum_{i=1}^n \sum_{w : p(w \mid z) > 0} p(w \mid z) \, H(X_i \mid X^{i-1} = w, Z = z) . $$
Multiply by $p(z)$, and sum over all $z$ with $p(z) > 0$. The left side becomes $H(X^n \mid Z)$. Since $p(z) \, p(w \mid z) = p(w, z)$, the term with the index $i$ becomes $H(X_i \mid X^{i-1}, Z)$.
:::

@fig:entr-chain shows part 1 as a bar that is cut in two ways.

::: figure fig:entr-chain {fig=p5-entr-chain width=0.9}
The chain rule for the table of @ex:entr-table. The bar has the length $H(X, Y) = 2.366$. The upper cut is $H(X) + H(Y \mid X) = 1 + 1.366$, and the lower cut is $H(Y) + H(X \mid Y) = 1.581 + 0.785$.
:::

::: example ex:entr-table-chain (The table again)
For the table of @ex:entr-table, the six chances give $H(X, Y) = 2.366$. The rows have the chances $\frac12$ and $\frac12$, so $H(X) = 1$. The columns have the chances 0.35, 0.35 and 0.3, so $H(Y) = 1.581$. The chain rule gives
$$ H(Y \mid X) = 2.366 - 1 = 1.366 , \qquad H(X \mid Y) = 2.366 - 1.581 = 0.785 . $$

We check the last number with the definition. Given $Y = 1$ the letter $X$ has the law $(\frac67, \frac17)$, given $Y = 2$ the law $(\frac27, \frac57)$, and given $Y = 3$ the law $(\frac13, \frac23)$. The entropies are 0.592, 0.863 and 0.918. Their mean is $0.35 \cdot 0.592 + 0.35 \cdot 0.863 + 0.3 \cdot 0.918 = 0.785$. @fig:entr-table shows the three numbers.

Note that $H(Y \mid X)$ and $H(X \mid Y)$ differ. What $X$ and $Y$ share is the same from both sides: $H(X) - H(X \mid Y) = 0.215 = H(Y) - H(Y \mid X)$. Chapter 2 gives this number a name.
:::

::: figure fig:entr-table {fig=p5-entr-table width=0.8}
The joint law of @ex:entr-table, one bar for each value of $Y$. The width of a bar is $p(y)$, and its two parts show the conditional law of $X$. Above each bar stands $H(X \mid Y = y)$. The mean of these three numbers, with the widths as weights, is $H(X \mid Y) = 0.785$.
:::

## Long chains

To find the entropy of a complicated object, build it step by step, and add the uncertainty of each step.

::: example ex:entr-deck (A shuffled deck)
A deck of 52 cards is shuffled well, so each of the $52!$ orders has the same chance. Then the entropy is $\log 52! = 225.58$ bits. The chain rule gives the same number card by card. The first card is uniform on 52 values. Given the first $i - 1$ cards, card $i$ is uniform on the $53 - i$ cards that are left. So
$$ H(X_1, \ldots, X_{52}) = \sum_{i=1}^{52} \log (53 - i) = \log 52! . $$
The cards are far from independent. The last card adds $\log 1 = 0$: when you have seen 51 cards, you know it.
:::

::: example ex:entr-switch (A lamp that remembers)
A lamp is on or off, with the chance $\frac12$ for each on day 1. Each night it changes its state with the chance 0.1, independently of all that was before. Let $X_i$ be its state on day $i$. Then $H(X_1) = 1$. Given the past $x^{i-1}$, the state $X_i$ differs from $x_{i-1}$ with the chance 0.1, so $H(X_i \mid X^{i-1}) = h(0.1)$ for $i \ge 2$. Hence
$$ H(X^n) = 1 + (n - 1) \, h(0.1) = 1 + 0.469 \, (n - 1) . $$
Each $X_i$, looked at without the others, is a fair flip with one bit. But a record of 1000 days has only 469.5 bits, not 1000. Chapter 4 studies such sources.
:::

The definition and all three parts hold for countable alphabets too, if we allow the value $\infty$. All terms in the proof are at least 0, so the sums can be taken in groups and in each order. The left side is $\infty$ exactly if a term on the right is $\infty$. Subtract a term only if it is finite.

::: check chk:entr-chain-rule
1. Let $X$ be the result of a fair die, and let $Y$ say if the result is even. Compute $H(X, Y)$, $H(Y \mid X)$ and $H(X \mid Y)$.
2. Is $H(X, Y) \ge H(X)$ always true? Which part of the theorem says so?
3. In @ex:entr-switch, what is $H(X^n)$ if the lamp changes its state each night for certain?
:::
