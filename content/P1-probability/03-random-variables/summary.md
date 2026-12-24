---
title: Summary
---

- A random variable is a function $X : \Omega \to \mathbb{R}$ for which each set $\{X \in B\}$, with $B$ a Borel set, is an event (@def:random-variable). It is enough to check the sets $\{X \le x\}$ (@prop:rv-halflines). Sums, products, maxima and continuous or monotone functions of random variables are random variables.
- The distribution $\mu_X(B) = \mathbb{P}(X \in B)$ is a probability on the Borel sets of $\mathbb{R}$ (@def:distribution). Different random variables can have the same distribution, and each probability on $\mathbb{R}$ is the distribution of some random variable.
- The distribution function $F_X(x) = \mathbb{P}(X \le x)$ is nondecreasing, continuous from the right, and goes from 0 to 1 (@thm:cdf-properties). Its jump at $x$ is $\mathbb{P}(X = x)$. Each function with these properties is a distribution function (@thm:quantile-transform).
- The distribution function determines the distribution (@thm:cdf-determines-distribution). The proof uses the uniqueness theorem for probabilities that agree on half-lines.
- A discrete random variable lives on a countable set. Its pmf $p_X(x) = \mathbb{P}(X = x)$ is nonnegative and sums to 1, and $\mathbb{P}(X \in B)$ is the sum of $p_X$ over $B$ (@prop:pmf-sums-to-one).
- A density $f_X$ gives $F_X(x) = \int_{-\infty}^{x} f_X$ (@def:density). Probabilities are areas, single points have the probability 0, and $F_X' = f_X$ where $f_X$ is continuous. A density value is not a probability and may exceed 1.
- Some random variables are neither discrete nor have a density: a mixture such as the wait at a traffic light, or the Cantor distribution, whose distribution function is continuous.
- For $Y = g(X)$, find $F_Y$ from the events $\{g(X) \le y\}$. For a smooth one-to-one $g$ with the inverse $h$, $f_Y(y) = f_X(h(y)) \lvert h'(y) \rvert$ (@thm:density-transform).
- The quantile function $F^{-1}(u) = \inf \{ x : F(x) \ge u \}$ satisfies $F^{-1}(u) \le x$ exactly when $u \le F(x)$ (@prop:rv-quantile-switch). If $U$ is uniform on $(0, 1)$, then $F^{-1}(U)$ has the distribution function $F$. This is the first method to simulate a random variable.
- The empirical distribution function of a sample comes close to the true one, and the largest distance $D_n$ shrinks like $\frac{1}{\sqrt n}$ in the experiment of @sec:rv-quantiles.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu_X$ | the distribution of the random variable $X$, the probability $B \mapsto \mathbb{P}(X \in B)$ on the Borel sets | @sec:rv-distributions |
| $X \sim \mu$ | the random variable $X$ has the distribution $\mu$ | @sec:rv-distributions |
| $F_X(x)$ | the distribution function of $X$, the function $x \mapsto \mathbb{P}(X \le x)$ | @sec:rv-distribution-functions |
| $p_X(x)$ | the probability mass function of $X$, the function $x \mapsto \mathbb{P}(X = x)$ | @sec:rv-discrete |
| $f_X(x)$ | a density of $X$ | @sec:rv-densities |
| $F_X^{-1}(u)$ | the quantile function of $X$, the function $u \mapsto \inf \{ x : F_X(x) \ge u \}$ on $(0, 1)$ | @sec:rv-quantiles |
