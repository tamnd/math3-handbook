---
title: The weak law of large numbers
---

A factory fills bags of rice. The weight of a bag is random, with the mean $\mu$ and the standard deviation 4 grams. An inspector weighs 100 bags and computes their mean weight. How far from $\mu$ can this mean be? The mean of 100 weights is again random. Its expectation is $\mu$, and its spread is much smaller than the spread of one bag: errors in different bags cancel in part. This section measures the spread of a mean and proves that it tends to 0.

## The mean of independent copies

Most of this chapter is about a sequence $X_1, X_2, \ldots$ of independent random variables (@def:independent-random-variables) with one distribution. We say that the $X_i$ are i.i.d., short for independent and identically distributed. Think of $X_i$ as the result of trial number $i$ of one experiment, repeated under the same conditions. We write
$$ S_n = X_1 + X_2 + \cdots + X_n , \qquad \overline{X}_n = \frac{S_n}{n} . $$
The **sample mean** $\overline{X}_n$ is the mean of the first $n$ results. If $\mathbb{E}[X_1^2] < \infty$, let $\mu = \mathbb{E}[X_1]$ and $\sigma^2 = \operatorname{Var}(X_1)$. By linearity (@thm:linearity-expectation), $\mathbb{E}[S_n] = n\mu$. Variances of independent variables add (@thm:variance-of-sum), so $\operatorname{Var}(S_n) = n\sigma^2$. Then the rules for the variance (@prop:variance-formula) give
$$ \mathbb{E}[\overline{X}_n] = \mu , \qquad \operatorname{Var}(\overline{X}_n) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} . $$
The standard deviation of the sample mean is $\frac{\sigma}{\sqrt n}$. For the bags of rice, the mean of 100 weights has the standard deviation $\frac{4}{10} = 0.4$ grams.

## The theorem

::: theorem thm:weak-law (The weak law of large numbers)
Let $X_1, X_2, \ldots$ be i.i.d. random variables with $\mathbb{E}[X_1^2] < \infty$, the mean $\mu$ and the variance $\sigma^2$. Then for each $\varepsilon > 0$ and each $n \ge 1$,
$$ \mathbb{P}\big(|\overline{X}_n - \mu| \ge \varepsilon\big) \le \frac{\sigma^2}{n \varepsilon^2} . $$
In particular $\overline{X}_n \xrightarrow{\mathbb{P}} \mu$.
:::

::: proof
Apply Chebyshev's inequality (@thm:chebyshev-inequality) to $\overline{X}_n$, which has the mean $\mu$ and the variance $\frac{\sigma^2}{n}$. The bound tends to 0 as $n \to \infty$.
:::

::: lean thm:weak-law
:::

The proof used only two facts: each $X_i$ has the mean $\mu$, and $\operatorname{Var}(S_n) \le n\sigma^2$. So the same proof works when the $X_i$ are only pairwise uncorrelated, with the same mean and variances at most $\sigma^2$ (@exr:lln-uncorrelated). Aleksandr Khinchin showed in 1929 that for i.i.d. variables the weak law needs only a finite mean, with no variance [@khinchin1929]. The proof cuts each $X_i$ at a level that grows with $n$, and it is in @exr:lln-truncation.

For Bernoulli trials the theorem is Bernoulli's theorem of 1713. Let $X_i$ be 1 when trial $i$ is a success and 0 otherwise, with $\mathbb{P}(X_i = 1) = p$. Then $\overline{X}_n$ is the fraction of successes, $\mu = p$ and $\sigma^2 = p(1 - p) \le \frac14$. So
$$ \mathbb{P}\big(|\overline{X}_n - p| \ge \varepsilon\big) \le \frac{p(1-p)}{n\varepsilon^2} \le \frac{1}{4n\varepsilon^2} . $$
The fraction of successes is close to $p$ with a high probability. @fig:lln-many-paths shows 40 runs of $n$ tosses of a fair coin. Most paths stay inside the funnel that the bound gives, and the funnel narrows like $\frac{1}{\sqrt n}$.

::: figure fig:lln-many-paths {fig=p1-many-paths width=1}
Forty runs of the fraction of heads of a fair coin, for $n$ up to 2000. The grey curves are $\frac12 \pm \frac{1}{2\sqrt{0.1\, n}}$: by the weak law, for each $n$ the fraction lies outside them with a probability at most 0.1. The paths spread less as $n$ grows, at the rate $\frac{1}{\sqrt n}$.
:::

## Sample sizes

The bound of @thm:weak-law answers the question "how many trials do I need?". Fix an error $\varepsilon$ and a risk $\delta$. If $\frac{\sigma^2}{n\varepsilon^2} \le \delta$, then $\overline{X}_n$ is within $\varepsilon$ of $\mu$ with a probability at least $1 - \delta$. So $n \ge \frac{\sigma^2}{\delta \varepsilon^2}$ trials are enough.

::: example ex:lln-poll (A worked example: a poll)
A poll asks $n$ people, chosen at random, whether they support a plan. The fraction $p$ of supporters in the population is unknown. How large must $n$ be for the fraction in the sample to be within 3 percentage points of $p$ with a probability at least 95 percent?

Each answer is a Bernoulli trial with the success probability $p$. We do not know $p$, but $p(1-p) \le \frac14$ for each $p$. With $\varepsilon = 0.03$ and $\delta = 0.05$ the bound asks for
$$ n \ge \frac{1}{4 \cdot 0.03^2 \cdot 0.05} = 5555.6 , $$
so 5556 people are enough. Real polls ask about 1000 to 2000 people. Chebyshev's inequality is weak, and @sec:lln-exponential-bounds and Chapter 11 give better sample sizes for the same guarantee.
:::

::: example ex:lln-dice (The mean of 600 dice)
A fair die has the mean $\frac72$ and the variance $\frac{35}{12}$. Roll it 600 times. The weak law with $\varepsilon = \frac12$ gives
$$ \mathbb{P}\big(|\overline{X}_{600} - 3.5| \ge 0.5\big) \le \frac{35/12}{600 \cdot 0.25} \approx 0.019 . $$
So the mean of the rolls lies in $(3, 4)$ with a probability at least $0.98$.
:::

## What the law does not say

The weak law needs a mean. The Cauchy law of Chapter 4 has none, and the mean of $n$ independent standard Cauchy variables has again the standard Cauchy law (@sec:exp-densities). So it lies outside $[-1, 1]$ with the probability $\frac12$ for each $n$, and it does not settle at any value (@fig:exp-cauchy).

The weak law also needs independence, or at least little correlation. Let $X_1$ be 0 or 1 with the probability $\frac12$ each, and let $X_n = X_1$ for each $n$. Each $X_n$ has the mean $\frac12$, but $\overline{X}_n = X_1$ is 0 or 1. Copies of one result are not new information.

::: pitfall pit:lln-no-compensation (The coin does not compensate)
After ten heads in a row, a tail is not "due". The tosses are independent, so the next toss is a head with the probability $\frac12$, whatever came before. The law of large numbers does not say that the number of heads $S_n$ comes back to $\frac{n}{2}$. In fact $S_n - \frac{n}{2}$ has the standard deviation $\frac{\sqrt n}{2}$, which grows. The fraction $\frac{S_n}{n}$ settles because the early excess is divided by a growing $n$, not because it is corrected. Ten extra heads change the fraction after a million tosses by $10^{-5}$.
:::

::: check chk:lln-weak-law
1. The weights of bags have the standard deviation 4 grams. How many bags must the inspector weigh so that the mean weight is within 1 gram of $\mu$ with a probability at least 0.99, by @thm:weak-law?
2. Does the weak law hold for i.i.d. Poisson variables? For i.i.d. Cauchy variables?
3. A roulette wheel showed red 8 times in a row. A player says: "black is more probable now, by the law of large numbers." What is wrong?
:::
