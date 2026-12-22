---
title: Sums of independent variables
---

Roll two fair dice, and let $X$ and $Y$ be the two numbers. The sum $X + Y$ is 7 for the six pairs $(1, 6), (2, 5), \ldots, (6, 1)$, so $\mathbb{P}(X + Y = 7) = \frac{6}{36}$. Now multiply the pgfs of the two dice:
$$ G(s)^2 = \tfrac{1}{36} (s + s^2 + \cdots + s^6)(s + s^2 + \cdots + s^6) . $$
When we expand the product, each pair $(i, j)$ gives one term $s^i s^j = s^{i+j}$. So the coefficient of $s^7$ counts the pairs with the sum 7, and it is $\frac{6}{36}$. Each coefficient of $G(s)^2$ is a probability of the sum. @fig:gf-sum-of-dice shows the bookkeeping, and the laws of the sums of two and three dice that it gives.

::: figure fig:gf-sum-of-dice {fig=p1-sum-of-dice-pgf width=1}
Sums of dice by multiplying pgfs. (a) The 36 products $s^i s^j$ of the expansion of $(s + \cdots + s^6)^2$, with the exponent $i + j$ in each cell. The six cells with the exponent 7 lie on one diagonal, in the accent colour. (b) The coefficients of $G(s)^2$, the law of the sum of two dice. (c) The coefficients of $G(s)^3$, the law of the sum of three dice, with the largest values $\frac{27}{216}$ at 10 and 11.
:::

## The product rule

The dice are an example of a general rule. For independent variables, the pgf of the sum is the product of the pgfs.

::: theorem thm:pgf-sum-independent (The pgf of a sum of independent variables)
Let $X$ and $Y$ be independent random variables with values in $\{0, 1, 2, \ldots\}$. Then
$$ G_{X+Y}(s) = G_X(s) \, G_Y(s) $$
for every $s$ at which both pgfs converge absolutely, and in particular for $|s| \le 1$.
:::

::: proof
Let $p_k = \mathbb{P}(X = k)$ and $r_j = \mathbb{P}(Y = j)$. The event $\{X + Y = n\}$ is the disjoint union of the events $\{X = k, Y = n - k\}$ for $k = 0, \ldots, n$. By independence (@def:independent-random-variables),
$$ \mathbb{P}(X + Y = n) = \sum_{k=0}^{n} p_k \, r_{n-k} . $$
This is the coefficient of $s^n$ in the product of the series $\sum p_k s^k$ and $\sum r_j s^j$. Where both series converge absolutely, their product series converges absolutely to the product of the sums (@prop:ps-product). So $G_X(s) G_Y(s) = \sum_n \mathbb{P}(X + Y = n) s^n = G_{X+Y}(s)$.
:::

::: lean thm:pgf-sum-independent
:::

A second proof is one line. The variables $s^X$ and $s^Y$ are functions of independent variables, so they are independent (@prop:jd-functions-independent). For $|s| \le 1$ they are bounded, and the expectation of a product of independent variables is the product of the expectations (@thm:expectation-product-independent). So $\mathbb{E}[s^{X+Y}] = \mathbb{E}[s^X s^Y] = \mathbb{E}[s^X] \, \mathbb{E}[s^Y]$.

The sum $X_1 + \cdots + X_{n-1}$ is a function of the first $n - 1$ variables, so it is independent of $X_n$ when $X_1, \ldots, X_n$ are independent (Chapter 7). By induction on $n$, the theorem extends to $n$ terms.

::: corollary cor:gf-pgf-sum-many (Many terms)
Let $X_1, \ldots, X_n$ be independent with values in $\{0, 1, 2, \ldots\}$, and let $S = X_1 + \cdots + X_n$. Then $G_S(s) = G_{X_1}(s) \cdots G_{X_n}(s)$ for $|s| \le 1$. If all $X_i$ have the same pgf $G$, then $G_S = G^n$.
:::

::: lean cor:gf-pgf-sum-many
:::

With the uniqueness of pgfs (@prop:gf-pgf-properties, part 3), the product rule identifies the law of a sum. This gives short proofs of facts that took work in Chapter 5.

::: example ex:gf-sum-laws (Example: sums of classic laws)
Let $X$ and $Y$ be independent, and let $q = 1 - p$.

1. If $X \sim \operatorname{Bin}(m, p)$ and $Y \sim \operatorname{Bin}(n, p)$, then $G_{X+Y}(s) = (q + ps)^m (q + ps)^n = (q + ps)^{m+n}$. So $X + Y \sim \operatorname{Bin}(m + n, p)$. With $m = n = 1$ and induction, a sum of $n$ independent $\operatorname{Ber}(p)$ variables is $\operatorname{Bin}(n, p)$.
2. If $X \sim \operatorname{Poisson}(\lambda)$ and $Y \sim \operatorname{Poisson}(\mu)$, then $G_{X+Y}(s) = e^{\lambda(s-1)} e^{\mu(s-1)} = e^{(\lambda + \mu)(s-1)}$. So $X + Y \sim \operatorname{Poisson}(\lambda + \mu)$.
3. Let $T_1, \ldots, T_r$ be independent and $\operatorname{Geom}(p)$. Their sum has the pgf $\big( ps / (1 - qs) \big)^r = p^r s^r (1 - qs)^{-r}$ for $|s| < 1/q$. The binomial series (@thm:binomial-series) gives $(1 - x)^{-r} = \sum_{j \ge 0} \binom{r + j - 1}{j} x^j$ for $|x| < 1$. With $x = qs$ and $n = r + j$, the coefficient of $s^n$ is $\binom{n-1}{r-1} p^r q^{n-r}$ for $n \ge r$. So the sum is $\operatorname{NegBin}(r, p)$, as @prop:dl-negative-binomial-sum showed by counting.
:::

::: example ex:gf-three-dice (Example: three dice)
Find the probability that three fair dice show the sum 10. The pgf of the sum is
$$ G(s)^3 = \frac{1}{216} (s + \cdots + s^6)^3 = \frac{s^3}{216} \Big( \frac{1 - s^6}{1 - s} \Big)^3 = \frac{s^3}{216} (1 - 3s^6 + 3s^{12} - s^{18}) (1 - s)^{-3} . $$
The binomial series gives $(1 - s)^{-3} = \sum_{j \ge 0} \binom{j + 2}{2} s^j$. We need the coefficient of $s^{10}$, so the coefficient of $s^7$ after the factor $s^3$. Only the first two terms of $1 - 3s^6 + \cdots$ contribute: $\binom{9}{2} - 3 \binom{3}{2} = 36 - 9 = 27$. So $\mathbb{P}(\text{sum} = 10) = \frac{27}{216} = \frac18$. A count of the triples by hand gives the same 27, with more effort.
:::

## Sums with a random number of terms

An insect lays $N$ eggs, and each egg hatches with the probability $p$, independently of the other eggs and of $N$. The number $S$ of eggs that hatch is a sum $X_1 + \cdots + X_N$ of $N$ indicators, and $N$ is random. Chapter 8 found the mean of such a sum (@thm:wald-identity). Generating functions give its whole law.

::: proposition prop:gf-random-sum (The pgf of a random sum)
Let $X_1, X_2, \ldots$ be random variables with values in $\{0, 1, 2, \ldots\}$ and one common pgf $G_X$. Let $N$ be a random variable with values in $\{0, 1, 2, \ldots\}$ and the pgf $G_N$, and let $N, X_1, X_2, \ldots$ be independent. Let $S = X_1 + \cdots + X_N$, with $S = 0$ when $N = 0$. Then
$$ G_S(s) = G_N\big( G_X(s) \big) , \qquad |s| \le 1 . $$
:::

::: proof
Let $S_n = X_1 + \cdots + X_n$, with $S_0 = 0$. On the event $\{N = n\}$, $S = S_n$. The variable $S_n$ is a function of $X_1, \ldots, X_n$, so it is independent of $N$. By countable additivity,
$$ \mathbb{P}(S = k) = \sum_{n \ge 0} \mathbb{P}(N = n, \, S_n = k) = \sum_{n \ge 0} \mathbb{P}(N = n) \, \mathbb{P}(S_n = k) . $$
Multiply by $s^k$ and add over $k$. For $|s| \le 1$ the double series converges absolutely, because the absolute values of its terms add up to at most $\sum_{n, k} \mathbb{P}(N = n) \mathbb{P}(S_n = k) = 1$. So we can add over $k$ first:
$$ G_S(s) = \sum_{n \ge 0} \mathbb{P}(N = n) \sum_{k \ge 0} \mathbb{P}(S_n = k) s^k = \sum_{n \ge 0} \mathbb{P}(N = n) \, G_X(s)^n = G_N\big( G_X(s) \big) , $$
by @cor:gf-pgf-sum-many. The last step uses $|G_X(s)| \le 1$, so the series for $G_N$ converges at $G_X(s)$.
:::

::: lean prop:gf-random-sum
:::

::: example ex:gf-eggs (Example: eggs that hatch)
Let $N \sim \operatorname{Poisson}(\lambda)$ and $X_i \sim \operatorname{Ber}(p)$, with $q = 1 - p$. Then
$$ G_S(s) = G_N(q + ps) = e^{\lambda (q + ps - 1)} = e^{\lambda p (s - 1)} . $$
This is the pgf of $\operatorname{Poisson}(\lambda p)$, so $S \sim \operatorname{Poisson}(\lambda p)$. If an insect lays on average 50 eggs and each hatches with the probability 0.1, the number of young is $\operatorname{Poisson}(5)$.
:::

The chain rule gives the mean again. For $0 \le s < 1$, $G_S'(s) = G_N'(G_X(s)) \, G_X'(s)$. As $s \to 1$, $G_X(s) \to 1$ and @prop:gf-pgf-moments gives $\mathbb{E}[S] = \mathbb{E}[N] \, \mathbb{E}[X_1]$, which is Wald's identity for variables with values in $\{0, 1, 2, \ldots\}$.

## A table of pgfs

The table collects the pgfs of the laws of Chapter 5, with the radius $R$ of the series and the mean $G'(1)$. As before, $0 < p < 1$, $q = 1 - p$ and $\lambda > 0$.

| law | $G_X(s)$ | $R$ | $\mathbb{E}[X] = G'(1)$ |
|---|---|---|---|
| $\operatorname{Ber}(p)$ | $q + ps$ | $\infty$ | $p$ |
| $\operatorname{Bin}(n, p)$ | $(q + ps)^n$ | $\infty$ | $np$ |
| $\operatorname{Geom}(p)$ | $\dfrac{ps}{1 - qs}$ | $1/q$ | $1/p$ |
| $\operatorname{NegBin}(r, p)$ | $\Big( \dfrac{ps}{1 - qs} \Big)^r$ | $1/q$ | $r/p$ |
| $\operatorname{Hyp}(N, K, n)$ | $\sum_{k=0}^{n} \binom{K}{k} \binom{N-K}{n-k} s^k / \binom{N}{n}$ | $\infty$ | $nK/N$ |
| $\operatorname{Poisson}(\lambda)$ | $e^{\lambda(s-1)}$ | $\infty$ | $\lambda$ |

The hypergeometric pgf is a polynomial with no shorter closed form. It is not a product of $n$ equal factors, because draws without replacement are not independent.

::: pitfall pit:gf-independence-needed (The product rule needs independence)
Let $X \sim \operatorname{Ber}(\frac12)$ and $Y = X$. Then $X + Y = 2X$ takes the values 0 and 2, and $G_{X+Y}(s) = \frac12 (1 + s^2)$. The product $G_X(s) G_Y(s) = \frac14 (1 + s)^2$ is the pgf of $\operatorname{Bin}(2, \frac12)$, which is a different law. Before you multiply pgfs, check that the terms are independent.
:::

::: check chk:gf-sums
1. Let $X \sim \operatorname{Bin}(3, \frac12)$ and $Y \sim \operatorname{Bin}(5, \frac12)$ be independent. What is the law of $X + Y$?
2. Let $X \sim \operatorname{Poisson}(1)$ and $Y \sim \operatorname{Poisson}(2)$ be independent. Find $\mathbb{P}(X + Y = 1)$.
3. A box has $N \sim \operatorname{Bin}(10, \frac12)$ letters, and each letter is kept with the probability $\frac13$, independently. Find the pgf and the law of the number of kept letters.
:::
