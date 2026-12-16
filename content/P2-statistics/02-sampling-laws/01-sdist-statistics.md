---
title: Statistics and their laws
---

Lan weighs 16 bags of rice from a large delivery and computes the mean weight. The number she gets depends on which 16 bags she picked. Another 16 bags would give another mean. Before she weighs, the mean is a random variable, and it has a law. This law tells Lan how far her mean can be from the mean of the whole delivery. This section names these objects and computes the mean and the variance of the two most used summaries.

## Statistics

A sample is a list of random variables $X_1, \ldots, X_n$. In most of this book the $X_i$ are independent and have one law, the law of the population. We say that the sample is i.i.d. (independent and identically distributed). The law has unknown numbers, such as its mean $\mu$ and its variance $\sigma^2$. These numbers are parameters.

::: definition def:sdist-statistic (Statistic)
Let $X_1, \ldots, X_n$ be a sample. A **statistic** is a random variable $T = g(X_1, \ldots, X_n)$, where $g$ is a fixed function from $\mathbb{R}^n$ to $\mathbb{R}^m$ that does not depend on unknown parameters.
:::

A statistic is a number, or a list of numbers, that we can compute once we see the data. The sample mean and the sample variance of Chapter 1 are statistics:
$$ \overline{X} = \frac1n \sum_{i=1}^n X_i , \qquad S^2 = \frac{1}{n - 1} \sum_{i=1}^n (X_i - \overline{X})^2 . $$ {#eq:sdist-mean-variance}
So are the largest value $\max_i X_i$, the median, and the pair $(\overline{X}, S^2)$. When we need the size of the sample, we write $\overline{X}_n$ and $S_n^2$. The function $g$ must be measurable, so that $T$ is a random variable. All the functions in this book are continuous or piecewise continuous, and they are measurable.

::: definition def:sdist-sampling-distribution (Sampling distribution)
The **sampling distribution** of a statistic $T$ is the law of $T$ as a random variable: the probabilities $\mathbb{P}(T \in B)$ for the sets $B$ of values.
:::

The sampling distribution depends on the law of the sample and on $n$. For a fixed law, it tells how $T$ varies from one sample to the next. A sampling distribution is a law like any other, with a distribution function, a mean and a variance. The word "sampling" only reminds us where the randomness comes from.

::: pitfall pit:sdist-statistic-parameter (A statistic cannot contain an unknown parameter)
The quantity $\frac{\overline{X} - \mu}{\sigma / \sqrt n}$ is a random variable, but it is not a statistic when $\mu$ or $\sigma$ is unknown: we cannot compute it from the data. We use such quantities often, because their law is often known when the law of the statistic is not. Chapter 5 calls them pivots. The difference matters: a statistic gives a number, and a pivot gives a statement about a parameter.
:::

## The mean and the variance of the sample mean

The next two results hold for every law with a finite variance. They need no normal law.

::: proposition prop:sdist-mean-of-mean (The mean and the variance of the sample mean)
Let $X_1, \ldots, X_n$ be i.i.d. with the mean $\mu$ and the variance $\sigma^2 < \infty$. Then
$$ \mathbb{E}[\overline{X}] = \mu , \qquad \operatorname{Var}(\overline{X}) = \frac{\sigma^2}{n} . $$
:::

::: proof
The mean is linear, so $\mathbb{E}[\overline{X}] = \frac1n \sum_i \mathbb{E}[X_i] = \frac{n\mu}{n} = \mu$. The $X_i$ are independent, so the variance of their sum is the sum of the variances (@thm:variance-of-sum). With $\operatorname{Var}(cY) = c^2 \operatorname{Var}(Y)$,
$$ \operatorname{Var}(\overline{X}) = \frac{1}{n^2} \sum_{i=1}^n \operatorname{Var}(X_i) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} . $$
:::

P1 met this result as @ex:jd-sample-mean. The standard deviation of $\overline{X}$ is $\frac{\sigma}{\sqrt n}$, the standard error of the mean. To halve the standard error, Lan must weigh four times as many bags.

::: proposition prop:sdist-unbiased-s2 (The sample variance is unbiased)
Let $X_1, \ldots, X_n$ be i.i.d. with the variance $\sigma^2 < \infty$, and let $n \ge 2$. Then $\mathbb{E}[S^2] = \sigma^2$.
:::

::: proof
Let $\mu$ be the mean. Write $X_i - \mu = (X_i - \overline{X}) + (\overline{X} - \mu)$, square, and add over $i$. The cross terms add to $2(\overline{X} - \mu) \sum_i (X_i - \overline{X}) = 0$, because $\sum_i (X_i - \overline{X}) = n\overline{X} - n\overline{X} = 0$. So
$$ \sum_{i=1}^n (X_i - \overline{X})^2 = \sum_{i=1}^n (X_i - \mu)^2 - n (\overline{X} - \mu)^2 . $$ {#eq:sdist-sum-squares}
Take expectations. Each $\mathbb{E}[(X_i - \mu)^2]$ is $\sigma^2$, and $\mathbb{E}[(\overline{X} - \mu)^2] = \operatorname{Var}(\overline{X}) = \frac{\sigma^2}{n}$ by @prop:sdist-mean-of-mean. The right side has the mean $n\sigma^2 - \sigma^2 = (n - 1)\sigma^2$. Divide by $n - 1$.
:::

The proof explains the divisor $n - 1$. The deviations $X_i - \overline{X}$ are measured from the sample mean, which sits in the middle of the data, so they are on average smaller than the deviations from $\mu$. The loss is one variance of $\overline{X}$ for each of the $n$ terms, $n \cdot \frac{\sigma^2}{n} = \sigma^2$ in all. With the divisor $n$, the mean would be $\frac{n - 1}{n} \sigma^2$, a little too small. Chapter 3 calls an estimator with the right mean unbiased.

::: example ex:sdist-two-dice (The exact law of the mean of two dice)
Minh rolls a fair die twice. The mean $\overline{X} = \frac{X_1 + X_2}{2}$ takes the values $1, 1.5, \ldots, 6$. The 36 outcomes are equally likely, and the number of outcomes with the sum $s$ is $6 - |s - 7|$, so
$$ \mathbb{P}\Big(\overline{X} = \frac{s}{2}\Big) = \frac{6 - |s - 7|}{36} , \qquad s = 2, \ldots, 12 . $$
This is the whole sampling distribution: a tent with its top at 3.5. One die has $\mu = 3.5$ and $\sigma^2 = \frac{35}{12}$, so @prop:sdist-mean-of-mean gives $\mathbb{E}[\overline{X}] = 3.5$ and $\operatorname{Var}(\overline{X}) = \frac{35}{24} \approx 1.46$. The sample variance of two numbers is $S^2 = \frac{(X_1 - X_2)^2}{2}$. Its mean is $\frac{35}{12}$, as @prop:sdist-unbiased-s2 says.
:::

## Sampling distributions by simulation

For two dice we could list all the outcomes. For 16 bags of rice we cannot, and the exact sampling distribution is often out of reach. A computer can still show it. As in S22, Chapter 8, we repeat these steps many times: draw a sample of size $n$ from the law, compute the statistic, and record its value. The histogram of the recorded values approximates the density of the sampling distribution, and its quality grows with the number of repetitions by the law of large numbers.

@fig:sdist-mean-histograms shows the result for the mean of exponential samples. A single draw has a skewed law with a long right tail. The mean of 4 draws is less skewed, and the mean of 16 draws is close to a normal curve. The spread shrinks like $\frac{1}{\sqrt n}$, as @prop:sdist-mean-of-mean predicts.

::: figure fig:sdist-mean-histograms {fig=p2-sdist-mean-histograms width=1}
Histograms of $\overline{X}$ for 20000 samples of size $n = 1, 4, 16$ from the exponential law with the mean 1. The curve in each panel is the normal density with the mean 1 and the variance $\frac1n$. The standard deviations of the 20000 means are 1.00, 0.50 and 0.25. The skew of the histograms is 2.0, 1.0 and 0.5, which is $\frac{2}{\sqrt n}$.
:::

Two of these facts hold for every law: the mean of $\overline{X}$ stays at $\mu$ and its standard deviation is $\frac{\sigma}{\sqrt n}$. The shape is different. It tends to a normal shape by the central limit theorem (@thm:clt), but for each fixed $n$ it depends on the law of the sample. For one family of laws the shape is exact for every $n$: if the $X_i$ are normal, so is $\overline{X}$. The rest of the chapter finds the exact laws for normal samples, then returns to large samples of any law in @sec:sdist-large-samples.

::: check chk:sdist-statistics
1. The heights of Ana's class have the unknown mean $\mu$. Which of these are statistics: $\overline{X}$, $\overline{X} - \mu$, $\max_i X_i - \min_i X_i$, $\frac{\overline{X}}{S}$?
2. A law has $\sigma = 12$. How large must $n$ be for the standard error of $\overline{X}$ to be at most 1.5?
3. Tom computes $\frac1n \sum_i (X_i - \overline{X})^2$ for samples of size 5 from a law with $\sigma^2 = 10$. What is the mean of his statistic?
:::
