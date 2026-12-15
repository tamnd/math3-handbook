---
title: "Mean and variance"
---

The player of the opening question makes 7 baskets on average in 10 throws, as we expect from $10 \cdot 0.7 = 7$. To prove such a rule from the definition of the expected value, we would need the sum $\sum_k k \binom{n}{k} p^k q^{n-k}$. Chapter 11 gives a shorter way. We write the number of successes as a sum of indicator variables.

## The number of successes as a sum

Let $X$ be the number of successes in $n$ Bernoulli trials. For $j = 1, \dots, n$, let $I_j$ be the [[indicator-of-event|indicator variable]] of the event "trial $j$ is a success". At each outcome, $I_1 + I_2 + \dots + I_n$ adds 1 for each success and 0 for each failure. So
$$ X = I_1 + I_2 + \dots + I_n. $$
Each $I_j$ is 1 with the probability $p$ and 0 with the probability $q$. So $E(I_j) = p$, and $\operatorname{Var}(I_j) = p(1 - p)$, as in @sec:rvr-spread.

::: theorem thm:bdi-mean (Mean and variance of the binomial distribution)
If $X$ has the distribution $\operatorname{Bin}(n, p)$, then
$$ E(X) = np, \qquad \operatorname{Var}(X) = np(1 - p), \qquad \sigma = \sqrt{np(1 - p)}. $$
:::

::: proof
By the [[linearity-of-expectation|linearity of expectation]] @thm:rvr-linearity,
$$ E(X) = E(I_1) + \dots + E(I_n) = p + \dots + p = np. $$
The trials are independent, so each two of the indicators are independent random variables. The rule after @thm:rvr-independent then gives
$$ \operatorname{Var}(X) = \operatorname{Var}(I_1) + \dots + \operatorname{Var}(I_n) = np(1 - p). $$
The standard deviation is the square root of the variance.
:::

The proof of the mean needs no independence, but the proof of the variance does. The formulas depend only on $n$ and $p$, so they hold for each random variable with the distribution $\operatorname{Bin}(n, p)$.

::: example ex:bdi-check-four (A check with a table)
For $\operatorname{Bin}(4, \frac{1}{6})$, the table of @ex:bdi-four gives
$$ E(X) = \frac{0 \cdot 625 + 1 \cdot 500 + 2 \cdot 150 + 3 \cdot 20 + 4 \cdot 1}{1296} = \frac{864}{1296} = \frac{2}{3}, $$
and $np = 4 \cdot \frac{1}{6} = \frac{2}{3}$. Also $E(X^2) = \frac{500 + 4 \cdot 150 + 9 \cdot 20 + 16}{1296} = 1$, so @thm:rvr-shortcut gives $\operatorname{Var}(X) = 1 - \frac{4}{9} = \frac{5}{9}$. This agrees with $np(1 - p) = 4 \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{5}{9}$.
:::

::: example ex:bdi-free-mean (The free throws)
For $n = 10$ and $p = 0.7$: $E(X) = 7$, $\operatorname{Var}(X) = 10 \cdot 0.7 \cdot 0.3 = 2.1$, and $\sigma \approx 1.45$. In about 70% of the games she makes 6, 7 or 8 baskets, within one standard deviation of the mean.
:::

::: example ex:bdi-hundred (One hundred tosses)
Toss a fair coin 100 times. The number of heads has the mean 50 and the standard deviation $\sqrt{100 \cdot \frac{1}{2} \cdot \frac{1}{2}} = 5$. A computer sum of the formula gives $P(40 \le X \le 60) \approx 0.965$. So the number of heads is within 2 standard deviations of the mean in about 96 of 100 such series.
:::

## The proportion of successes

The proportion of successes in $n$ trials is $\frac{X}{n}$. By @prop:rvr-linear and @prop:rvr-var-linear with $a = \frac{1}{n}$,
$$ E\left(\frac{X}{n}\right) = \frac{np}{n} = p, \qquad \operatorname{Var}\left(\frac{X}{n}\right) = \frac{np(1 - p)}{n^2} = \frac{p(1 - p)}{n}. $$
So the standard deviation of the proportion is $\sqrt{\frac{p(1 - p)}{n}}$. It becomes smaller as $n$ grows, but slowly: for 4 times as many trials, it becomes half as large. For a fair coin it is 0.05 for 100 tosses and 0.005 for 10 000 tosses.

::: figure fig:bdi-grow {fig=s21-bdi-grow width=0.95}
The distribution of the proportion of heads $\frac{X}{n}$ in $n$ tosses of a fair coin, for $n = 10$, $n = 40$ and $n = 160$. Each bar of the chart for $n$ is at $\frac{k}{n}$ and has the height $n\,P(X = k)$, so that the three charts have the same area. As $n$ grows, the chart becomes narrower about $\frac{1}{2}$ and takes the shape of a bell.
:::

@fig:bdi-grow shows the proportion for three values of $n$. The chart becomes narrow about $p$. This is the reason why a long series of trials can measure $p$. The chart also takes the shape of a bell, the normal curve of S22.

::: pitfall pit:bdi-due (Tails is not due)
After 6 heads in a row, many players think that tails is now more likely, so that the proportion can come back to $\frac{1}{2}$. But the trials are independent, so the next toss is heads with the probability $\frac{1}{2}$, as before. The proportion comes close to $\frac{1}{2}$ in another way. The 6 extra heads stay, but in 1000 later tosses they become a small part of the whole.
:::

::: check chk:bdi-mean
1. Find the mean, the variance and the standard deviation of $\operatorname{Bin}(50, 0.2)$.
2. A random variable with a binomial distribution has the mean 6 and the variance 4.2. Find $n$ and $p$.
3. A die is rolled 180 times. Find the mean and the standard deviation of the number of sixes, and of the proportion of sixes.
4. For which $p$ is the variance $np(1 - p)$ largest, when $n$ is fixed?
:::
