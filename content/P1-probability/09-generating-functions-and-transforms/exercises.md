---
title: Exercises
---

::: exercise exr:gf-classic-pgfs {level=1}
Find the pgf of each count, and then its mean from $G'(1)$. Here $0 < p < 1$, $q = 1 - p$ and $\lambda > 0$.

1. $X + 1$, where $X \sim \operatorname{Bin}(n, p)$.
2. $2Y$, where $Y \sim \operatorname{Poisson}(\lambda)$.
3. The number of failures before the first success in independent trials with the success probability $p$.
:::

::: exercise exr:gf-read-pmf {level=1}
Find the law and the mean of $X$ from its pgf.

1. $G_X(s) = \frac14 (s + s^2)^2$.
2. $G_X(s) = \dfrac{1}{2 - s}$ for $|s| < 2$.
:::

::: exercise exr:gf-classic-mgfs {level=1}
Find the mgf, and the interval where it is finite.

1. $X \sim \operatorname{Bin}(n, p)$.
2. $X \sim \operatorname{Geom}(p)$.
3. $X$ with the density $\frac12 e^{-|x|}$ on $\mathbb{R}$. Then find $\operatorname{Var}(X)$ from the mgf.
:::

::: exercise exr:gf-dice-three {level=1}
Roll three fair dice. Use the pgf $\big( \frac16 (s + s^2 + \cdots + s^6) \big)^3$ to find the probability of the sum 9, and compare it with the sum 10 of @ex:gf-three-dice. In the 17th century gamblers asked why 10 comes up more often than 9, since both sums have six partitions into three faces. Explain the answer.
:::

::: exercise exr:gf-normal-sum {level=2}
Let $X \sim \mathcal{N}(\mu_1, \sigma_1^2)$ and $Y \sim \mathcal{N}(\mu_2, \sigma_2^2)$ be independent.

1. Use mgfs to show that $X + Y \sim \mathcal{N}(\mu_1 + \mu_2, \sigma_1^2 + \sigma_2^2)$.
2. Find the law of $X - Y$.
3. The heights of women and men in a population are $\mathcal{N}(165, 7^2)$ and $\mathcal{N}(178, 8^2)$ in centimetres. Choose one woman and one man independently. Express the probability that the woman is taller with the standard normal distribution function $\Phi$ (@def:standard-normal-cdf).
:::

::: exercise exr:gf-exponential-moments {level=2}
Let $X \sim \operatorname{Exp}(\lambda)$.

1. Find $\mathbb{E}[X^n]$ from the mgf.
2. Find $\mathbb{E}[X^n]$ again by integration by parts and induction on $n$.
3. Find the third central moment $\mathbb{E}[(X - 1/\lambda)^3]$.
:::

::: exercise exr:gf-pgf-variance {level=2}
1. Use @prop:gf-pgf-moments to find the variance of $\operatorname{Geom}(p)$.
2. Use the pgf of $\operatorname{NegBin}(r, p)$ in the table of @sec:gf-sums to find its mean and variance.
:::

::: exercise exr:gf-branching-compute {level=2 compute=true}
This exercise uses the package `examples/P1/branching` of @alg:branching.

1. Run `Extinction` and `Frequency` for the law $(\frac14, \frac14, \frac12)$, and check the numbers of @sec:gf-branching.
2. Let the offspring law be $\operatorname{Poisson}(1.5)$, cut at 20 children: put the mass of $\{20, 21, \ldots\}$ on 20. Compute $q$, and compare it with the fraction of extinct runs in 10000 runs.
3. Let the offspring law be $\operatorname{Poisson}(1)$. Compute $1 - q_n$ for $n = 10$, 100 and 1000, and compare it with $2/n$. Estimate the fraction of runs that are alive after 100 generations.
:::

::: exercise exr:gf-lean-mgf-normal {level=2 lean=true}
In Mathlib, `ProbabilityTheory.mgf X P t` is the mgf $\mathbb{E}[e^{tX}]$ under the measure `P`, and `HasLaw X (gaussianReal μ v) P` says that $X$ has the law $\mathcal{N}(\mu, v)$. State @prop:mgf-normal in Lean, and prove it with the theorem `ProbabilityTheory.mgf_gaussianReal`. In what type is the variance $v$?
:::

::: lean exr:gf-lean-mgf-normal
:::

::: exercise exr:gf-binary-branching {level=2}
In a branching process, each member has two children with the probability $p$ and no children with the probability $q = 1 - p$.

1. Find $G$, $\mu$ and the fixed points of $G$.
2. Show that the extinction probability is $\min(1, q/p)$.
3. For $p = 0.6$, find the probability that the process dies out, and the probability that it dies out by the second generation.
:::

::: exercise exr:gf-random-sum-mean {level=2}
Let $S = X_1 + \cdots + X_N$, where $N, X_1, X_2, \ldots$ are independent counts, the $X_i$ have one law, and $N$ and $X_1$ have finite variances.

1. Use @prop:gf-random-sum to show that $\mathbb{E}[S] = \mathbb{E}[N] \, \mathbb{E}[X_1]$.
2. Show that $\operatorname{Var}(S) = \mathbb{E}[N] \operatorname{Var}(X_1) + \operatorname{Var}(N) \, \mathbb{E}[X_1]^2$.
3. Check part 2 on @ex:gf-eggs.
:::

::: exercise exr:gf-extinction-markov {level=3}
Let $(Z_n)$ be a branching process with the mean $\mu$, and let $p_1 < 1$.

1. Let $\mu < 1$. Use $\mathbb{E}[Z_n] = \mu^n$ and @thm:markov-inequality to show that $\mathbb{P}(Z_n \ge 1) \le \mu^n$. Deduce that $q = 1$, and that the mean time to extinction is finite.
2. Let $\mu = 1$. Show that $G(s) > s$ for $0 \le s < 1$, and deduce $q = 1$ without @thm:extinction-probability.
3. Let $\mu > 1$. Show that $G(s) < s$ for $s$ near 1 with $s < 1$, and deduce that $q < 1$.
:::

::: exercise exr:gf-mgf-sum {level=3}
Let $X_1, \ldots, X_n$ be independent with one law, with the mgf $M$ finite near 0, and let $\bar X = (X_1 + \cdots + X_n)/n$.

1. Show that $M_{\bar X}(t) = M(t/n)^n$.
2. Find the law of $\bar X$ for $X_i \sim \mathcal{N}(\mu, \sigma^2)$, and for $X_i \sim \operatorname{Exp}(\lambda)$.
3. Let $X_i$ have the mean $m$. Show that $M(t/n)^n \to e^{mt}$ as $n \to \infty$, for each fixed $t$ near 0. What does this suggest about $\bar X$?
:::

::: exercise exr:gf-generation-variance {level=3}
Let the offspring law have the mean $\mu$ and the variance $\sigma^2$, and let $v_n = \operatorname{Var}(Z_n)$.

1. Differentiate $G_{n+1} = G_n \circ G$ twice, and show that $v_{n+1} = \mu^2 v_n + \mu^n \sigma^2$.
2. Deduce that $v_n = \sigma^2 \mu^{n-1} (\mu^n - 1)/(\mu - 1)$ for $\mu \ne 1$, and $v_n = n \sigma^2$ for $\mu = 1$.
3. Let $p_1 < 1$. For $\mu = 1$ the mean stays 1 and the variance grows. Explain how this fits with $q = 1$.
:::

::: exercise exr:gf-loaded-dice-impossible {level=3}
Show that two dice cannot be loaded so that the sum of their faces is uniform on $\{2, 3, \ldots, 12\}$. Hint: write the pgfs as $s \, a(s)$ and $s \, b(s)$ with polynomials of degree at most 5, and look at the real roots of $a$, $b$ and $1 + s + \cdots + s^{10}$.
:::

::: exercise exr:gf-sicherman-dice {level=3}
One die has the faces 1, 2, 2, 3, 3, 4, and another die has the faces 1, 3, 4, 5, 6, 8.

1. Show that the sum of these two dice has the same law as the sum of two ordinary dice. Hint: $s + s^2 + \cdots + s^6 = s (1 + s)(1 + s + s^2)(1 - s + s^2)$.
2. Show that this is the only other pair of dice with positive integer faces and this sum law.
:::

::: exercise exr:gf-family-names {level=4 source=watson1875}
In 1873 Francis Galton asked for the probability that a family name dies out [@watson1875]. Each man passes the name to his sons. Let the number of sons have the law $p_0 = \frac12$ and $p_k = \frac15 (\frac35)^{k-1}$ for $k \ge 1$.

1. Check that this is a law, and find its pgf and its mean.
2. Find the probability $q$ that the name of one man dies out.
3. Find the probability that a name held by $m$ men today dies out, if their families are independent.
4. Henry William Watson computed $G_n$, and he concluded that every name dies out in the end. Find the error in this conclusion with @thm:extinction-probability. David Kendall (1966) tells the story [@kendall1966].
:::

## Talk about it

- Explain to a friend how a polynomial can hold a probability law, and why multiplying two polynomials adds two independent counts.
- Discuss with a partner: a population with a mean of exactly 1 child per member keeps its mean size 1 in each generation, but if $p_1 < 1$, it dies out with probability 1. How can both be true?
- Discuss in a group which family names in your country are common and which are rare. Does @thm:extinction-probability explain why a few names become common?
- Small project: run the branching simulation for an offspring law that you choose, draw the curve $G$ and the cobweb of @fig:gf-extinction-fixed-point by hand, and show both to others.
