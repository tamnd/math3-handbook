---
title: Summary
---

- A random series $\sum_n X_n$ of independent terms converges with the probability $0$ or $1$. The strong law reduces to such a series: if $\sum_k (X_k - \mu)/k$ converges, then $S_n / n \to \mu$, by Kronecker's lemma (@lem:slaw-kronecker). The series $\sum_k \varepsilon_k / k$ converges, and its sum has the variance $\pi^2/6$.
- Kolmogorov's maximal inequality bounds the chance that a path of partial sums leaves a band by $\operatorname{Var}(S_n) / \lambda^2$ (@thm:slaw-maximal). The proof uses the first exit time $\tau$, a stopping time. Lévy's inequality compares the maximum with the last sum for symmetric terms (@prop:slaw-levy-inequality), and for bounded terms with $\operatorname{Var}(S_n)$ large against $(\lambda + c)^2$ the path leaves the band with a high probability (@lem:slaw-lower-maximal).
- If $\sum_n \operatorname{Var}(X_n) < \infty$ for independent centred terms, then $\sum_n X_n$ converges almost surely (@thm:slaw-variance-series). The series $\sum_n \varepsilon_n a_n$ converges if and only if $\sum_n a_n^2 < \infty$ (@prop:slaw-rademacher).
- Kolmogorov's three series theorem decides every series of independent terms: with $Y_n = X_n \mathbf{1}\{\lvert X_n \rvert \le c\}$, the series converges almost surely if and only if $\sum_n \mathbb{P}(\lvert X_n \rvert > c)$, $\sum_n \mathbb{E}[Y_n]$ and $\sum_n \operatorname{Var}(Y_n)$ converge (@thm:slaw-three-series). Its necessity uses symmetrization and the lower maximal inequality.
- Kolmogorov's strong law: if $\sum_n \operatorname{Var}(X_n) / n^2 < \infty$, then $(S_n - \mathbb{E}[S_n]) / n \to 0$ almost surely (@thm:slaw-kolmogorov). With the truncation at the level $n$, it proves the strong law for i.i.d. variables with a finite mean (@prop:slaw-iid-truncation).
- The finite mean cannot be dropped: if $\mathbb{E}[\lvert X_1 \rvert] = \infty$, then $\limsup_n \lvert S_n \rvert / n = \infty$ (@thm:slaw-converse), and the running means of Cauchy variables never settle. Nonnegative variables with an infinite mean have $S_n / n \to \infty$ (@prop:slaw-infinite-mean).
- Uses: renewal counts have $N_t / t \to 1/\mu$ (@prop:slaw-renewal); the empirical distribution function converges uniformly (@prop:slaw-glivenko-cantelli); the information per symbol of a source tends to its entropy, which is $0.7219$ bits for a biased bit with $p = 0.2$.
- The law of the iterated logarithm gives the exact size of the swings: $\limsup_n S_n / \sqrt{2 \sigma^2 n \log \log n} = 1$ (@prop:slaw-lil), stated here and proved in P4.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S_n$ | the partial sum $X_1 + \cdots + X_n$ | @sec:slaw-random-series |
| $Y_n$ | the truncation $X_n \mathbf{1}\{\lvert X_n \rvert \le c\}$ | @sec:slaw-three-series |
| $\varepsilon_n$ | independent random signs, each $1$ or $-1$ with the probability $\frac12$ | @sec:slaw-random-series |
| $N_t$ | the number of renewals by the time $t$ | @sec:slaw-uses |
| $F_n(x)$ | the empirical distribution function of $X_1, \ldots, X_n$ | @sec:slaw-uses |
