---
title: Using the normal approximation
---

This section turns the theorem into practical rules. The first rule improves the approximation for integer variables. The second gives error bars from data, with no bounds on the variables. Both are approximations, and the last part of the section shows where they fail.

## The continuity correction

An integer variable $S$ puts its mass on the integers, and the normal curve spreads it over the line. Think of the probability $\mathbb{P}(S = k)$ as the area of a box of width 1 over $[k - \frac12, k + \frac12]$. Then $\mathbb{P}(S \le b)$ is the area of the boxes up to $b + \frac12$, and the normal curve should be cut at $b + \frac12$, not at $b$. The **continuity correction** is this shift of $\frac12$ at each end of an interval of integers. @fig:clt-continuity-correction shows it.

::: proposition prop:normal-approximation-binomial (Normal approximation with the continuity correction)
Let $S_n$ be binomial with the parameters $n$ and $p \in (0, 1)$, and let $q = 1 - p$. For integers $a \le b$ put
$$ N_n(a, b) = \Phi\Big(\frac{b + \frac12 - np}{\sqrt{npq}}\Big) - \Phi\Big(\frac{a - \frac12 - np}{\sqrt{npq}}\Big) . $$
Then $\sup_{a \le b} \big| \mathbb{P}(a \le S_n \le b) - N_n(a, b) \big| \to 0$ as $n \to \infty$.
:::

::: proof
Let $F_n$ be the distribution function of $Z_n = \frac{S_n - np}{\sqrt{npq}}$, and let $h = \frac{1}{\sqrt{npq}}$. With $x_k = (k - np)h$,
$$ \mathbb{P}(a \le S_n \le b) = F_n(x_b) - F_n(x_{a-1}) . $$
By @thm:de-moivre-laplace and Pólya's theorem (@prop:clt-polya), $\varepsilon_n = \sup_x |F_n(x) - \Phi(x)| \to 0$. The two arguments of $\Phi$ in $N_n(a, b)$ are $x_b + \frac h2$ and $x_{a-1} + \frac h2$. The derivative of $\Phi$ is $\varphi \le \frac{1}{\sqrt{2\pi}} < \frac12$, so a shift by $\frac h2$ changes $\Phi$ by less than $\frac h4$. Thus the difference in the statement is at most $2\varepsilon_n + \frac h2$, for all $a \le b$, and this tends to 0.
:::

::: lean prop:normal-approximation-binomial
:::

The proposition proves that the correction does no harm. Its value lies in the size of the error. When $p = \frac12$, the error with the correction is of the order $\frac1n$, while the error without it is of the order $\frac{1}{\sqrt n}$. For other $p$ the correction removes the error of the order $\frac{1}{\sqrt n}$ that comes from the boxes, and it leaves the one that comes from the skew. The same correction applies to each variable with integer values, such as a Poisson count or a sum of dice.

::: figure fig:clt-continuity-correction {fig=p1-continuity-correction width=1}
The continuity correction for $S$ binomial with the parameters 20 and $\frac12$. Each probability $\mathbb{P}(S = k)$ is a box of width 1 centred at $k$; the boxes for $k \le 8$ are filled. The tinted area under the normal curve ends at $8.5$. Exact: $\mathbb{P}(S \le 8) = 0.2517$. Without the correction, $\Phi\big(\frac{8 - 10}{\sqrt5}\big) = 0.1855$; with it, $\Phi\big(\frac{8.5 - 10}{\sqrt5}\big) = 0.2512$.
:::

The earlier examples improve in the same way. For the 10000 tosses of @ex:clt-tosses, the interval $[4949.5, 5050.5]$ gives $\Phi(1.01) - \Phi(-1.01) = 0.6875$, equal to the exact value in four digits. For the 600 dice of @ex:clt-dice-600, the sum has steps of 1, and $\mathbb{P}(S_{600} \ge 2150) \approx 1 - \Phi\big(\frac{2149.5 - 2100}{41.83}\big) = 0.11835$, against the exact $0.11838$.

::: example ex:clt-airline (Overbooking)
An airline sells 320 tickets for a flight with 300 seats. Each passenger comes with the probability $0.9$, independently of the others. What is the probability that more passengers come than there are seats?

The number $S$ of passengers is binomial with the mean 288 and the standard deviation $\sqrt{320 \cdot 0.9 \cdot 0.1} = 5.367$. With the continuity correction,
$$ \mathbb{P}(S \ge 301) \approx 1 - \Phi\Big(\frac{300.5 - 288}{5.367}\Big) = 1 - \Phi(2.329) \approx 0.0099 . $$
The exact value is $0.0068$. The absolute error is small, $0.003$, but the relative error is 45 percent. The binomial law with $p = 0.9$ is skewed to the left, so its right tail is thinner than the normal one. Far in a tail, the normal approximation gives the right order of magnitude, but not the right digits. For a decision about the risk of overbooking, compute the exact binomial sum.
:::

## Confidence intervals

The most important use of the theorem is to give the size of the error of a sample mean. The weak law says that $\overline{X}_n$ is close to $\mu$. The central limit theorem says how close: $\overline{X}_n - \mu$ is approximately normal with the standard deviation $\frac{\sigma}{\sqrt n}$, so
$$ \mathbb{P}\Big(|\overline{X}_n - \mu| \le 1.96 \frac{\sigma}{\sqrt n}\Big) = \mathbb{P}(|Z_n| \le 1.96) \to \Phi(1.96) - \Phi(-1.96) = 0.95 . $$
Usually $\sigma$ is unknown too. Replace it by the sample standard deviation
$$ s_n = \sqrt{\frac{1}{n - 1} \sum_{i=1}^n (X_i - \overline{X}_n)^2} , $$
which converges to $\sigma$ almost surely by the strong law (@exr:clt-sample-sd). The quantity $\frac{s_n}{\sqrt n}$ is the **standard error** of the mean.

::: definition def:confidence-interval (Confidence interval)
Let $\theta$ be an unknown number, and let $L$ and $U$ be random variables, computed from data, with $L \le U$. The interval $[L, U]$ is a **confidence interval** for $\theta$ with the level $1 - \alpha$ when $\mathbb{P}(L \le \theta \le U) \ge 1 - \alpha$. A sequence of intervals $[L_n, U_n]$ has the asymptotic level $1 - \alpha$ when $\mathbb{P}(L_n \le \theta \le U_n) \to 1 - \alpha$.
:::

::: lean def:confidence-interval
:::

For i.i.d. data with a finite variance, the interval
$$ \overline{X}_n \pm 1.96 \, \frac{s_n}{\sqrt n} $$ {#eq:clt-interval}
has the asymptotic level $0.95$. With $\sigma$ in place of $s_n$, this is the computation above. The change from $\sigma$ to $s_n$ is a version of @prop:clt-affine in which the factor $\frac{\sigma}{s_n}$ is random. It is Slutsky's theorem, which Volume P3 proves. For other levels replace $1.96$ by the number $z$ with $\Phi(z) = 1 - \frac\alpha2$, such as $z = 1.645$ for 90 percent and $z = 2.576$ for 99 percent.

The probability is about the procedure, not about one interval. Before the data come, the interval is random, and it contains $\mu$ with the probability $0.95$. After the data come, the interval is fixed, and it contains $\mu$ or it does not. @fig:clt-confidence-interval shows 50 repetitions of the procedure.

::: figure fig:clt-confidence-interval {fig=p1-confidence-interval width=1}
Fifty 95 percent confidence intervals for the mean of a fair die. Each one comes from 50 rolls, by @eq:clt-interval. The vertical line is the true mean $3.5$. Three intervals (runs 21, 28 and 29, in the accent colour) miss it; the expected number is $2.5$.
:::

The Go function `Coverage` of `examples/P1/galton` repeats the procedure many times and counts the intervals that contain $\mu$.

```go file=examples/P1/galton/galton.go region=interval
hits := 0
for r := 0; r < runs; r++ {
    sum, sumsq := 0.0, 0.0
    for i := 0; i < n; i++ {
        x := draw(rng)
        sum += x
        sumsq += x * x
    }
    mean := sum / float64(n)
    s := math.Sqrt((sumsq - float64(n)*mean*mean) / float64(n-1))
    if math.Abs(mean-mu) <= 1.96*s/math.Sqrt(float64(n)) {
        hits++
    }
}
return float64(hits) / float64(runs)
```

The test draws exponential data with the mean 1, a strongly skewed law, and makes 10000 intervals for each $n$. The coverage is $0.813$ for $n = 5$, $0.919$ for $n = 30$ and $0.948$ for $n = 1000$. The level $0.95$ holds only in the limit, and for a skewed law the limit comes slowly.

::: example ex:clt-poll (The poll, a third time)
For the poll of @ex:lln-poll, the sample fraction $\hat p$ has the standard deviation $\sqrt{p(1 - p)/n} \le \frac{1}{2\sqrt n}$. The error is at most 3 percentage points with the probability about 95 percent when $1.96 \cdot \frac{1}{2\sqrt n} \le 0.03$, that is,
$$ n \ge \Big(\frac{1.96}{0.06}\Big)^2 = 1067.1 . $$
So 1068 people are enough, against 2050 from Hoeffding's inequality (@ex:lln-poll-hoeffding) and 5556 from Chebyshev's inequality. This is the size of real polls. The price is that the guarantee is now approximate: it is a limit, not an inequality.
:::

::: example ex:clt-monte-carlo (Error bars for Monte Carlo)
In @alg:monte-carlo for $\pi$, each sample $Y = 4 \cdot \mathbf{1}\{U^2 + V^2 \le 1\}$ has the standard deviation $\sigma = 4\sqrt{\frac\pi4(1 - \frac\pi4)} \approx 1.642$. For an error at most $0.01$ with the probability about 95 percent, we need $1.96 \cdot \frac{1.642}{\sqrt n} \le 0.01$, so $n \approx 103{,}600$. Hoeffding's inequality, which knows only that $Y$ lies in $[0, 4]$, asks for $295{,}111$ points. In practice $\sigma$ is unknown, and the program reports the estimate $\pm 1.96$ standard errors. The last column of the table in @sec:lln-monte-carlo is that standard error.
:::

::: pitfall pit:clt-approximate-coverage (The level is only approximate)
The interval @eq:clt-interval does not contain $\mu$ with the probability $0.95$ for a fixed $n$. For small samples from a skewed law it misses much more often, as the test of `Coverage` shows. For a heavy tail, the sample may contain no large value at all, and then $s_n$ is much smaller than $\sigma$. With an infinite variance the interval has no meaning. Also, the theorem needs independent observations: if the data are positively correlated, the true error is larger than $\frac{s_n}{\sqrt n}$, and the interval is too short.
:::

::: check chk:clt-uses
1. Approximate the probability of at most 40 heads in 100 tosses of a fair coin, with and without the continuity correction.
2. A sample of 400 measurements has the mean $12.3$ and the standard deviation $2.0$. Give a 95 percent confidence interval for the true mean.
3. How many people must a poll ask for an error of at most 1 percentage point with the probability about 95 percent?
:::
