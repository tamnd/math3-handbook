---
title: Variance and Chebyshev's inequality
---

The expectation gives the center of a random variable. It does not say how far the values spread around the center. A fair die and a coin that pays 1 or 6 with equal chances both have the mean $7/2$, but the second spreads more. The variance measures this spread, and Chebyshev's inequality turns it into a bound on probabilities.

## Variance

::: definition def:variance-finite (Variance)
Let $X$ be a random variable on a finite space, with $\mu = \mathbb{E}[X]$. The **variance** of $X$ is
$$ \operatorname{Var}(X) = \mathbb{E}\bigl[(X - \mu)^2\bigr] = \sum_{\omega \in \Omega} p(\omega) \bigl(X(\omega) - \mu\bigr)^2 . $$
Its square root is the standard deviation of $X$.
:::

::: lean def:variance-finite
:::

The variance is a sum of nonnegative terms, so $\operatorname{Var}(X) \ge 0$. It is 0 exactly when $X$ equals $\mu$ at every outcome of positive weight. The standard deviation has the same unit as $X$; the variance is easier to compute.

::: proposition prop:dp-variance-rules (Rules for the variance)
Let $X$ and $Y$ be random variables on a finite space, and let $a$ and $b$ be real numbers.

1. $\operatorname{Var}(X) = \mathbb{E}[X^2] - \mathbb{E}[X]^2$.
2. $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$.
3. If $X$ and $Y$ are independent, then $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$.
:::

::: proof
Part 1: expand the square, $(X - \mu)^2 = X^2 - 2\mu X + \mu^2$, and use linearity: $\mathbb{E}[X^2] - 2\mu \cdot \mu + \mu^2 = \mathbb{E}[X^2] - \mu^2$. Part 2: $aX + b$ has the mean $a\mu + b$, so $(aX + b) - (a\mu + b) = a(X - \mu)$, and its square is $a^2 (X - \mu)^2$.

Part 3: let $\nu = \mathbb{E}[Y]$. Then $X + Y$ minus its mean is $(X - \mu) + (Y - \nu)$, and
$$ \operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2 \, \mathbb{E}\bigl[(X - \mu)(Y - \nu)\bigr] . $$
The random variables $X - \mu$ and $Y - \nu$ are independent, since each event $\{X - \mu = s\}$ is an event $\{X = s + \mu\}$. By @prop:dp-product-mean the last expectation is $\mathbb{E}[X - \mu] \, \mathbb{E}[Y - \nu] = 0 \cdot 0$.
:::

::: lean prop:dp-variance-rules
:::

The proof of part 3 uses only that $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ for each pair. So the variance of a sum of pairwise independent random variables is the sum of their variances.

::: example ex:dp-variance-trials (The variance of a count of successes)
An indicator $\chi_A$ with $\mathbb{P}(A) = q$ satisfies $\chi_A^2 = \chi_A$, so $\operatorname{Var}(\chi_A) = q - q^2 = q(1 - q)$. The number of successes in $n$ independent trials with the success probability $q$ is a sum of $n$ independent indicators. So it has the mean $nq$ and the variance $nq(1 - q)$. For a fair die, $\mathbb{E}[X^2] = 91/6$ and the variance is $91/6 - 49/4 = 35/12$.
:::

## Markov and Chebyshev

A random variable with values that are never negative cannot often be much larger than its mean: the large values would pull the mean up.

::: proposition prop:dp-markov (Markov's inequality)
Let $X$ be a random variable with $X(\omega) \ge 0$ for all $\omega$, and let $a > 0$. Then
$$ \mathbb{P}(X \ge a) \le \frac{\mathbb{E}[X]}{a} . $$
:::

::: proof
Let $A = \{X \ge a\}$. At each outcome $X \ge a \chi_A$: on $A$ the right side is $a \le X$, and off $A$ it is $0 \le X$. Each term of the sum for $\mathbb{E}[X]$ is at least the term for $a \chi_A$, so $\mathbb{E}[X] \ge a \, \mathbb{E}[\chi_A] = a \, \mathbb{P}(A)$.
:::

::: lean prop:dp-markov
:::

::: theorem thm:chebyshev-finite (Chebyshev's inequality)
Let $X$ be a random variable on a finite space with the mean $\mu$, and let $t > 0$. Then
$$ \mathbb{P}\bigl(\lvert X - \mu \rvert \ge t\bigr) \le \frac{\operatorname{Var}(X)}{t^2} . $$
:::

::: proof
The events $\{\lvert X - \mu \rvert \ge t\}$ and $\{(X - \mu)^2 \ge t^2\}$ are the same. Apply @prop:dp-markov to the random variable $(X - \mu)^2 \ge 0$ with $a = t^2$; its mean is $\operatorname{Var}(X)$.
:::

::: lean thm:chebyshev-finite
:::

Chebyshev's inequality says that a random variable rarely lies many standard deviations away from its mean: with $t = k \sqrt{\operatorname{Var}(X)}$ the bound is $1/k^2$. The bound is often far from the truth, but it holds for every random variable, and it needs only the variance.

## How good is a simulation?

Let $\hat p$ be the estimate of @alg:simulate-finite: the mean of $T$ independent indicators with the mean $p = \mathbb{P}(A)$. By @prop:dp-variance-rules, $T \hat p$ has the variance $T p (1 - p)$, so $\hat p$ has the variance $p(1 - p)/T \le 1/(4T)$, since $p(1 - p) \le 1/4$. Chebyshev's inequality gives
$$ \mathbb{P}\bigl(\lvert \hat p - p \rvert \ge \varepsilon\bigr) \le \frac{1}{4 T \varepsilon^2} . $$ {#eq:dp-simulation-error}
For $T = 100\,000$ runs and $\varepsilon = 0.01$ the bound is $0.025$: the estimate misses $p$ by $0.01$ or more in at most one run of the whole simulation in forty. To halve $\varepsilon$ you need four times as many runs. The error of a simulation falls like $1/\sqrt{T}$, which is slow.

The same argument shows that the share of heads in $n$ tosses of a fair coin tends to $1/2$: the probability of a share outside $(1/2 - \varepsilon, 1/2 + \varepsilon)$ is at most $1/(4n\varepsilon^2)$, which tends to 0. This is the weak law of large numbers for coins; P1 proves it for all random variables with a variance.

::: check chk:dp-variance
1. Find the variance of the number of heads in 100 tosses of a fair coin.
2. A random variable $X \ge 0$ has the mean 2. What does Markov's inequality say about $\mathbb{P}(X \ge 10)$?
3. How many runs does @eq:dp-simulation-error need for $\varepsilon = 0.005$ and the bound $0.05$?
:::
