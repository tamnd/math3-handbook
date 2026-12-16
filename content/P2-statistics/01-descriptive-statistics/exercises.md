---
title: Exercises
---

::: exercise exr:desc-apples {level=1}
Lan weighs eight apples from one tree, in grams: 152, 160, 148, 171, 155, 163, 149, 158. Find the mean, the median, the sample variance $s^2$, the sample standard deviation $s$, the quartiles by the rule of S13, and the interquartile range.
:::

::: exercise exr:desc-sleep-box {level=1}
Draw the box plot of the sleep data of @ex:desc-sleep-data. Give the five-number summary, the two fences and the ends of the whiskers. Then draw the box plot of the first column of @ex:desc-sleep-pairs, and compare the two.
:::

::: exercise exr:desc-horse-ecdf {level=1}
For the horse kick data of @ex:desc-horse-kicks, find $F_{200}(0)$, $F_{200}(1.5)$ and $F_{200}(3)$. Find the sample quantiles of order $0.5$, $0.9$ and $0.99$.
:::

::: exercise exr:desc-median-pairs {level=2}
This exercise gives a second proof of @prop:desc-median-minimizes.

1. Show that $\lvert a - c \rvert + \lvert b - c \rvert \ge b - a$ for $a \le b$, with equality if and only if $a \le c \le b$.
2. Pair $x_{(1)}$ with $x_{(n)}$, $x_{(2)}$ with $x_{(n-1)}$, and so on. Use part 1 for each pair to find the least value of $\sum_i \lvert x_i - c \rvert$ and the set of points where it is reached.
:::

::: exercise exr:desc-maximum {level=2}
Let $X_1, \ldots, X_n$ be i.i.d. waiting times with the rate 1, so $F(x) = 1 - e^{-x}$ for $x \ge 0$.

1. Find the distribution function of $X_{(n)}$ and its median for $n = 5$.
2. Show that the minimum $X_{(1)}$ is a waiting time with the rate $n$.
3. Show that $\mathbb{P}(X_{(n)} - \ln n \le x) \to \exp(-e^{-x})$ for every real $x$ as $n \to \infty$.
:::

::: exercise exr:desc-ecdf-covariance {level=2}
Let $X_1, \ldots, X_n$ be an i.i.d. sample from $F$, and let $x \le y$.

1. Show that $\operatorname{Cov}(F_n(x), F_n(y)) = \frac{F(x) (1 - F(y))}{n}$.
2. Find the correlation of $F_n(x)$ and $F_n(y)$ when $F(x) = 0.2$ and $F(y) = 0.8$.
3. Explain in words why the errors of $F_n$ at two close points are strongly correlated.
:::

::: exercise exr:desc-variance-of-s2 {level=2}
Let $X_1, \ldots, X_n$ be an i.i.d. sample with the mean $\mu$, the variance $\sigma^2$ and the fourth central moment $\mu_4 = \mathbb{E}[(X - \mu)^4] < \infty$. Take $\mu = 0$, which changes nothing.

1. Write $(n - 1) S_n^2 = \sum_i X_i^2 - n \overline{X}_n^2$, and show that $\mathbb{E}[(\sum_i X_i^2)^2] = n \mu_4 + n(n-1) \sigma^4$.
2. Find $\mathbb{E}[\overline{X}_n^4]$ and $\mathbb{E}[\overline{X}_n^2 \sum_i X_i^2]$ in the same way.
3. Deduce that $\operatorname{Var}(S_n^2) = \frac1n \bigl( \mu_4 - \frac{n-3}{n-1} \sigma^4 \bigr)$, and that $\operatorname{Var}(S_n^2) = \frac{2\sigma^4}{n - 1}$ for a normal sample.
:::

::: exercise exr:desc-reaction-times {level=2}
Tom measures his reaction time ten times, in milliseconds: 212, 198, 225, 240, 205, 219, 2000, 231, 208, 222. On one trial he looked away.

1. Find the mean, the median and the trimmed means at $\alpha = 0.1$ and $\alpha = 0.2$.
2. Find $s$ and $1.4826 \cdot \operatorname{MAD}$.
3. Remove the value 2000 and find the same summaries for the nine other values. Which summaries changed the least?
:::

::: exercise exr:desc-kde-moments {level=2}
Let $\hat{f}_h$ be the kernel estimate of data $x_1, \ldots, x_n$ with the normal kernel.

1. Show that $\hat{f}_h$ is the density of $X^* + hZ$, where $X^*$ is a value picked at random from the data, $Z$ is standard normal, and $X^*$ and $Z$ are independent.
2. Deduce that the law with the density $\hat{f}_h$ has the mean $\bar{x}$ and the variance $\hat{\sigma}_n^2 + h^2$.
:::

::: exercise exr:desc-welford-run {level=2 compute=true}
This exercise uses the package `examples/P2/describe`.

1. Draw $10^5$ values $10^9 + Z$ with $Z$ standard normal and a fixed seed. Compute the variance with `OnePass`, with `TwoPass` and with `Welford`. As a reference, subtract $10^9$ from each value and use `TwoPass`.
2. The float64 numbers near $10^{23}$ are $2^{24}$ apart. Use this to explain the size of the error of `OnePass`.
3. Subtract the first value $x_1$ from every value before `OnePass`. Explain why the variance does not change in exact arithmetic, and check that the error disappears.
:::

::: exercise exr:desc-gc-continuous {level=3}
Let $F$ be continuous.

1. Show that the points $t_j = F^{-1}(\frac{j}{k})$ satisfy $F(t_j) = \frac{j}{k}$, and write the proof of @thm:desc-glivenko-cantelli with $F_n(t_j)$ only.
2. Let $F$ be continuous and strictly increasing at $q = F^{-1}(p)$, so that $F(q - \delta) < p < F(q + \delta)$ for every $\delta > 0$. Use the theorem to show that the sample quantile of order $p$ converges to $q$ almost surely.
:::

::: exercise exr:desc-kde-consistent {level=3}
Let $f$ be a bounded continuous density, and let $K$ be the normal kernel.

1. Use @prop:desc-kde-density and dominated convergence to show that $\mathbb{E}[\hat{f}_h(x)] \to f(x)$ as $h \to 0$.
2. Show that $\operatorname{Var}(\hat{f}_h(x)) \le \frac{\sup f}{nh} \int K^2$.
3. Deduce that $\hat{f}_{h_n}(x) \to f(x)$ in probability when $h_n \to 0$ and $n h_n \to \infty$.
:::

::: exercise exr:desc-breakdown {level=3}
The breakdown point of a summary is the smallest share of the $n$ values that, when changed, can move the summary as far as we like. Find it, as a function of $n$, for the mean, the median, the trimmed mean at the level $\alpha$, the sample standard deviation, the interquartile range of S13 and the MAD. Which measures of spread can be made 0 by changing about half of the values?
:::

::: exercise exr:desc-dkw-hundred {level=3}
Let $n = 100$.

1. Find the half width of the DKW band at $\alpha = 0.05$.
2. Chebyshev's inequality and @prop:desc-ecdf-moments give a half width $\varepsilon$ for one fixed point $x$ with $\mathbb{P}(\lvert F_n(x) - F(x) \rvert > \varepsilon) \le 0.05$. Find it, and compare.
3. Find the half width of the band for the ten sleep differences. Is the band of any use for $n = 10$?
:::

::: exercise exr:desc-glivenko-free {level=4 source=glivenko1933}
Glivenko proved @thm:desc-glivenko-cantelli for a continuous $F$ in 1933. This exercise follows a route through the uniform law. Let $G_n$ be the empirical distribution function of $n$ i.i.d. uniform values on $(0, 1)$.

1. Use the grid $u_j = \frac{j}{k}$ and the monotonicity of $G_n$ to show that $\sup_u \lvert G_n(u) - u \rvert \le \max_j \lvert G_n(u_j) - u_j \rvert + \frac1k$.
2. Deduce that $\sup_u \lvert G_n(u) - u \rvert \to 0$ almost surely.
3. Let $F$ be continuous and $U_i = F(X_i)$. Show that the $U_i$ are i.i.d. uniform, and that $F_n(x) = G_n(F(x))$ for every $x$ outside an event of probability 0, where $G_n$ now belongs to the $U_i$. Conclude that $D_n \to 0$ almost surely.
:::

::: exercise exr:desc-cantelli-any {level=4 source=cantelli1933}
Cantelli extended the theorem to every $F$ in the same year. Here is a short route through the uniform case. Let $U_1, U_2, \ldots$ be i.i.d. uniform on $(0, 1)$, and let $X_i = F^{-1}(U_i)$ with any distribution function $F$.

1. Show that $X_1, X_2, \ldots$ is i.i.d. from $F$, and that $\{X_i \le x\} = \{U_i \le F(x)\}$.
2. Deduce $F_n(x) = G_n(F(x))$, where $G_n$ is the empirical distribution function of the $U_i$, and $D_n \le \sup_u \lvert G_n(u) - u \rvert$.
3. Conclude that the theorem for the uniform law implies the theorem for every $F$. Why does this prove the theorem for every i.i.d. sample from $F$, and not only for samples made from uniform values?
:::

::: exercise exr:desc-dkw-consequences {level=4 source=massart1990}
Use @thm:desc-dkw with Massart's constant.

1. Show that $\sum_n \mathbb{P}(D_n > \varepsilon) < \infty$ for every $\varepsilon > 0$, and deduce @thm:desc-glivenko-cantelli from the first lemma of Borel and Cantelli, @thm:borel-cantelli-first.
2. Show that $\mathbb{E}[D_n] \le \sqrt{\frac{\pi}{2n}}$.
3. Show that for every $t > 0$, $\mathbb{P}(\sqrt{n} D_n > t) \le 2e^{-2t^2}$, so $\sqrt{n} D_n$ stays bounded in probability.
:::

## Talk about it

- A friend says: "With a large sample the mean and the median agree, so the median is useless." When is this true, and when is it false?
- Why does the box plot mark values beyond the fences, and not values beyond two standard deviations from the mean?
- The Glivenko-Cantelli theorem needs no assumption on $F$. What does it fail to tell a scientist with 30 values?
- A program draws a histogram with 10 bins and another with 50 bins of the same data, and they look different. Which one is right?
- When is a correlation of 0.8 between two variables a reason to think that one causes the other?
