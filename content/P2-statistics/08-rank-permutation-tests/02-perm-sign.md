---
title: The sign test
---

The simplest test of this chapter counts signs. It tests a [[median]], it needs only a continuous law, and inverting it gives a confidence interval for the median from two [[sample-order-statistic|order statistics]] (@def:desc-order-statistics).

## The test

Let $X_1, \dots, X_n$ be an i.i.d. sample from a continuous law $F$ with median $m$, so $F(m) = \frac12$. To test the hypothesis $H_0 : m = m_0$, count the values above $m_0$:
$$ S = \#\{i : X_i > m_0\} . $$
Under $H_0$ each $X_i$ is above $m_0$ with probability $\frac12$, independently, so $S$ has the [[binomial-distribution|binomial law]] $\operatorname{Bin}(n, \frac12)$ (@def:binomial). The law does not depend on $F$.

::: definition def:perm-sign-test (Sign test)
The **sign test** of $H_0 : m = m_0$ rejects for values of $S$ far from $\frac n2$. For an observed count $s$, with $K \sim \operatorname{Bin}(n, \frac12)$, its two-sided [[p-value]] is
$$ p = \min\bigl(1, \, 2 \min\{P(K \le s), P(K \ge s)\}\bigr) . $$
Values equal to $m_0$ are dropped, and $n$ is the number of values left.
:::

::: lean def:perm-sign-test
:::

A continuous law gives values equal to $m_0$ with probability 0, but rounded data have them, and dropping them is the usual convention.

::: example ex:perm-sleep-sign (The sleep data)
The ten differences of the sleep data (@ex:desc-sleep-data) are 1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6 and 1.4 hours. Does the drug change the median sleep, $m_0 = 0$? One value is 0 and is dropped. All nine others are positive, so $s = 9$ with $n = 9$, and
$$ p = 2 \, P(K \ge 9) = 2 \cdot 2^{-9} = 0.0039 . $$
The [[t-test]] of Chapter 6 (@prop:hyt-t-test) uses $\bar x = 1.58$ and $s/\sqrt{n} = 0.389$, so $t = 4.06$ with 9 degrees of freedom and $p = 0.0028$. The sign test uses less of the data, only the signs, and still rejects at the level 0.01.
:::

One of the oldest arguments of this kind in print is a sign test. In each of the 82 years from 1629 to 1710, the London records show more boys born than girls. If each year were a fair coin toss, this would have the probability $2^{-82} \approx 2 \times 10^{-25}$, and Arbuthnot concluded that chance could not explain it [@arbuthnot1710].

For large $n$ the binomial law is close to normal, and $P(K \le s) \approx \Phi\bigl((s + \frac12 - \frac n2)/\frac{\sqrt n}{2}\bigr)$ with the continuity correction of @prop:normal-approximation-binomial.

@fig:perm-sign shows the null law for $n = 20$. The test that rejects when $S \le 5$ or $S \ge 15$ has the level $2 \, P(K \le 5) = 0.041$. Adding 6 and 14 to the [[rejection-region]] gives the level 0.115. No region has the level 0.05 exactly.

::: figure fig:perm-sign {fig=p2-perm-sign width=0.68}
The null law $\operatorname{Bin}(20, \frac12)$ of the sign count. The dark bars, $S \le 5$ and $S \ge 15$, form the rejection region of the test at the level 0.041.
:::

::: pitfall pit:perm-discrete-level (A discrete law has few levels)
A test based on a discrete statistic can reach only a few levels. Asked for the level 0.05, the sign test with $n = 20$ works at 0.041, and with $n = 9$ the levels near 0.05 are 0.039 and 0.180. Report the exact level, or the p-value, and do not claim 0.05 when the test does not have it.
:::

## A confidence interval for the median

Invert the test: the set of $m_0$ that the sign test does not reject is an interval between two order statistics.

::: proposition prop:perm-sign-interval (An interval for the median)
Let $X_1, \dots, X_n$ be an i.i.d. sample from a continuous law with median $m$, let $K \sim \operatorname{Bin}(n, \frac12)$, and let $1 \le k \le \frac n2$. Then
$$ P\bigl(X_{(k)} \le m \le X_{(n+1-k)}\bigr) = 1 - 2 \, P(K \le k - 1) . $$
:::

::: proof
The interval misses $m$ on the left when $X_{(k)} > m$, which happens when fewer than $k$ values are at most $m$. The number of values at most $m$ is $\operatorname{Bin}(n, F(m)) = \operatorname{Bin}(n, \frac12)$, so this has the probability $P(K \le k - 1)$. The interval misses $m$ on the right when $X_{(n+1-k)} < m$, which happens when fewer than $k$ values are at least $m$. Since $P(X_i \ge m) = \frac12$ for a continuous law, this has the same probability. The two events are disjoint, because $X_{(k)} \le X_{(n+1-k)}$. So the interval misses $m$ with the probability $2 \, P(K \le k - 1)$.
:::

::: lean prop:perm-sign-interval
:::

The [[coverage-probability|coverage probability]] (@def:cint-coverage) is the same for every continuous law, and we can compute it exactly for every $n$.

::: example ex:perm-sleep-median (The median gain in sleep)
The sorted sleep differences are 0.0, 0.8, 1.0, 1.2, 1.3, 1.3, 1.4, 1.8, 2.4, 4.6. With $n = 10$ and $k = 2$, $P(K \le 1) = \frac{11}{1024}$, so $[x_{(2)}, x_{(9)}] = [0.8, 2.4]$ is an interval for the median with the confidence $1 - \frac{22}{1024} = 0.979$. With $k = 3$, $P(K \le 2) = \frac{56}{1024}$, and $[1.0, 1.8]$ has the confidence 0.891. No pair of order statistics gives 0.95 exactly.
:::

::: check chk:perm-sign
1. Of 12 paired measurements, 10 differences are positive and 2 negative. Find the two-sided p-value of the sign test.
2. For $n = 5$, what is the confidence of $[X_{(1)}, X_{(5)}]$ as an interval for the median?
3. Why does the sign test of $m_0 = 0$ for the sleep data use $n = 9$ and not $n = 10$?
:::
