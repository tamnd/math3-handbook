---
title: Random series
---

Let $X_1, X_2, \ldots$ be independent random variables, and let $S_n = X_1 + \cdots + X_n$. The series $\sum_n X_n$ is a **random series**: for each outcome $\omega$ it is a series of real numbers, and it converges or not. The event $\{\sum_n X_n \text{ converges}\}$ does not change when finitely many terms change, so it is a tail event. By Kolmogorov's 0-1 law (@thm:indep-kolmogorov-01) its probability is $0$ or $1$. The series of @ex:indep-sign-series showed both cases in a simulation. This section finds the quantity that separates them.

## Means and variances of the partial sums

For the series with fair signs, $X_k = \varepsilon_k a_k$ with numbers $a_k$ and independent signs $\varepsilon_k = \pm 1$, each partial sum has the mean $0$. The variances add by @prop:indep-variance-pairwise, so
$$ \operatorname{Var}(S_n) = \sum_{k \le n} a_k^2 . $$

::: example ex:slaw-sign-variances (Two series with signs)
For $a_k = 1/k$ the variance of $S_n$ is $\sum_{k \le n} 1/k^2$, and it increases to $\pi^2/6 = 1.6449$. For $a_k = 1/\sqrt{k}$ it is $\sum_{k \le n} 1/k$, which grows like $\log n$ and has no limit.

In @fig:slaw-opening the twenty paths of the first series end with a spread of about $\pm 2.5$, about two standard deviations of $\sqrt{1.6449} = 1.28$. For the second series at $n = 10^5$ the standard deviation is $\sqrt{\sum_{k \le 10^5} 1/k} = \sqrt{12.09} = 3.48$, and it grows without bound.
:::

A bounded variance does not by itself prove that a path converges. Chebyshev's inequality bounds the deviation of one partial sum $S_n$, but convergence is a statement on all partial sums after some place. @sec:slaw-maximal bounds all of them at once.

## The law of the limit

When the series converges almost surely, its sum $S = \sum_n X_n$ is a random variable. For the signs with $a_k = 1/k$, the law of $S$ is the law of the random harmonic series.

::: example ex:slaw-harmonic-law (The random harmonic series)
The program draws $10^5$ samples of $S_{1000} = \sum_{k \le 1000} \varepsilon_k / k$ with seed $12$. The tail after $1000$ has the variance $\sum_{k > 1000} 1/k^2 < 0.001$, so $S_{1000}$ is close to $S$. The samples have the mean $0.0027$ and the variance $1.6427$, near the exact values $0$ and $\sum_{k \le 1000} 1/k^2 = 1.6439$. The fraction of samples in $[-0.05, 0.05]$, divided by $0.1$, estimates the density at $0$ as $0.254$. Near $2$ the estimate is $0.121$.

@fig:slaw-harmonic draws the histogram. The density is flat near $0$, with a value close to $\frac14$, and it falls fast after $\pm 2$. The law is not normal, since a normal law with the variance $1.64$ has the density $0.311$ at $0$.
:::

::: figure fig:slaw-harmonic {fig=p3-slaw-harmonic width=0.8}
A histogram of $10^5$ samples of $\sum_{k \le 1000} \varepsilon_k / k$ with fair signs, against the normal density with the same variance $\pi^2/6$ (dashed). The histogram is flat near $0$ and falls faster in the tails.
:::

## Why a series decides the strong law

The strong law of large numbers is a statement on averages, and the averages come from a series. Let $X_1, X_2, \ldots$ be independent with the mean $\mu$, and put $Y_k = (X_k - \mu)/k$. Then
$$ \frac{S_n}{n} - \mu = \frac1n \sum_{k \le n} (X_k - \mu) = \frac1n \sum_{k \le n} k \, Y_k . $$
Kronecker's lemma (@lem:slaw-kronecker) says that the right side tends to $0$ whenever $\sum_k Y_k$ converges. So the strong law follows from the convergence of the random series $\sum_k (X_k - \mu)/k$. If the $X_k$ have the variance $\sigma^2$, this series has the sum of variances $\sigma^2 \sum_k 1/k^2 < \infty$, as for the harmonic series with signs.

N6 proved the strong law for pairwise independent variables with one law and a finite mean (@thm:fub-strong-law), the general form of the strong law of P1 (@thm:strong-law). Its proof by Etemadi uses truncation and subsequences. This chapter gives the older proof of Kolmogorov through series. It needs mutual independence, and in return it covers variables with different laws (@thm:slaw-kolmogorov) and decides the convergence of each series of independent terms (@thm:slaw-three-series).

::: check chk:slaw-random-series
1. For which real $a$ is $\sum_k \operatorname{Var}(\varepsilon_k / k^a)$ finite?
2. Let $X_k$ be independent with $\mathbb{P}(X_k = 2^k) = \mathbb{P}(X_k = -2^k) = 2^{-k-1}$ and $X_k = 0$ otherwise. Compute $\operatorname{Var}(X_k)$. Does $\sum_k X_k$ converge almost surely?
3. Why is the sum $S = \sum_k \varepsilon_k / k$ not a tail variable, although the event that the series converges is a tail event?
:::
