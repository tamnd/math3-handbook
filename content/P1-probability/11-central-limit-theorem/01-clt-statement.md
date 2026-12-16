---
title: What the theorem says
---

Let $X_1, X_2, \ldots$ be i.i.d. random variables with the mean $\mu$ and the variance $\sigma^2$, where $0 < \sigma^2 < \infty$, and let $S_n = X_1 + \cdots + X_n$. By linearity and by the rule for the variance of a sum of independent variables (@thm:variance-of-sum),
$$ \mathbb{E}[S_n] = n\mu , \qquad \operatorname{Var}(S_n) = n\sigma^2 . $$
The law of $S_n$ moves to the right like $n\mu$ and spreads like $\sigma\sqrt n$. To see its shape, we must undo both effects.

## The standardized sum

::: definition def:standardized-sum (The standardized sum)
Let $X_1, X_2, \ldots$ be i.i.d. with the mean $\mu$ and the variance $\sigma^2 \in (0, \infty)$, and let $S_n = X_1 + \cdots + X_n$. The **standardized sum** is
$$ Z_n = \frac{S_n - n\mu}{\sigma \sqrt n} = \frac{\sqrt n \, (\overline{X}_n - \mu)}{\sigma} . $$ {#eq:clt-standardized}
:::

::: lean def:standardized-sum
:::

The two forms are equal because $S_n - n\mu = n(\overline{X}_n - \mu)$. The rules for the mean and the variance of $aX + b$ (@prop:variance-formula) give
$$ \mathbb{E}[Z_n] = \frac{\mathbb{E}[S_n] - n\mu}{\sigma\sqrt n} = 0 , \qquad \operatorname{Var}(Z_n) = \frac{\operatorname{Var}(S_n)}{\sigma^2 n} = 1 . $$
So each $Z_n$ has the mean 0 and the variance 1, the same as the standard normal law. The central limit theorem says that the whole law of $Z_n$ comes close to the standard normal law:
$$ \mathbb{P}(Z_n \le x) \to \Phi(x) \quad \text{for each real } x , $$ {#eq:clt-limit}
where $\Phi$ is the standard normal distribution function (@def:standard-normal-cdf). In the language of Chapter 10, $Z_n$ converges in distribution to a standard normal variable. @sec:clt-mgf-proof proves this when $X_1$ has a moment generating function near 0 (@thm:clt-mgf), and @sec:clt-general states it with only a finite variance (@thm:clt).

The conditions are few. The variables must be independent, have one law, and have a finite variance. Nothing else about the law of $X_1$ matters: it can be discrete or continuous, symmetric or skewed. Only $\mu$ and $\sigma$ enter, through the standardization.

## The normal approximation

In practice we read @eq:clt-limit backwards. For a large $n$ and numbers $a < b$,
$$ \mathbb{P}(a < S_n \le b) = \mathbb{P}\Big(\frac{a - n\mu}{\sigma\sqrt n} < Z_n \le \frac{b - n\mu}{\sigma\sqrt n}\Big) \approx \Phi\Big(\frac{b - n\mu}{\sigma\sqrt n}\Big) - \Phi\Big(\frac{a - n\mu}{\sigma\sqrt n}\Big) . $$ {#eq:clt-approx}
This turns a question about a sum of $n$ variables, whose exact law can be hard to compute, into two values of $\Phi$. Three values are worth remembering: $\Phi(1) - \Phi(-1) \approx 0.683$, $\Phi(1.96) - \Phi(-1.96) \approx 0.95$ and $\Phi(3) - \Phi(-3) \approx 0.997$. A sum lies within one standard deviation of its mean about two times in three, and within three standard deviations nearly always.

::: example ex:clt-dice-600 (A worked example: 600 dice)
Roll 600 fair dice. One die has $\mu = 3.5$ and $\sigma^2 = \frac{35}{12}$, so the sum has the mean 2100 and the standard deviation $\sqrt{600 \cdot 35/12} = \sqrt{1750} \approx 41.83$. What is the probability that the sum is at least 2150?

The value 2150 is $\frac{50}{41.83} \approx 1.195$ standard deviations above the mean. By @eq:clt-approx,
$$ \mathbb{P}(S_{600} \ge 2150) \approx 1 - \Phi(1.195) \approx 0.116 . $$
An exact computation, with the law of the sum found by repeated convolution, gives $0.1184$. The approximation has an error of about $0.002$, and @sec:clt-uses shows how to make it smaller.

Compare with the weak law. In @ex:lln-dice, Chebyshev's inequality gave $\mathbb{P}(|S_{600} - 2100| \ge 300) \le 0.019$. The value 300 is $7.17$ standard deviations, and the normal approximation gives $2(1 - \Phi(7.17)) \approx 7.4 \cdot 10^{-13}$. The exact value is $6.5 \cdot 10^{-13}$. Chebyshev's bound is true, but it is larger than the truth by a factor of $10^{10}$.
:::

## Shape and skew

@fig:clt-dice showed dice, whose law is symmetric about its mean. A skewed law takes longer. Let $X_i$ be exponential with the mean 1 (@def:exponential-law), so $\mu = \sigma = 1$. The sum $S_n$ has the gamma density $\frac{x^{n-1} e^{-x}}{(n-1)!}$ for $x > 0$ (@def:gamma-law), and $Z_n = \frac{S_n - n}{\sqrt n}$ has the density $\sqrt n \, g_n(n + \sqrt n z)$, where $g_n$ is that gamma density. @fig:clt-exponential draws it. The peak of $Z_n$ is at $z = -\frac{1}{\sqrt n}$, to the left of 0, and the right tail is longer than the left one. Both defects fade as $n$ grows, but slowly.

::: figure fig:clt-exponential {fig=p1-clt-exponential width=1}
The density of the standardized sum $Z_n$ of $n$ exponential variables with the mean 1, for $n = 1, 3, 10, 50$, with the standard normal density $\varphi$ (dashed). For $n = 1$ the density jumps from 0 to 1 at $z = -1$. The other curves are skewed to the right, with the peak at $z = -\frac{1}{\sqrt n}$. Their largest distances to $\varphi$ are $0.161$, $0.070$ and $0.028$.
:::

The third moment measures the skew. Let $Y_i = \frac{X_i - \mu}{\sigma}$ and $\gamma = \mathbb{E}[Y_1^3]$. Then $Z_n = \frac{1}{\sqrt n}(Y_1 + \cdots + Y_n)$. Expand the cube of the sum. A term $Y_i Y_j Y_k$ with an index that appears only once has the mean 0, because the variables are independent and each has the mean 0 (@thm:expectation-product-independent). Only the $n$ terms $Y_i^3$ remain, so
$$ \mathbb{E}[Z_n^3] = \frac{n\gamma}{n^{3/2}} = \frac{\gamma}{\sqrt n} . $$
The standard normal law has the third moment 0. For the exponential law $\gamma = 2$, and the skew of $Z_n$ is $\frac{2}{\sqrt n}$. It is $0.28$ for $n = 50$ and $0.02$ for $n = 10000$. For a symmetric law $\gamma = 0$, and the approximation is better from the start. @sec:clt-berry-esseen turns this into a bound on the error.

::: pitfall pit:clt-not-the-data (The theorem is about sums, not about the data)
The central limit theorem does not say that the data become normal when there are many of them. A sample of 10000 exponential waiting times has a histogram that looks exponential, not normal. The theorem is about one number computed from the sample, the sum or the mean, over many repetitions of the whole sample. It also does not say that $S_n$ converges: $S_n$ spreads like $\sqrt n$ and has no limit law. Only the standardized $Z_n$ has one.
:::

::: check chk:clt-statement
1. Let $X_i$ be 1 or 0 with the probabilities $p$ and $1 - p$. Write $Z_n$ in terms of $S_n$, $n$ and $p$.
2. The waiting times at a counter are i.i.d. with the mean 2 minutes and the standard deviation 2 minutes. Approximate the probability that 100 customers wait more than 230 minutes in total.
3. Why does the theorem need $\sigma^2 > 0$?
:::
