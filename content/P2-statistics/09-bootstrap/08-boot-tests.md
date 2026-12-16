---
title: Bootstrap tests
---

A p-value is a probability computed under the hypothesis $H_0$. So a bootstrap test must resample from a law that satisfies $H_0$, not from the empirical law of the data. This one rule separates a valid bootstrap test from a useless one. This section applies it to two samples, proves that a Monte Carlo test has the exact level when the null law is known, and compares the bootstrap test with the permutation test of Chapter 8.

## Resampling under the hypothesis

::: example ex:boot-two-sample (Two waiting times)
Lan and Minh time the waits at two bus stops, in units of 10 minutes. Lan has $m = 12$ values and Minh $n = 15$, simulated from exponential laws (seed 88):

- Lan: 0.29, 2.66, 0.59, 0.11, 0.49, 0.02, 0.60, 0.21, 0.42, 0.05, 0.88, 1.09;
- Minh: 1.45, 0.38, 0.81, 0.46, 3.20, 1.10, 0.66, 2.16, 0.01, 6.39, 1.14, 3.66, 1.21, 0.12, 0.75.

The means are $\bar x = 0.618$ and $\bar y = 1.567$, and the standard deviations $s_x = 0.722$ and $s_y = 1.699$. Is the mean wait the same at the two stops? The statistic
$$ T = \frac{\bar X - \bar Y}{\sqrt{s_X^2/m + s_Y^2/n}} $$
has the value $t = -1.954$. For large samples $T$ is close to standard normal under $H_0$, which gives the two-sided p-value $2(1 - \Phi(1.954)) = 0.051$. But the samples are small and skewed.
:::

To resample under $H_0$, we first move the two samples to a common mean. Let $\bar z = 1.145$ be the mean of all 27 values, and set $\tilde x_i = x_i - \bar x + \bar z$ and $\tilde y_j = y_j - \bar y + \bar z$. The shifted samples have equal means and keep their shapes and spreads. Draw a resample of size $m$ from the $\tilde x_i$ and, apart from it, one of size $n$ from the $\tilde y_j$, and compute $T^*$. Repeat $B$ times. The bootstrap p-value is
$$ \hat p = \frac{1 + \#\{b : |T_b^*| \ge |t|\}}{B + 1} . $$ {#eq:boot-p-value}

With $B = 9999$ (seed 89), 881 of the $|T_b^*|$ reach 1.954, and $\hat p = 0.088$. The normal approximation said 0.051. The skewed samples make large values of $|T|$ more common than the normal law says, and the bootstrap sees this.

::: pitfall pit:boot-null-resampling (Resample under the hypothesis)
Resampling the unshifted samples gives replicates of $T$ centred near the observed $t$, not near 0. For the bus data this wrong recipe gives $\hat p = 0.568$, because about half of the $T^*$ are as far from 0 as $t$. Such a test almost never rejects. Always build the resampling law so that $H_0$ holds for it.
:::

## The level of a Monte Carlo test

The $1$ in the numerator and the denominator of @eq:boot-p-value is not a detail. It makes the test exact when the replicates and the observed statistic are exchangeable: when any reordering of $(T, T_1^*, \dots, T_B^*)$ has the same law.

::: proposition prop:boot-test-level (The level of a Monte Carlo test)
Suppose that under $H_0$ the variables $T, T_1^*, \dots, T_B^*$ are exchangeable and, with probability 1, distinct. Let $\hat p = \frac{1 + \#\{b : T_b^* \ge T\}}{B + 1}$. Then for every $\alpha \in (0, 1)$,
$$ P_{H_0}(\hat p \le \alpha) = \frac{\lfloor \alpha(B + 1) \rfloor}{B + 1} \le \alpha . $$
:::

::: proof
Let $R$ be the rank of $T$ from the top among the $B + 1$ values: $R = 1 + \#\{b : T_b^* > T\}$. With distinct values, $\#\{b : T_b^* \ge T\} = R - 1$, so $\hat p = \frac{R}{B+1}$. By exchangeability each of the $B + 1$ values is equally likely to hold any rank, so $R$ is uniform on $\{1, \dots, B + 1\}$. Hence $P(\hat p \le \alpha) = P(R \le \alpha(B + 1)) = \frac{\lfloor \alpha(B+1) \rfloor}{B + 1}$.
:::

With $B = 999$ and $\alpha = 0.05$, the level is exactly $\frac{50}{1000} = 0.05$. When is the condition true? It holds when $T_1^*, \dots, T_B^*$ are drawn from the exact law of $T$ under $H_0$, independently of each other and of the data. That law is known when $H_0$ fixes the law of $T$. The test of exponentiality in @ex:boot-exponential-test is such a case: $\frac{S}{\bar X}$ has the same law under every exponential law, so drawing from the fitted exponential law gives exact replicates. For the two-sample test, $H_0$ leaves the shapes of the two laws open, the resampling law is only an estimate of a law under $H_0$, and the level is approximate. Its error vanishes as $m$ and $n$ grow, for the reasons of Section 5.

## Bootstrap and permutation tests

Chapter 8 tests the same data by permutations: pool the 27 values, split them at random into groups of 12 and 15, and recompute $T$. For the bus data, 9999 random splits give the p-value 0.050. The two tests answer different questions. The permutation test assumes, under $H_0$, that the two samples come from the same law, so that the labels Lan and Minh do not matter. Then its level is exact. The bootstrap test assumes only equal means, and allows different spreads and shapes, but its level is approximate. Minh's values are more spread out than Lan's, so equal laws are a stronger hypothesis than equal means. If the question is only about the means, the bootstrap test is the one to use.

::: check chk:boot-tests
1. With $B = 99$, what are the possible values of $\hat p$, and what is the exact level of the test that rejects when $\hat p \le 0.05$?
2. To test $H_0: \mu = 2$ with one sample by the bootstrap, how should you shift the data before resampling?
3. Why does the unshifted resampling of @pit:boot-null-resampling give a p-value near $\frac12$?
:::
