---
title: Summary
---

- The pgf of a count $X$ is $G_X(s) = \mathbb{E}[s^X] = \sum_k \mathbb{P}(X = k) s^k$ (@def:pgf). It converges for $|s| \le 1$, its coefficients are the probabilities, and it fixes the law. The mean is $G'(1)$, and $\operatorname{Var}(X) = G''(1) + G'(1) - G'(1)^2$ (@prop:gf-pgf-moments).
- The pgf of a sum of independent counts is the product of the pgfs (@thm:pgf-sum-independent). A sum with a random number $N$ of terms has the pgf $G_N \circ G_X$ (@prop:gf-random-sum).
- In a branching process the generation $n$ has the pgf $G_n$, the $n$-th iterate of the offspring pgf (@def:branching-process). The extinction probability is the smallest fixed point of $G$ in $[0, 1]$, and it is 1 exactly when $\mu \le 1$, if $p_1 < 1$ (@thm:extinction-probability).
- The mgf of a random variable is $M_X(t) = \mathbb{E}[e^{tX}]$ (@def:mgf). For a normal law it is $e^{\mu t + \sigma^2 t^2/2}$ (@prop:mgf-normal).
- If the mgf is finite near 0, then it is the series $\sum_n \mathbb{E}[X^n] t^n / n!$, and $M_X^{(n)}(0) = \mathbb{E}[X^n]$ (@thm:mgf-moments).
- The mgf of a sum of independent variables is the product of the mgfs (@thm:mgf-sum-independent). An mgf that is finite near 0 fixes the law (@thm:mgf-uniqueness, proved in P3). The moments do not always fix a law (@ex:gf-lognormal).
- The mgf bounds tails: $\mathbb{P}(X \ge a) \le e^{-ta} M_X(t)$ for $t > 0$ (@sec:gf-forward).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G_X(s)$ | the probability generating function of a count $X$ | @sec:gf-pgf |
| $M_X(t)$ | the moment generating function of $X$ | @sec:gf-mgf |
