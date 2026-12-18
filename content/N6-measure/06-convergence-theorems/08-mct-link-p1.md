---
title: "Link: limits of expectations"
---

P1 used several limits of expectations and proved some of them only for discrete variables. This section proves them in general with the theorems of this chapter. The later chapters do not depend on it.

## The convergence theorems for expectations {#sec:mct-probability link=P1}

### Three theorems in the language of P1

The expectation of P1 (@def:expectation-general) is the integral over a probability space $(\Omega, \mathcal{F}, \mathbb{P})$, so this chapter applies to it with $\mu = \mathbb{P}$. Let $X_1, X_2, \dots$ and $X$ be random variables with $X_n \to X$ almost surely.

- If $0 \le X_1 \le X_2 \le \cdots$, then $\mathbb{E}[X_n] \to \mathbb{E}[X]$ in $[0, \infty]$ (@thm:mct-monotone).
- If $X_n \ge 0$, then $\mathbb{E}[X] \le \liminf_n \mathbb{E}[X_n]$ (@thm:mct-fatou).
- If $|X_n| \le Y$ with $\mathbb{E}[Y] < \infty$, then $\mathbb{E}[X_n] \to \mathbb{E}[X]$ (@thm:mct-dominated).

Since $\mathbb{P}(\Omega) = 1$, a constant is integrable. So bounded variables need no more: if $|X_n| \le c$ for all $n$, then $\mathbb{E}[X_n] \to \mathbb{E}[X]$ (@cor:mct-bounded). And Vitali's theorem (@thm:mct-vitali) applies with no condition on the space. For example, if $\mathbb{E}[X_n^2] \le C$ for all $n$, then the $X_n$ are uniformly integrable, and $\mathbb{E}[X_n] \to \mathbb{E}[X]$.

### The tail formula

For a random variable $N$ with values in $\{0, 1, 2, \dots\}$, each value $k$ is the number of $i \ge 1$ with $i \le k$. So $N = \sum_{i \ge 1} \mathbf{1}_{\{N \ge i\}}$, and @prop:mct-series gives part 1 of @prop:tail-formula in one line:
$$ \mathbb{E}[N] = \sum_{i=1}^{\infty} \mathbb{P}(N \ge i) . $$

### Wald's identity in general

P1 proved Wald's identity (@thm:wald-identity) for discrete terms, and stated Wald's version with a stopping time. Here is a proof of both with no condition on the law of the terms.

::: example ex:mct-wald
Let $X_1, X_2, \dots$ be independent with one law and $\mathbb{E}[|X_1|] < \infty$, with mean $m = \mathbb{E}[X_1]$. Let $N$ take values in $\{0, 1, 2, \dots\}$ with $\mathbb{E}[N] < \infty$. Suppose that, for each $i$, the event $\{N \ge i\}$ is independent of $X_i$. This holds if $N$ is independent of the sequence, and also if $N$ is a stopping time, because then $\{N \ge i\}$ is decided by $X_1, \dots, X_{i-1}$. Let
$$ S = X_1 + \cdots + X_N = \sum_{i=1}^{\infty} X_i \mathbf{1}_{\{N \ge i\}} . $$
For each $\omega$, all terms after the first $N(\omega)$ are zero. First take absolute values. Let $T = \sum_i |X_i| \mathbf{1}_{\{N \ge i\}}$. By @prop:mct-series, independence (@thm:expectation-product-independent) and the tail formula,
$$ \mathbb{E}[T] = \sum_{i=1}^{\infty} \mathbb{E}[|X_i|] \, \mathbb{P}(N \ge i) = \mathbb{E}[|X_1|] \, \mathbb{E}[N] < \infty . $$
So $T$ is an integrable envelope of the partial sums $\sum_{i \le n} X_i \mathbf{1}_{\{N \ge i\}}$, which tend to $S$. By @thm:mct-dominated, or directly by @cor:mct-series-signed,
$$ \mathbb{E}[S] = \sum_{i=1}^{\infty} \mathbb{E}[X_i] \, \mathbb{P}(N \ge i) = m \, \mathbb{E}[N] . $$
:::

This finishes the proof that P1 left to @exr:ce-wald-proof, without a bound on $N$ and without a sign condition on the $X_i$.

### The tower rule for a discrete condition

The proof of @thm:wald-identity also used the tower rule (@thm:tower-rule) for a discrete $N$ and a sum $S$ that need not be discrete. With the general integral this is one more series. Let $N$ take the values $n$ with $\mathbb{P}(N = n) > 0$, and let $\mathbb{E}[|S|] < \infty$. The events $\{N = n\}$ are disjoint with union $\Omega$, so $S = \sum_n S \mathbf{1}_{\{N = n\}}$, and $\sum_n \mathbb{E}[|S| \mathbf{1}_{\{N = n\}}] = \mathbb{E}[|S|] < \infty$. By @cor:mct-series-signed,
$$ \mathbb{E}[S] = \sum_n \mathbb{E}[S \mathbf{1}_{\{N = n\}}] = \sum_n \mathbb{E}[S \mid N = n] \, \mathbb{P}(N = n) , $$
where $\mathbb{E}[S \mid N = n] = \mathbb{E}[S \mathbf{1}_{\{N = n\}}] / \mathbb{P}(N = n)$. This is the tower rule.

::: check chk:mct-link-p1
1. Let $X_n = X \mathbf{1}_{\{|X| \le n\}}$ for an integrable $X$. Which theorem gives $\mathbb{E}[X_n] \to \mathbb{E}[X]$?
2. Roll a fair die until the first 6. Use @ex:mct-wald to find the mean of the sum of the rolls.
3. Why does the non-example of P1, where $N$ reads $X_2$ to decide whether to stop after $X_1$, fail the condition of @ex:mct-wald?
:::
