---
title: Summary
---

- Data $x_1, \ldots, x_n$ are the values of an i.i.d. sample $X_1, \ldots, X_n$ from an unknown distribution function $F$ (@def:desc-iid-sample). Each summary of the data is then a random variable.
- The mean minimizes the sum of the squared deviations, and the median minimizes the sum of the absolute deviations (@prop:desc-mean-minimizes, @prop:desc-median-minimizes). The trimmed mean removes $\lfloor \alpha n \rfloor$ values at each end (@def:desc-trimmed-mean). One wild value can move the mean as far as we like, but not the median or the trimmed mean.
- The sample variance $S_n^2$ divides the sum of the squared deviations by $n - 1$ (@def:desc-sample-variance, @prop:desc-variance-identity). Welford's update computes it in one pass without the loss of digits of the textbook formula (@alg:desc-welford). The MAD is the median of the distances to the median, and $1.4826 \cdot \operatorname{MAD}$ estimates $\sigma$ for normal data (@def:desc-mad).
- The order statistics are the sorted sample (@def:desc-order-statistics). The law of $X_{(k)}$ comes from a binomial count: $X_{(k)} \le x$ when at least $k$ values are at most $x$ (@prop:desc-order-statistic-cdf). For a uniform sample, $X_{(k)}$ has the Beta law with the parameters $k$ and $n + 1 - k$.
- The sample quantile of order $p$ is $X_{(\lceil np \rceil)}$ (@def:desc-sample-quantile). Programs use other conventions, which differ by at most about one gap between neighbouring values. The box plot draws the five-number summary with fences at $1.5 (Q_3 - Q_1)$.
- The empirical distribution function $F_n$ puts the mass $\frac1n$ on each value (@def:desc-ecdf). $n F_n(x)$ is binomial, so $F_n(x)$ has the mean $F(x)$ and the variance $\frac{F(x)(1 - F(x))}{n}$, and it converges to $F(x)$ almost surely (@prop:desc-ecdf-moments, @thm:desc-ecdf-pointwise).
- The Glivenko-Cantelli theorem: $D_n = \sup_x \lvert F_n(x) - F(x) \rvert \to 0$ almost surely, for every $F$ (@thm:desc-glivenko-cantelli). The DKW inequality $\mathbb{P}(D_n > \varepsilon) \le 2e^{-2n\varepsilon^2}$ gives a band of the half width $\sqrt{\ln(2/\alpha)/(2n)}$ that holds the whole of $F$ with the probability at least $1 - \alpha$ (@thm:desc-dkw).
- A histogram estimates a density with a bias that grows with the bin width and a variance that grows as the width shrinks. The kernel density estimate $\hat{f}_h$ is a mean of $n$ bumps of the width $h$, and it is a density (@def:desc-kde, @prop:desc-kde-density). The best bandwidth shrinks like $n^{-1/5}$, and Silverman's rule $0.9 \min(s, \frac{Q_3 - Q_1}{1.34}) \, n^{-1/5}$ is a common first choice (@alg:desc-kde).
- A quantile-quantile plot draws the sorted data against the quantiles of a model law at $p_k = \frac{k - 1/2}{n}$. A line means that the data fit a location-scale family, and the curves show skew and heavy tails.
- For pairs of values, the sample covariance and the correlation coefficient $r$ measure a linear trend only. Anscombe's four data sets and the parabola $y = x^2$ show that a correlation must come with a scatter plot.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S_n^2$ | the sample variance of the first $n$ variables, with the divisor $n - 1$ | @sec:desc-summaries |
| $\hat{\sigma}_n^2$ | the variance of the sample with the divisor $n$ | @sec:desc-summaries |
| $\operatorname{MAD}$ | the median absolute deviation of the data | @sec:desc-summaries |
| $X_{(k)}$ | the order statistic number $k$ of a sample | @sec:desc-order |
| $F_n$ | the empirical distribution function of the first $n$ values of a sample | @sec:desc-ecdf |
| $D_n$ | the largest distance $\sup_x \lvert F_n(x) - F(x) \rvert$ between the empirical and the true distribution function | @sec:desc-glivenko |
| $\hat{f}_h$ | the kernel density estimate with the bandwidth $h$ | @sec:desc-density |
