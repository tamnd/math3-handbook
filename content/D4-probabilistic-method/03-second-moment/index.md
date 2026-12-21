---
title: The second moment method
---

Suppose that the mean number of copies of $K_4$ in a random graph is large. Does the graph have a copy of $K_4$ with probability close to 1? @sec:fmm-limits showed that a large mean does not decide this, since a count can be huge on a rare event.

@fig:smm-opening shows the number $X$ of copies of $K_4$ in 1000 samples of $G(n, p)$ with $n = 100$. For $p = 2 \cdot 100^{-2/3}$ the mean is $2.51$, and about one graph in ten has no $K_4$. For $p = 3 \cdot 100^{-2/3}$ the mean is $28.59$, and each of the 1000 graphs has a $K_4$.

::: figure fig:smm-opening {fig=d4-smm-opening width=1}
The number $X$ of copies of $K_4$ in 1000 samples of $G(100, p)$. (a) For $p = 2 \cdot 100^{-2/3}$, the mean is $2.51$ and 105 samples have $X = 0$. (b) For $p = 3 \cdot 100^{-2/3}$, the mean is $28.59$, the counts lie between 5 and 66, and no sample has $X = 0$. The dashed lines mark the means.
:::

Chebyshev's inequality bounds the probability that $X$ is far from its mean, and 0 is at the distance $\mathbb{E} X$ from the mean. So
$$ \mathbb{P}(X = 0) \le \frac{\operatorname{Var} X}{(\mathbb{E} X)^2} . $$
When the variance is small against the square of the mean, the count is positive with high probability. The chapter applies this to prime factors, distinct subset sums, the threshold of $K_4$ and the clique number of $G(n, 1/2)$, and it shows where the method fails.

## Goals

After this chapter you can:

- bound $\mathbb{P}(X = 0)$ by $\operatorname{Var} X / (\mathbb{E} X)^2$, and bound the variance of a count by the sum $\Delta$;
- use the inequality of Paley and Zygmund for a variable $X \ge 0$;
- prove that almost all integers $n \le N$ have about $\ln \ln N$ prime factors;
- prove that a set of $k$ integers in $[n]$ with distinct subset sums has $k \le \log_2 n + \frac12 \log_2 \log_2 n + O(1)$;
- prove that $n^{-2/3}$ is the threshold for a copy of $K_4$ in $G(n, p)$;
- prove that the clique number of $G(n, 1/2)$ takes one of two values whp;
- give a graph $H$ for which the mean number of copies tends to infinity while the probability of a copy tends to 0.

## Prerequisites

From Chapter 1 you need the first moment method (@eq:fmm-first-moment) and the mean of a count (@eq:fmm-mean-count). From P1 you need the [[variance|variance]] and the [[covariance|covariance]] (@def:variance, @def:covariance). You also need the variance of a sum (@thm:variance-of-sum), Chebyshev's inequality (@thm:chebyshev-inequality) and the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz-expectation). From P3 you need that [[pairwise-independent|pairwise independent]] variables have additive variance (@prop:indep-variance-pairwise). From D1 you need [[clique|cliques]] (@def:col-clique-independent), [[derangement|derangements]] (@thm:derangement-count), and from F1 the [[prime-factorization|prime factorization]] of an integer. @sec:smm-k4 and @sec:smm-clique use the random graph $G(n, p)$ of the front matter.
