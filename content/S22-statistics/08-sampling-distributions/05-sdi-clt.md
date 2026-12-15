---
title: "The normal shape"
---

Sections 3 and 4 gave the centre and the spread of $\hat{p}$ and $\bar{x}$. To compute chances, we also need the shape. In all our pictures the shape was close to the normal curve of Chapter 4, even for a die. This is no accident.

## From a skewed population to a bell

The population of a die is flat. Many real populations are skewed. Here is an invented example.

::: example ex:sdi-sport (Hours of sport)
In an invented school, the students do 0 to 6 hours of sport a week, in whole hours, with the proportions $0.30, 0.25, 0.15, 0.10, 0.08, 0.07, 0.05$ for 0, 1, ..., 6 hours. The mean is $\mu = 0.25 + 0.30 + 0.30 + 0.32 + 0.35 + 0.30 = 1.82$ hours, and the SD is $\sigma \approx 1.81$ hours. The distribution has its peak at 0 and a long tail to the right.
:::

@fig:sdi-skewed shows the exact sampling distribution of $\bar{x}$ for $n = 1$, 4 and 16. For $n = 4$ the tail to the right is shorter. For $n = 16$ the bars almost follow the normal curve with the centre $\mu$ and the SD $\frac{\sigma}{\sqrt{16}} \approx 0.45$. This is true in general, and it is one of the main results of probability.

::: figure fig:sdi-skewed {fig=s22-sdi-skewed width=1}
The exact sampling distribution of the mean number of hours of sport in the invented school of @ex:sdi-sport. (a) $n = 1$, the population itself. (b) $n = 4$. (c) $n = 16$, with the normal curve of mean 1.82 and SD $\frac{1.81}{4} \approx 0.45$. The dashed line marks $\mu = 1.82$.
:::

::: remark rem:sdi-clt (The central limit theorem)
Take random samples of size $n$ with replacement from a population with the mean $\mu$ and the SD $\sigma > 0$. When $n$ is large, the sampling distribution of $\bar{x}$ is close to the normal distribution with the mean $\mu$ and the SD $\frac{\sigma}{\sqrt{n}}$. In particular, for every $z$, the chance $P\left(\frac{\bar{x} - \mu}{\sigma/\sqrt{n}} \le z\right)$ is close to $\Phi(z)$, and the difference goes to 0 as $n$ grows. This is the **central limit theorem**. We use it without proof, because the proof needs more tools than this book has.
:::

The theorem says nothing about the shape of the population. Heights, incomes, hours of sport and zeros and ones all give sample means with a bell shape, if the sample is large enough. For a sample proportion, the population is a list of zeros and ones, so the theorem applies to $\hat{p}$ with the centre $p$ and the SD $\sqrt{\frac{p(1 - p)}{n}}$.

## Chances from the normal curve

With the central limit theorem, a chance about $\hat{p}$ or $\bar{x}$ becomes an area under the normal curve. We change the statistic to a $z$ score by subtracting its centre and dividing by its standard error.

::: example ex:sdi-poll-tail (A poll of 1000)
In a town, exactly half of the voters support a new park. A poll asks 1000 voters at random. What is the chance that $\hat{p} \ge 0.52$? Here $\operatorname{SE}(\hat{p}) \approx 0.0158$, so 0.52 has the $z$ score $\frac{0.52 - 0.5}{0.0158} \approx 1.265$. The normal curve gives $1 - \Phi(1.265) \approx 0.103$. The exact binomial chance of 520 or more is about 0.109.
:::

So a poll can show 52% support when the true value is 50%, about one time in ten. @fig:sdi-poll shows the bars of the exact distribution and the normal curve. They are hard to tell apart.

::: figure fig:sdi-poll {fig=s22-sdi-poll width=1}
The sampling distribution of $\hat{p}$ for a poll of 1000 voters with $p = 0.5$, with the normal curve. The darker bars are the samples with $\hat{p} \ge 0.52$. Their total chance is about 0.109, and the area under the normal curve to the right of 0.52 is about 0.103.
:::

::: proposition prop:sdi-95 (The 95% rule for a statistic)
If a statistic has a normal sampling distribution with the centre $c$ and the standard error $\operatorname{SE}$, then the chance that it lies between $c - 1.96\operatorname{SE}$ and $c + 1.96\operatorname{SE}$ is 0.95.
:::

::: proof
The statistic $T$ lies in that interval exactly when its $z$ score $\frac{T - c}{\operatorname{SE}}$ lies between $-1.96$ and 1.96. For the normal distribution, this chance is $\Phi(1.96) - \Phi(-1.96) = 0.95$, as in Chapter 4.
:::

For the poll of 1000 voters, $1.96 \operatorname{SE} \approx 0.031$. So in about 95% of all such polls, $\hat{p}$ is within 3.1 percentage points of $p$. The exact binomial chance is about 0.946. This fact is the base of the confidence intervals of Chapter 9.

## When is $n$ large enough?

For the sample proportion, a common rule is that the normal curve is a good approximation when $np \ge 10$ and $n(1 - p) \ge 10$ [@diez2019]. So we expect at least 10 successes and at least 10 failures. For a sample mean, the more skewed the population, the larger $n$ must be. For a symmetric population such as a die, $n = 5$ is often enough, as @fig:sdi-dice shows.

::: pitfall
A rare event needs a large sample. For $p = 0.05$ and $n = 20$, the number $X$ of successes takes the values $0, 1, 2, 3, 4$ with the chances about $0.358, 0.377, 0.189, 0.060, 0.013$. This is far from a bell. The normal curve with the mean 1 and the SD $\sqrt{20 \cdot 0.05 \cdot 0.95} \approx 0.97$ gives a chance of about 0.15 to values below 0, which are impossible. Here $np = 1$, far below 10.
:::

::: check chk:sdi-clt
1. A population has $\mu = 60$ and $\sigma = 12$. For samples of $n = 36$, find the chance that $\bar{x}$ is above 63, with the normal curve. Use $\Phi(1.5) \approx 0.933$.
2. Is the normal curve a good approximation for $\hat{p}$ with $n = 50$ and $p = 0.1$? Use the rule of thumb.
3. For a poll of 1000 voters with $p = 0.5$, between which two values does $\hat{p}$ lie in about 95% of all samples?
:::
