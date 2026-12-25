---
title: Tests of two laws
---

A factory has two machines. One makes items by the law $p$, the other by the law $q$. We get $n$ items from one of them and must say which machine made them. Two errors are possible, and often one of them is much worse. How small can this error be if we accept a fixed chance for the other one?

A test is a set $A \subseteq \mathcal{X}^n$. For a word in $A$ we say "$p$", and for all other words "$q$". The error under $p$ is $p^n(A^c)$, and the error under $q$ is $q^n(A)$. For $0 < \varepsilon < 1$ let
$$ \beta_n(\varepsilon) = \min \{ q^n(A) : A \subseteq \mathcal{X}^n, \ p^n(A) \ge 1 - \varepsilon \} $$ {#eq:mutu-beta}
be the least error under $q$ when the error under $p$ is at most $\varepsilon$.

Which words belong in $A$? Those that are much more likely under $p$ than under $q$. So the important number of a word is
$$ \ell(x^n) = \log \frac{p^n(x^n)}{q^n(x^n)} = \sum_{i=1}^n \log \frac{p(x_i)}{q(x_i)} . $$ {#eq:mutu-log-ratio}
Under $p$ it is a sum of $n$ independent terms with the mean $D(p \,\Vert\, q)$. So under $p$ we expect $\ell(x^n)$ near $n D(p \,\Vert\, q)$, and such a word is about $2^{n D(p \,\Vert\, q)}$ times less likely under $q$. This is all of the proof, apart from the bounds for "near".

::: theorem thm:mutu-stein (Stein's lemma) {lean="none: not in Mathlib"}
Let $p$ and $q$ be laws on $\mathcal{X}$ with $D = D(p \,\Vert\, q) < \infty$. Let $\sigma^2$ be the variance of $\log \frac{p(X)}{q(X)}$ for $X$ with the law $p$. For all $n \ge 1$ and $0 < \varepsilon < 1$,
$$ nD - \sigma \sqrt{\frac n\varepsilon} \ \le \ \log \frac1{\beta_n(\varepsilon)} \ \le \ nD + \sigma \sqrt{\frac{2n}{1 - \varepsilon}} + \log \frac2{1 - \varepsilon} . $$ {#eq:mutu-stein}
So $-\frac1n \log \beta_n(\varepsilon) \to D(p \,\Vert\, q)$ for each fixed $\varepsilon$. This is **Stein's lemma for tests**.
:::

::: proof
Let $X_1, \ldots, X_n$ be independent with the law $p$, and $L = \ell(X^n)$. Since $D < \infty$, the terms of $L$ are finite with probability $1$. The mean of $L$ is $nD$. By @thm:variance-of-sum its variance is $n \sigma^2$. So @thm:chebyshev-inequality gives $\mathbb{P}(\lvert L - nD \rvert \ge s) \le n \sigma^2/s^2$ for $s > 0$. If $\sigma = 0$, then $L = nD$ with probability $1$. In this case the two parts below hold with $s = 0$ and $t = 0$.

*A good test.* Put $s = \sigma \sqrt{n/\varepsilon}$, and let $A$ be the set of the words with $p^n(x^n) > 0$ and $\ell(x^n) \ge nD - s$. Then $p^n(A^c) \le n \sigma^2/s^2 = \varepsilon$. For $x^n \in A$ we have $q^n(x^n) \le 2^{-(nD - s)} p^n(x^n)$. Add over $A$ to get $q^n(A) \le 2^{-(nD - s)}$. This is the left half of @eq:mutu-stein.

*No test is much better.* Let $A$ be any set with $p^n(A) \ge 1 - \varepsilon$. Put $t = \sigma \sqrt{2n/(1 - \varepsilon)}$, and let $B$ be the set of the words with $p^n(x^n) > 0$ and $\ell(x^n) \le nD + t$. Then $p^n(B^c) \le n \sigma^2/t^2 = \frac{1 - \varepsilon}2$, so
$$ p^n(A \cap B) \ge (1 - \varepsilon) - \frac{1 - \varepsilon}2 = \frac{1 - \varepsilon}2 . $$
For words in $B$ we have $q^n(x^n) \ge 2^{-(nD + t)} p^n(x^n)$. Hence $q^n(A) \ge q^n(A \cap B) \ge 2^{-(nD + t)} \frac{1 - \varepsilon}2$. This holds for the best $A$ too, and it is the right half.

Divide by $n$. Both bounds tend to $D$.
:::

For $p = q$ we have $D = \sigma = 0$. The theorem then says that $\beta_n(\varepsilon)$ does not become small, and indeed it is at least $1 - \varepsilon$. The theorem is for a fixed $\varepsilon$. If $\varepsilon$ falls with $n$, the left bound can be empty, and the exponent can be smaller than $D$.

::: remark rem:mutu-infinite (Infinite divergence)
Let $D(p \,\Vert\, q) = \infty$. Then some letter $x$ has $p(x) > 0 = q(x)$. Let $A$ be the set of the words that contain this letter. It never happens under $q$, so the error under $q$ is $0$. The error under $p$ is $(1 - p(x))^n$, and it is at most $\varepsilon$ for all large $n$. So $\beta_n(\varepsilon) = 0$ from some $n$ on.
:::

@fig:mutu-stein shows why the test works. The two laws of $\frac1n \ell(X^n)$, under $p$ and under $q$, have the means $D(p \,\Vert\, q)$ and $-D(q \,\Vert\, p)$. With more samples they become narrow and separate.

::: figure fig:mutu-stein {fig=p5-mutu-stein width=1.0 panels=2}
The laws of the mean log ratio $\frac1n \ell(X^n)$ for the coins $0.5$ (law $p$) and $0.6$ (law $q$). Left: $n = 20$. The laws overlap for the most part. Right: $n = 200$. They have separated for the most part. The horizontal scale on the right is three times as large. The vertical lines are the means $D(p \,\Vert\, q) = 0.0294$ and $-D(q \,\Vert\, p) = -0.0290$.
:::

## Two coins and a thousand tosses

Let $p$ be the fair coin and $q$ the coin with the chance $0.6$. Then $D(p \,\Vert\, q) = 0.02945$ and $\sigma = \frac12 \log \frac{0.6}{0.4} = 0.2925$. For $n = 1000$ the main term is $nD = 29.4$, so a first guess for the error under $q$ is about $2^{-29}$.

The exact value is a finite sum. All words have the same probability $2^{-n}$ under $p$. So the best set $A$ takes the $\lceil (1 - \varepsilon) 2^n \rceil$ words that are least likely under $q$, and these are the words with the fewest heads. The program adds the binomial terms as exact fractions. The table shows $\log \frac1{\beta_n(\varepsilon)}$ and the two bounds of @thm:mutu-stein.

| $n$ | $nD$ | exact, $\varepsilon = 0.1$ | bounds, $\varepsilon = 0.1$ | exact, $\varepsilon = 0.5$ | bounds, $\varepsilon = 0.5$ |
| --- | --- | --- | --- | --- | --- |
| $100$ | $2.9$ | $2.11$ | $-6.3$ to $8.5$ | $5.51$ | $-1.2$ to $10.8$ |
| $1000$ | $29.4$ | $22.50$ | $0.2$ to $44.4$ | $33.47$ | $16.4$ to $49.9$ |
| $5000$ | $147.2$ | $126.95$ | $81.8$ to $179.2$ | $152.39$ | $118.0$ to $190.6$ |

So with $1000$ tosses and $\varepsilon = 0.1$ the error under $q$ is $2^{-22.5}$, which is $1.7 \cdot 10^{-7}$. With $\varepsilon = 0.5$ it is $2^{-33.5}$. For $\varepsilon = 0.1$ the exact value is below $nD$ by $0.8$, $6.9$ and $20.3$ in the three rows, which is growth of the order $\sqrt n$. For $\varepsilon = 0.5$ it is above $nD$ by only $2.6$, $4.0$ and $5.2$. So the exponent for one toss converges slowly for $\varepsilon = 0.1$: it is $0.0211$, $0.0225$ and $0.0254$, and the limit is $0.0294$. The value of $\varepsilon$ changes the size of the difference, but not the limit.

## Data processing gives a quick bound

There is a second way to the right half of @eq:mutu-stein. Let $a = p^n(A) \ge 1 - \varepsilon$ and $b = q^n(A)$. By @thm:mutu-divergence-processing and @prop:mutu-divergence-chain, $nD \ge d(a \,\Vert\, b)$. Since $d(a \,\Vert\, b) \ge a \log \frac1b - h(a) \ge a \log \frac1b - 1$, we get
$$ \log \frac1{\beta_n(\varepsilon)} \le \frac{nD + 1}{1 - \varepsilon} . $$ {#eq:mutu-weak-converse}
This takes two lines, and for $n = 1000$ and $\varepsilon = 0.1$ it gives $33.8$, better than $44.4$. But for large $n$ it gives the exponent $D/(1 - \varepsilon)$ and not $D$. For $\varepsilon = 0.5$ this is twice the truth. A bound of this kind is called a weak converse, and the one in @eq:mutu-stein is strong. Chapter 8 meets the same difference for channels.

What if both errors are equally bad? Then the best exponent for the larger error is another number, which treats $p$ and $q$ in the same way. @exr:mutu-chernoff finds it.

::: check chk:mutu-testing
1. In a medical test $p$ is the law of a measurement for healthy people and $q$ the law for ill people. We accept $5$ percent false alarms and want to miss as few ill people as possible. Which divergence gives the exponent?
2. Two laws have $D(p \,\Vert\, q) = 0.5$. About how many samples are needed for $\beta_n(0.1) \approx 10^{-6}$?
3. Let $p = (\frac12, \frac12, 0)$ and $q = (\frac14, \frac14, \frac12)$. Find $\beta_n(\varepsilon)$ for $\varepsilon = 0.01$ exactly up to rounding, and compare it with @eq:mutu-stein.
:::
