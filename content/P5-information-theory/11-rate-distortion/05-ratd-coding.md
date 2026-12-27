---
title: The theorem
---

The converse gives a border. Now we show that codes reach it. As in Chapter 9 the code is a random table, but its rows are answers and not codewords. The encoder looks for a row that fits the source word and sends its number. @fig:ratd-codebook shows the search.

::: figure fig:ratd-codebook {fig=p5-ratd-codebook width=1.0}
A search in a random table of 16 words with 12 fair bits. A shaded cell is a one. The encoder compares the source word at the top with the rows and sends the number of the closest one. The numbers on the right count the wrong bits.
:::

## Pairs that fit

What does "fits" mean? The pair of words must look like a pair from the best test channel. We use the jointly typical words of @def:ccth-jointly-typical and add a condition on the distortion.

::: definition def:ratd-typical-pair (Distortion typical pair) {lean="none: not in Mathlib"}
Let $p$ be a law on $\mathcal{X}$ and $W$ a test channel, and let $(X, \hat X)$ be the pair with the law $p(x) W(\hat x \mid x)$. Let $\varepsilon > 0$ and $\eta > 0$. The words $x^n$ and $\hat x^n$ are a **distortion typical pair** if they are jointly typical for this law with the number $\varepsilon$, and if
$$ d(x^n, \hat x^n) \le \mathbb{E} \, d(X, \hat X) + \eta . $$ {#eq:ratd-typical-pair}
We write $T^n$ for the set of these pairs.
:::

::: lemma lem:ratd-typical-pair (True pairs fit) {lean="none: not in Mathlib"}
Let $(X^n, \hat X^n)$ be $n$ independent pairs with the law $p(x) W(\hat x \mid x)$. Then $(X^n, \hat X^n) \notin T^n$ with a probability of at most
$$ \beta_n = \frac{V_X + V_{\hat X} + V_{X \hat X}}{n \varepsilon^2} + \frac{\operatorname{Var} d(X, \hat X)}{n \eta^2} , $$ {#eq:ratd-beta}
where the numbers $V$ are the varentropies of the three laws.
:::

::: proof
The first term is part 1 of @thm:ccth-joint-aep. The number $d(X^n, \hat X^n)$ is the mean of $n$ independent variables with the law of $d(X, \hat X)$. By @thm:chebyshev-inequality it exceeds its mean by more than $\eta$ with a chance of at most $\frac{\operatorname{Var} d(X, \hat X)}{n \eta^2}$. We add the two chances.
:::

A true pair fits nearly always. But the rows of the table are not made from $x^n$. They are drawn without a look at it, and such a row fits with a chance of about $2^{-n I}$ only. So we need about $2^{nI}$ rows until one of them fits. The next inequality makes this exact.

::: lemma lem:ratd-many-trials (Many trials) {lean="none: a new tie, see the exercises"}
Let $0 \le a \le 1$, $0 \le b \le 1$, and let $M \ge 1$ be a whole number. Then
$$ (1 - ab)^M \le 1 - a + e^{-bM} . $$ {#eq:ratd-many-trials}
:::

::: proof
For a fixed $b$ the function $a \mapsto (1 - ab)^M$ is convex on $[0, 1]$. So it lies below the line through its end points:
$$ (1 - ab)^M \le (1 - a) \cdot 1 + a (1 - b)^M \le 1 - a + (1 - b)^M . $$
And $1 - b \le e^{-b}$ gives $(1 - b)^M \le e^{-bM}$.
:::

Read $ab$ as the chance that one row fits. If $a = 1$, all $M$ rows fail with a chance of at most $e^{-bM}$, which is tiny as soon as $M$ is much larger than $\frac1b$. The factor $a$ measures how good the source word itself is.

## The proof

::: theorem thm:ratd-coding (Rate distortion theorem) {lean="none: not in Mathlib"}
Let the source letters be independent with the law $p$ on $\mathcal{X}$, and let $d$ be a distortion function. For each $D \ge D_{\min}$, each $\delta > 0$ and each $R > R(D)$ there is a number $n_0$ such that for each $n \ge n_0$ some $(n, M)$ code has $M \le 2^{nR}$ and a mean distortion of at most $D + \delta$.
:::

The plan has four steps.

1. Take a best test channel $W$ for $D$. Draw the rows from the law $r$ of its output.
2. A row fits $x^n$ with a chance of at least $2^{-n (I + 3 \varepsilon)}$ times the chance that the output of $W$ fits.
3. With $2^{nR}$ rows and $R > I$ some row fits nearly always, by @lem:ratd-many-trials.
4. If no row fits, the damage is at most the largest value of $d$. This happens so seldom that it costs less than $\frac\delta2$.

::: proof
*The table.* Let $W$ be a best test channel for $D$, $I = I(p, W) = R(D)$, and $r$ the law of its output. Choose $\varepsilon > 0$ with $I + 3 \varepsilon < R$, and put $\eta = \frac\delta2$. Let $M$ be the largest whole number with $M \le 2^{nR}$, so $M \ge \frac12 \cdot 2^{nR}$. Draw a table of $M$ words of length $n$, all $nM$ letters independent with the law $r$. The encoder sends the number of the first row $\hat x^n$ with $(x^n, \hat x^n) \in T^n$. If there is none, it sends the number 1.

*One row.* Fix a word $x^n$ with $p(x^n) > 0$. Let $a(x^n)$ be the sum of $W(\hat x^n \mid x^n)$ over all $\hat x^n$ with $(x^n, \hat x^n) \in T^n$. This is the chance that the output of $W$ for the input $x^n$ fits. For a pair in $T^n$ the bound @eq:ccth-pointwise says that
$$ p(x^n) \, r(\hat x^n) \ge 2^{-n (I + 3 \varepsilon)} \, p(x^n) \, W(\hat x^n \mid x^n) . $$
We divide by $p(x^n)$ and add over the words $\hat x^n$ that fit. So a row of the table fits with a chance of at least $a(x^n) \, b$, where $b = 2^{-n (I + 3 \varepsilon)}$.

*All rows.* The rows are independent. By @lem:ratd-many-trials all of them fail with a chance of at most
$$ \big( 1 - a(x^n) \, b \big)^M \le 1 - a(x^n) + e^{-bM} . $$
Now take the mean over the source word. The mean of $a(X^n)$ is the chance that a true pair fits, so $1 - \mathbb{E} \, a(X^n) \le \beta_n$ by @lem:ratd-typical-pair. Over the table and the source word, no row fits with a chance of at most
$$ F_n = \beta_n + \exp \big( {-\tfrac12} \cdot 2^{n (R - I - 3 \varepsilon)} \big) , $$ {#eq:ratd-failure}
and $F_n \to 0$.

*The distortion.* If a row fits, the distortion is at most $D + \frac\delta2$. Otherwise it is at most $d_{\max}$, the largest value of $d$. So the mean over the table and the source word is at most $D + \frac\delta2 + d_{\max} F_n$. For all large $n$ this is at most $D + \delta$. There are finitely many tables, and the mean is a mean over them. So at least one table has a mean distortion of at most $D + \delta$ over the source word.
:::

The proof has the same parts as the one of @thm:ccth-coding, but the danger is a different one. There, a wrong row that fits does harm, so the table must be small. Here, a table without a row that fits does harm, so the table must be large. The border is $2^{nI}$ in both cases.

::: corollary cor:ratd-achievable (Without the extra term) {lean="none: not in Mathlib"}
Let $D > D_{\min}$ and $R > R(D)$. For all large $n$ there is an $(n, M)$ code with $M \le 2^{nR}$ and a mean distortion of at most $D$.
:::

::: proof
The function $R(\cdot)$ is continuous at $D$ (@thm:ratd-function). So there is a $\delta > 0$ with $D - \delta \ge D_{\min}$ and $R(D - \delta) < R$. Use @thm:ratd-coding for $D - \delta$ and $\delta$.
:::

With @thm:ratd-converse this gives $R(D)$ its meaning. For $D > D_{\min}$ it is the infimum of the rates of all codes with a mean distortion of at most $D$.

At $D = D_{\min}$ the extra $\delta$ can be needed. For the coin with $p = 0.1$ and the share of errors we have $R(0) = h(0.1) = 0.469$. A code with the mean distortion exactly 0 must give back all $2^n$ words, so its rate is 1. A code with a tiny share of errors can have a rate near 0.469, as in Chapter 4.

## How long must the words be?

The table of the opening answers this for the fair coin with half a bit for each bit. The mean share of errors is 0.1117 for $n = 1000$, and the bound for every length is 0.1100. So a random table of this length loses 1.5 percent. For $n = 10$ the loss is large, with 0.1845.

The proof itself gives weaker numbers. Let $D = 0.11$, so $R(D) = 0.5001$, and take $n = 1000$, $\delta = 0.04$ and $\varepsilon = 0.06$. Here $V_X = V_{\hat X} = 0$, $V_{X \hat X} = 0.891$ and $\operatorname{Var} d = 0.0979$, so $\beta_n = 0.247 + 0.245 = 0.492$. For $R = 0.7$ the second term of $F_n$ is below $10^{-1000}$. The bound for the mean distortion is $0.11 + 0.02 + 0.49$, and this is worse than a blind guess. The proof is made for the limit and not for good numbers. The exact sum @eq:ratd-random-table is better, because it uses the special form of the source.

::: check chk:ratd-coding
1. Where does the proof of @thm:ratd-coding use the inequality $R > R(D)$?
2. Compute both sides of @eq:ratd-many-trials for $a = \frac12$, $b = \frac12$ and $M = 2$.
3. The encoder of the proof sends the first row that fits. What changes in the proof if it sends a row with the smallest distortion?
4. Why can we not draw the rows from the law $p$ of the source in general?
:::
