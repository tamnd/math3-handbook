---
title: Geometric and negative binomial
---

In a board game you may start only after you roll a six. You have rolled six times, and no six has come. Is a six now due? Many players feel so. This section shows that the feeling is wrong in a precise sense: the remaining wait has the same law as the wait from the start. The law of the wait is geometric, and its lack of memory is its defining feature.

## The first success

Run independent trials with the success probability $p$, with $0 < p \le 1$, and let $T$ be the number of the trial with the first success. The event $\{T = n\}$ asks for failures at the trials $1, \ldots, n - 1$ and a success at trial $n$. By independence its probability is $(1 - p)^{n-1} p$. Chapter 2 showed that $T$ is finite with probability 1 (@sec:cp-first-head).

::: definition def:geometric (Geometric distribution)
Let $0 < p \le 1$. A random variable $T$ has the **geometric distribution** with the parameter $p$ if
$$ \mathbb{P}(T = n) = (1 - p)^{n - 1} p , \qquad n = 1, 2, 3, \ldots $$
We write $T \sim \operatorname{Geom}(p)$.
:::

::: lean def:geometric
:::

The probabilities form a geometric sequence with the ratio $1 - p$, hence the name. Their sum is $p / (1 - (1 - p)) = 1$ by the geometric series @eq:ser-geometric. The tail has a simple form too: $T > n$ means that the first $n$ trials all fail, so
$$ \mathbb{P}(T > n) = (1 - p)^n , \qquad n = 0, 1, 2, \ldots $$ {#eq:dl-geometric-tail}

::: proposition prop:dl-geometric-mean-variance (Mean and variance of the geometric law)
If $T \sim \operatorname{Geom}(p)$, then $\mathbb{E}[T] = \dfrac{1}{p}$ and $\operatorname{Var}(T) = \dfrac{1 - p}{p^2}$.
:::

::: proof
Let $q = 1 - p$. By the tail formula (@prop:tail-formula) and @eq:dl-geometric-tail,
$$ \mathbb{E}[T] = \sum_{n \ge 1} \mathbb{P}(T \ge n) = \sum_{n \ge 1} q^{n-1} = \frac{1}{1 - q} = \frac1p . $$
For the variance, differentiate the power series $\sum_{n \ge 0} x^n = (1 - x)^{-1}$ twice on $(-1, 1)$, term by term (@thm:power-series-differentiable): $\sum_{n \ge 2} n(n-1) x^{n-2} = 2 (1 - x)^{-3}$. With $x = q$, this gives
$$ \mathbb{E}[T(T-1)] = \sum_{n \ge 2} n(n-1) q^{n-1} p = pq \cdot \frac{2}{p^3} = \frac{2q}{p^2} . $$
So $\operatorname{Var}(T) = \mathbb{E}[T(T-1)] + \mathbb{E}[T] - \mathbb{E}[T]^2 = \frac{2q}{p^2} + \frac{p}{p^2} - \frac{1}{p^2} = \frac{q}{p^2}$, since $2q + p - 1 = q$. For $p = 1$ both sides of the claim are 1 and 0.
:::

::: lean prop:dl-geometric-mean-variance
:::

A fair die needs 6 rolls on average for the first six, and the standard deviation of the wait is $\sqrt{30} \approx 5.5$ rolls. The spread is large: by @eq:dl-geometric-tail the chance that 12 rolls give no six is $(\frac56)^{12} \approx 0.11$.

## No memory

Now return to the board game. Given that the first $m$ rolls brought no six, what is the chance that the next $n$ rolls bring none either?

::: definition def:memoryless (Memoryless)
A random variable $T$ with values in $\{1, 2, 3, \ldots\}$ is **memoryless** if
$$ \mathbb{P}(T > m + n \mid T > m) = \mathbb{P}(T > n) $$
for all integers $m, n \ge 0$ with $\mathbb{P}(T > m) > 0$.
:::

::: lean def:memoryless
:::

::: theorem thm:geometric-memoryless (The geometric law has no memory)
If $T \sim \operatorname{Geom}(p)$ with $0 < p < 1$, then $T$ is memoryless. Moreover, for $m \ge 0$, the conditional law of $T - m$ given $T > m$ is again $\operatorname{Geom}(p)$.
:::

::: proof
Let $q = 1 - p$. The event $\{T > m + n\}$ is contained in $\{T > m\}$, so by @eq:dl-geometric-tail
$$ \mathbb{P}(T > m + n \mid T > m) = \frac{\mathbb{P}(T > m + n)}{\mathbb{P}(T > m)} = \frac{q^{m+n}}{q^m} = q^n = \mathbb{P}(T > n) . $$
For the second claim, take $k \ge 1$. Then $\mathbb{P}(T - m = k \mid T > m) = \mathbb{P}(T = m + k) / \mathbb{P}(T > m) = q^{m+k-1} p / q^m = q^{k-1} p$.
:::

::: lean thm:geometric-memoryless
:::

So after six rolls with no six, the chance of no six in the next six rolls is $(\frac56)^6 \approx 0.33$, the same as at the start. The die has no memory, and the wait starts afresh after each failure. @fig:dl-geometric shows this as a picture: cut off the first $m$ bars, move the rest $m$ places to the left and stretch them by the factor $1 / \mathbb{P}(T > m)$. The result is the original law. Among the laws on $\{1, 2, 3, \ldots\}$ only the geometric laws have this property (@exr:dl-memoryless-characterization).

::: figure fig:dl-geometric {fig=p1-geometric width=1}
The geometric law with $p = 0.3$. (a) The probabilities $\mathbb{P}(T = n) = 0.7^{n-1} \cdot 0.3$; the bars for $n > 3$ are darker. (b) The darker bars moved 3 places to the left and divided by $\mathbb{P}(T > 3) = 0.343$: they give the law of $T - 3$ given $T > 3$, and they coincide with the bars of panel (a).
:::

A non-example: the lifetime of a car tyre in years. A tyre that has run for five years is worn, and it is more likely to fail in the next year than a new tyre. Its lifetime has a memory. The geometric law and its continuous cousin, the exponential law of Chapter 6, fit waiting times for events that do not age. Examples are a six on a die, a defect from a machine that does not wear out, and the decay of an atom.

## The r-th success

Fix an integer $r \ge 1$, and let $N_r$ be the number of the trial with the $r$-th success. So $N_1 = T$. The event $\{N_r = n\}$, for $n \ge r$, asks for exactly $r - 1$ successes in the first $n - 1$ trials and a success at trial $n$. These two events depend on different trials, so they are independent, and
$$ \mathbb{P}(N_r = n) = \binom{n-1}{r-1} p^{r-1} (1 - p)^{n - r} \cdot p . $$

::: definition def:negative-binomial (Negative binomial distribution)
Let $r \ge 1$ be an integer and $0 < p \le 1$. A random variable $N$ has the **negative binomial distribution** with the parameters $r$ and $p$ if
$$ \mathbb{P}(N = n) = \binom{n - 1}{r - 1} p^r (1 - p)^{n - r} , \qquad n = r, r + 1, r + 2, \ldots $$
We write $N \sim \operatorname{NegBin}(r, p)$.
:::

::: lean def:negative-binomial
:::

Why do these numbers add up to 1? The events $\{N_r = n\}$ for $n \ge r$ are disjoint, and their union is the event that at least $r$ successes happen. The successes $H_1, H_2, \ldots$ are independent with $\sum_n \mathbb{P}(H_n) = \infty$. So by the second lemma of Borel and Cantelli (@thm:borel-cantelli-second) infinitely many successes happen with probability 1, and the union has the probability 1. The name comes from a series: the identity $\sum_{n \ge r} \binom{n-1}{r-1} q^{n-r} = (1 - q)^{-r}$ is the binomial series of @thm:binomial-series with the negative exponent $-r$.

::: proposition prop:dl-negative-binomial-sum (The r-th success is a sum of r waits) {lean="none: this library takes the law Geom(p) of each wait as a hypothesis, and proves only the sum and its mean"}
Let $G_1 = N_1$ and $G_j = N_j - N_{j-1}$ for $j \ge 2$ be the waits between successive successes. Each $G_j$ has the law $\operatorname{Geom}(p)$. So $N_r = G_1 + \cdots + G_r$ and $\mathbb{E}[N_r] = r / p$.
:::

::: proof
Let $j \ge 2$, $m \ge 1$ and $k \ge 1$. The event $\{N_{j-1} = m\}$ depends on the trials $1, \ldots, m$. Given it, $G_j = k$ means failures at the trials $m + 1, \ldots, m + k - 1$ and a success at trial $m + k$, an event that depends on other trials. By independence, $\mathbb{P}(N_{j-1} = m, \, G_j = k) = \mathbb{P}(N_{j-1} = m) \, q^{k-1} p$, with $q = 1 - p$. Sum over $m$; the events $\{N_{j-1} = m\}$ have the total probability 1, so $\mathbb{P}(G_j = k) = q^{k-1} p$. The sum $N_r = G_1 + \cdots + G_r$ telescopes, and linearity with @prop:dl-geometric-mean-variance gives $\mathbb{E}[N_r] = r/p$.
:::

The same argument shows that the waits $G_1, \ldots, G_r$ are independent random variables. Chapter 7 makes this precise, and shows that variances of independent variables add. Then $\operatorname{Var}(N_r) = r (1 - p) / p^2$. @fig:dl-negative-binomial shows the law for three values of $r$. As $r$ grows, the sum of $r$ waits spreads out and takes the shape of a bell, as the binomial law did.

::: figure fig:dl-negative-binomial {fig=p1-negative-binomial width=1}
The negative binomial law $\operatorname{NegBin}(r, 0.4)$ of the trial with the $r$-th success, for (a) $r = 1$, (b) $r = 3$ and (c) $r = 6$. The dashed line marks the mean $r / 0.4$. The law with $r = 1$ is geometric.
:::

::: example ex:dl-third-six (A worked example: the third six)
A fair die is rolled until the third six. The chance that this takes exactly 10 rolls is
$$ \mathbb{P}(N_3 = 10) = \binom{9}{2} \Big(\frac16\Big)^3 \Big(\frac56\Big)^7 = 36 \cdot \frac{5^7}{6^{10}} \approx 0.047 . $$
The mean number of rolls is $3 \cdot 6 = 18$, and the standard deviation is $\sqrt{3 \cdot \frac56 \cdot 36} = \sqrt{90} \approx 9.5$.
:::

::: pitfall pit:dl-geometric-conventions (Two conventions)
Some books count the failures before the first success, $T - 1$, with the values $0, 1, 2, \ldots$ and the probabilities $q^k p$. Its mean is $\frac{q}{p}$, not $\frac1p$. Mathlib's `geometricMeasure` uses this convention. In the same way, the negative binomial law sometimes counts the failures before the $r$-th success. Before you use a formula, check which variable it describes.
:::

::: check chk:dl-geometric
1. A basketball player scores a free throw with the probability 0.8, independently each time. Find the probability that the first miss comes at the fifth throw, and the mean number of throws up to the first miss.
2. Let $T \sim \operatorname{Geom}(p)$. Find $\mathbb{P}(T > 10 \mid T > 4)$ and $\mathbb{P}(T \text{ is even})$.
3. Show that the law $\operatorname{NegBin}(1, p)$ is $\operatorname{Geom}(p)$.
:::
