---
title: The number e
---

Put one unit of money in a bank that pays 100 percent interest per year. If the bank adds the interest once, at the end of the year, you have 2. If it adds half the interest after six months and the other half at the end, you have $(1 + \tfrac12)^2 = 2.25$. With $n$ equal payments you have
$$ e_n = \Bigl( 1 + \frac{1}{n} \Bigr)^n . $$
More payments give more money: $e_4 = 2.4414$, $e_{12} = 2.6130$, $e_{365} = 2.7146$. Does the amount grow without bound, or does it settle? This question has a famous answer, and the monotone convergence theorem proves it.

## Two monotone sequences

Each factor $1 + 1/n$ comes closer to 1 as $n$ grows, while the number of factors grows. The two effects pull in opposite directions, so the algebra of limits says nothing here. We compare $e_n$ with a second sequence,
$$ f_n = \Bigl( 1 + \frac{1}{n} \Bigr)^{n+1} = e_n \Bigl( 1 + \frac{1}{n} \Bigr) . $$
The tool for both is Bernoulli's inequality from F1, Chapter 7: $(1 + x)^m \ge 1 + mx$ for $x \ge -1$ and every integer $m \ge 1$, with strict inequality when $x \ne 0$ and $m \ge 2$.

::: proposition prop:e-limit-exists (The limit e exists)
The sequence $e_n = (1 + 1/n)^n$ is strictly increasing, the sequence $f_n = (1 + 1/n)^{n+1}$ is strictly decreasing, and $e_n < f_n$ for all $n$. Both sequences converge, and they have the same limit.
:::

::: proof
For $e_n$, write the quotient of two terms with one exponent:
$$ \frac{e_{n+1}}{e_n} = \Bigl( \frac{n+2}{n+1} \Bigr)^{n+1} \Bigl( \frac{n}{n+1} \Bigr)^{n} = \Bigl( \frac{n(n+2)}{(n+1)^2} \Bigr)^{n+1} \frac{n+1}{n} = \Bigl( 1 - \frac{1}{(n+1)^2} \Bigr)^{n+1} \frac{n+1}{n} . $$
Bernoulli's inequality with $x = -1/(n+1)^2$ and $m = n + 1 \ge 2$ gives
$$ \frac{e_{n+1}}{e_n} > \Bigl( 1 - \frac{1}{n+1} \Bigr) \frac{n+1}{n} = \frac{n}{n+1} \cdot \frac{n+1}{n} = 1 . $$
For $f_n$, let $n \ge 2$ and do the same with $f_{n-1}$ and $f_n$:
$$ \frac{f_{n-1}}{f_n} = \Bigl( \frac{n}{n-1} \Bigr)^{n} \Bigl( \frac{n}{n+1} \Bigr)^{n+1} = \Bigl( \frac{n^2}{n^2 - 1} \Bigr)^{n} \frac{n}{n+1} = \Bigl( 1 + \frac{1}{n^2 - 1} \Bigr)^{n} \frac{n}{n+1} . $$
Bernoulli's inequality, and then $n/(n^2 - 1) > n/n^2 = 1/n$, give
$$ \frac{f_{n-1}}{f_n} > \Bigl( 1 + \frac{n}{n^2 - 1} \Bigr) \frac{n}{n+1} > \Bigl( 1 + \frac{1}{n} \Bigr) \frac{n}{n+1} = 1 . $$
So $e_1 < e_2 < \dots$ and $f_1 > f_2 > \dots$. Also $e_n < e_n (1 + 1/n) = f_n$. Together, $2 = e_1 \le e_n < f_n \le f_1 = 4$ for all $n$. By @thm:monotone-convergence the sequence $(e_n)$ converges, as it increases and is bounded above by 4. Then $f_n = e_n (1 + 1/n)$ converges to the same limit by @thm:limit-algebra.
:::

::: lean prop:e-limit-exists
:::

::: definition def:euler-number (Euler's number)
**Euler's number** is the limit
$$ e = \lim_{n \to \infty} \Bigl( 1 + \frac{1}{n} \Bigr)^n . $$
:::

::: lean def:euler-number
:::

So the bank account settles: no number of payments gives more than $e \approx 2.71828$. @fig:cpl-e-sequence shows the two sequences closing in on $e$ from the two sides.

::: figure fig:cpl-e-sequence {fig=n1-e-sequence width=1}
The sequences $e_n = (1 + 1/n)^n$ (filled points) and $f_n = (1 + 1/n)^{n+1}$ (hollow points) for $n = 1, \dots, 30$. The first increases from 2, the second decreases from 4, and both tend to $e$ (the dashed line). The gap $f_n - e_n = e_n / n$ shrinks like $1/n$.
:::

## Bounds that you can compute

An increasing sequence lies below its limit, and a decreasing one lies above its limit. Since both sequences are strictly monotone,
$$ e_n < e < f_n \quad \text{for every } n . $$ {#eq:cpl-e-bounds}
This is a pair of computable bounds, and the gap between them is $f_n - e_n = e_n / n < 3/n$ for $n \ge 6$, since then $e_n < f_n \le f_6 < 3$.

| $n$ | $e_n$ | $f_n$ | $f_n - e_n$ |
| --- | --- | --- | --- |
| 1 | 2 | 4 | 2 |
| 10 | 2.59374 | 2.85312 | 0.25937 |
| 100 | 2.70481 | 2.73186 | 0.02705 |
| 1000 | 2.71692 | 2.71964 | 0.00272 |
| $10^6$ | 2.7182805 | 2.7182832 | 0.0000027 |

The bounds of @eq:cpl-e-bounds give $2.71692 < e < 2.71964$ from $n = 1000$, so $e = 2.71\dots$ with two correct decimals. The convergence is slow: each new decimal costs a factor 10 in $n$. Chapter 16 proves that
$$ e = \sum_{k=0}^{\infty} \frac{1}{k!} = 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \dots , $$
and this series gives ten decimals from 14 terms. Chapter 4 already uses this series as an example of a convergent series.

::: remark rem:cpl-e-closed-form (What we did not use)
We have not used any property of the exponential function or the logarithm. The number $e$ is defined here as a limit, and its existence rests on completeness. Later chapters define $\exp$ and $\ln$, and prove that $e = \exp(1)$ and that $(1 + x/n)^n \to e^x$ for every real $x$. @exr:cpl-e-variants treats some special cases now.
:::

::: check chk:cpl-number-e
1. Compute $e_2$, $e_3$, $f_2$ and $f_3$ as fractions, and check that $e_2 < e_3 < f_3 < f_2$.
2. Which $n$ makes the bound $f_n - e_n < 3/n$ smaller than $10^{-4}$?
3. Why does the proof that $(f_n)$ decreases need $n \ge 2$?
:::
