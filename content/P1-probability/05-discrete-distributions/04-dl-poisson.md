---
title: Poisson
---

A page of a book has about 2000 characters. Suppose that the typesetter gets each character wrong with the probability 0.001, independently of the others. The number of errors on the page then has the law $\operatorname{Bin}(2000, 0.001)$. To compute $\binom{2000}{k} 0.001^k \, 0.999^{2000-k}$ by hand is hard work. But the answer depends almost only on the mean $2000 \cdot 0.001 = 2$, and a simpler formula gives it. This section finds that formula.

## The Poisson distribution

::: definition def:poisson (Poisson distribution)
Let $\lambda > 0$. A random variable $X$ with values in $\{0, 1, 2, \ldots\}$ has the **Poisson distribution** with the parameter $\lambda$ if
$$ \mathbb{P}(X = k) = e^{-\lambda} \frac{\lambda^k}{k!} , \qquad k = 0, 1, 2, \ldots $$
We write $X \sim \operatorname{Poisson}(\lambda)$.
:::

::: lean def:poisson
:::

The numbers are positive, and they add up to $e^{-\lambda} e^{\lambda} = 1$ by the exponential series. So the definition gives a probability mass function. Siméon Denis Poisson found the law in 1837, as a limit of the binomial law [@poisson1837].

::: theorem thm:poisson-mean-variance (Mean and variance of the Poisson law)
Let $X \sim \operatorname{Poisson}(\lambda)$. Then $\mathbb{E}[X] = \lambda$ and $\operatorname{Var}(X) = \lambda$.
:::

::: proof
The term $k = 0$ of the sum for the mean is 0. For $k \ge 1$, $k / k! = 1 / (k-1)!$. So
$$ \mathbb{E}[X] = \sum_{k=1}^{\infty} k \, e^{-\lambda} \frac{\lambda^k}{k!} = \lambda \sum_{k=1}^{\infty} e^{-\lambda} \frac{\lambda^{k-1}}{(k-1)!} = \lambda \sum_{j=0}^{\infty} e^{-\lambda} \frac{\lambda^{j}}{j!} = \lambda . $$
In the same way, the terms $k = 0$ and $k = 1$ of $\mathbb{E}[X(X-1)]$ are 0, and $k(k-1)/k! = 1/(k-2)!$ for $k \ge 2$. So $\mathbb{E}[X(X-1)] = \lambda^2$ by @thm:lotus. Then $\mathbb{E}[X^2] = \lambda^2 + \lambda$, and @prop:variance-formula gives $\operatorname{Var}(X) = \lambda^2 + \lambda - \lambda^2 = \lambda$.
:::

::: lean thm:poisson-mean-variance
:::

The mean and the variance are equal. This is a test for count data: if the sample mean and the sample variance are far apart, the Poisson law does not fit. The next section applies the test to the horse kicks.

The shape follows from the ratio of two neighbouring probabilities. With $p(k) = \mathbb{P}(X = k)$,
$$ \frac{p(k)}{p(k - 1)} = \frac{\lambda}{k} , \qquad k \ge 1 . $$
So $p$ increases while $k < \lambda$ and decreases when $k > \lambda$. The mode is the integer part of $\lambda$. If $\lambda$ is an integer, $p(\lambda - 1) = p(\lambda)$ and there are two modes. @fig:dl-poisson-shapes shows three cases.

::: figure fig:dl-poisson-shapes {fig=p1-poisson-shapes width=1}
The Poisson law for three means. (a) $\lambda = 1$: the modes are 0 and 1. (b) $\lambda = 4$: the modes are 3 and 4. (c) $\lambda = 10$: the modes are 9 and 10, and the shape is nearly symmetric. The dashed line marks the mean.
:::

## The law of rare events

The next theorem is the reason why the Poisson law is everywhere. A count of many independent trials, each with a small chance, is close to Poisson.

::: theorem thm:poisson-limit (Poisson limit theorem)
Let $\lambda > 0$, and let $p_n \in [0, 1]$ be numbers with $n p_n \to \lambda$ as $n \to \infty$. Let $X_n \sim \operatorname{Bin}(n, p_n)$. Then for each $k = 0, 1, 2, \ldots$
$$ \lim_{n \to \infty} \mathbb{P}(X_n = k) = e^{-\lambda} \frac{\lambda^k}{k!} . $$
:::

::: proof
Fix $k$, and let $n > k$. Since $p_n \to 0$, we can also take $n$ so large that $p_n \le \frac12$. Write the binomial probability as a product of four factors:
$$ \binom{n}{k} p_n^k (1 - p_n)^{n-k} = \frac{n (n-1) \cdots (n - k + 1)}{n^k} \cdot \frac{(n p_n)^k}{k!} \cdot (1 - p_n)^{n} \cdot (1 - p_n)^{-k} . $$
The first factor is the product of the $k$ ratios $(n - i)/n$, and each tends to 1. The second factor tends to $\lambda^k / k!$. The last factor tends to 1, because $p_n \to 0$ and $k$ is fixed. It remains to show that $(1 - p_n)^n \to e^{-\lambda}$.

The logarithm is concave, so $\log y \le y - 1$ for $y > 0$. With $y = 1 - x$ and with $y = 1/(1 - x)$, this gives, for $0 \le x \le \frac12$,
$$ -x - 2x^2 \le -\frac{x}{1 - x} \le \log(1 - x) \le -x . $$
The left inequality holds because $\frac{x}{1-x} = x + \frac{x^2}{1 - x}$ and $\frac{1}{1-x} \le 2$. Put $x = p_n$ and multiply by $n$:
$$ -n p_n - 2 (n p_n) p_n \le n \log(1 - p_n) \le -n p_n . $$
Both bounds tend to $-\lambda$, since $n p_n \to \lambda$ and $p_n \to 0$. So $n \log(1 - p_n) \to -\lambda$. The exponential function is continuous, so $(1 - p_n)^n = e^{n \log(1 - p_n)} \to e^{-\lambda}$.
:::

::: lean thm:poisson-limit
:::

With $p_n = \lambda / n$, the limit $(1 - \lambda/n)^n \to e^{-\lambda}$ is the limit $(1 + x/n)^n \to e^x$ of the calculus course (@prop:elem-exp-limit). The proof above works for every sequence with $n p_n \to \lambda$. @fig:dl-poisson-limit shows how fast the binomial laws approach the limit.

::: figure fig:dl-poisson-limit {fig=p1-poisson-limit width=1}
The binomial laws $\operatorname{Bin}(n, 2/n)$ approach $\operatorname{Poisson}(2)$. (a) The probabilities for $k = 0, \ldots, 7$: $\operatorname{Poisson}(2)$ (bars) and $\operatorname{Bin}(n, 2/n)$ for $n = 10$ and $n = 50$ (dots). (b) The distance $\frac12 \sum_k |\mathbb{P}(X_n = k) - \mathbb{P}(X = k)|$ against $n$, on logarithmic scales. It falls like $1/n$.
:::

The distance in panel (b) is 0.052 for $n = 10$, 0.0093 for $n = 50$ and 0.0009 for $n = 500$. In 1960 Lucien Le Cam proved a bound that holds for every $n$: the distance is at most $n p_n^2$ [@lecam1960]. We do not prove it here.

::: example ex:dl-typos (Example: errors on a page)
On the page of 2000 characters, the number $X$ of errors is $\operatorname{Bin}(2000, 0.001)$, and $\operatorname{Poisson}(2)$ is a good approximation. The Poisson probabilities for $k = 0, 1, 2, 3, 4, 5$ are
$$ 0.1353, \quad 0.2707, \quad 0.2707, \quad 0.1804, \quad 0.0902, \quad 0.0361 . $$
So a page has no error with the probability about $e^{-2} \approx 0.135$, and the exact binomial value is $0.999^{2000} \approx 0.1352$. The page has at most 2 errors with the probability $e^{-2}(1 + 2 + 2) \approx 0.677$, and at least one error with the probability $1 - e^{-2} \approx 0.865$.
:::

For this example we did not need the exact number of characters or the exact chance of an error. Any page with many characters and a mean of 2 errors gives nearly the same law. This is why the Poisson law fits data when we know only the mean.

::: pitfall pit:dl-poisson-clusters (Rare events that come in groups)
The limit needs independent trials, each with a small chance. Injuries in road accidents do not satisfy this: one crash can injure many people at the same time. The number of crashes on a road in a month can be close to Poisson, but the number of injured people is more spread out. A sample variance well above the sample mean is a sign of such groups.
:::

::: check chk:dl-poisson
1. A help desk gets on average 3 calls per minute, and the number of calls in a minute is $\operatorname{Poisson}(3)$. Find the probability of no call in a minute, and of at least 2 calls.
2. Let $X \sim \operatorname{Poisson}(\lambda)$ with $\mathbb{P}(X = 1) = \mathbb{P}(X = 2)$. Find $\lambda$ and $\operatorname{Var}(X)$.
3. Use the Poisson law to approximate $\mathbb{P}(X \le 1)$ for $X \sim \operatorname{Bin}(1000, 0.003)$.
:::
