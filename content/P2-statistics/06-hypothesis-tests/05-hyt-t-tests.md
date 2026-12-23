---
title: Tests for normal data
---

The z test needs the standard deviation $\sigma$, which is rarely known. Student's statistic replaces $\sigma$ by $S_n$ and pays with a $t$ law in place of the normal law. Each pivot of Chapter 5 gives a test in the same way: fix the parameter at its value under $H_0$, and the pivot becomes a statistic with a known law.

## One sample

::: proposition prop:hyt-t-test (The one-sample t test)
Let $X_1, \ldots, X_n$ be an [[iid-sample]] from $\mathcal N(\mu, \sigma^2)$ with $n \ge 2$, and let
$$ T = \frac{\sqrt n (\bar X_n - \mu_0)}{S_n} . $$
The test that rejects $H_0 : \mu = \mu_0$ when $|T| > t_{n-1, \alpha/2}$ has the size $\alpha$, for every $\sigma$. So does the test of $H_0 : \mu \le \mu_0$ that rejects when $T > t_{n-1, \alpha}$.
:::

::: proof
Under $\mu = \mu_0$, $T$ has the law $t(n-1)$ for every $\sigma$ (@cor:sdist-t-normal-sample), so $P(|T| > t_{n-1, \alpha/2}) = \alpha$. For the one-sided test and $\mu < \mu_0$, write $T = T_0 + \frac{\sqrt n (\mu - \mu_0)}{S_n}$, where $T_0 = \frac{\sqrt n (\bar X_n - \mu)}{S_n}$ has the law $t(n-1)$. The second term is negative, so $P_\mu(T > t_{n-1,\alpha}) \le P(T_0 > t_{n-1,\alpha}) = \alpha$, with equality at $\mu = \mu_0$.
:::

::: lean prop:hyt-t-test
:::

This is the **t test**. Its p-value for the two-sided test is $2 P(t(n-1) \ge |t|)$, for the observed value $t$. The function `OneSampleT` of `examples/P2/hypothesis` returns $t$, the degrees of freedom and this p-value.

::: example ex:hyt-sleep-t (The sleep data)
The ten differences of the sleep data (@ex:desc-sleep-pairs) are
$$ 1.2, \; 2.4, \; 1.3, \; 1.3, \; 0.0, \; 1.0, \; 1.8, \; 0.8, \; 4.6, \; 1.4 , $$
with $\bar d = 1.58$ and $s = 1.230$. A paired design gives one sample of differences, and the t test of $\mu = 0$ applies to it (@prop:cint-paired):
$$ t = \frac{\sqrt{10} \cdot 1.58}{1.230} = 4.062 , $$
with 9 degrees of freedom. The two-sided p-value is $2 P(t(9) \ge 4.062) = 0.0028$, and the one-sided p-value is 0.0014. Both levels 0.05 and 0.01 reject: the second drug adds sleep.
:::

The function `PairedT` takes the two columns, forms the differences and calls `OneSampleT`. It returns $t = 4.0621$ and $p = 0.0028$ on the sleep data.

## Two samples

::: proposition prop:hyt-two-sample (The two-sample t test)
Let $X_1, \ldots, X_m$ and $Y_1, \ldots, Y_n$ be independent samples from $\mathcal N(\mu_1, \sigma^2)$ and $\mathcal N(\mu_2, \sigma^2)$, with $m, n \ge 2$, and let $S_p^2$ be the [[pooled-variance|pooled variance]]. Under $H_0 : \mu_1 = \mu_2$, the statistic
$$ T = \frac{\bar X - \bar Y}{S_p \sqrt{\frac1m + \frac1n}} $$
has the law $t(m+n-2)$. The test that rejects when $|T| > t_{m+n-2, \alpha/2}$ has the size $\alpha$.
:::

::: proof
The proof of @thm:cint-two-sample-t shows that $\frac{\bar X - \bar Y - (\mu_1 - \mu_2)}{S_p \sqrt{1/m + 1/n}}$ has the law $t(m+n-2)$ for all $\mu_1$, $\mu_2$ and $\sigma$. Under $H_0$ the term $\mu_1 - \mu_2$ is 0.
:::

::: lean prop:hyt-two-sample
:::

This is the **two-sample t test**. For Ana's batteries (@ex:cint-batteries), the means are 19.825 and 17.580 hours, and $s_p^2 = \frac{7 \cdot 3.945 + 9 \cdot 1.753}{16} = 2.712$. So
$$ t = \frac{2.245}{\sqrt{2.712 \cdot (\frac18 + \frac1{10})}} = 2.874 , $$
with 16 degrees of freedom and the p-value 0.0110. Brand A lasts longer, at the level 0.05.

The pooled test assumes equal variances. **Welch's test** drops the assumption and uses the statistic
$$ T_W = \frac{\bar X - \bar Y}{\sqrt{\frac{S_1^2}{m} + \frac{S_2^2}{n}}} , $$
with the approximate law $t_\nu$ of @prop:cint-welch under $H_0$. For the batteries, $t_W = 2.746$ and $\nu = 11.71$, so the p-value is 0.0181. It is larger than the pooled p-value, because Welch's test uses fewer degrees of freedom and a larger standard error here. The functions `TwoSampleT` and `Welch` compute both tests.

## Two variances

To compare $\sigma_1^2$ and $\sigma_2^2$, use $F = \frac{S_1^2}{S_2^2}$. Under $H_0 : \sigma_1 = \sigma_2$, it has the law $F_{m-1, n-1}$ (@def:sdist-f), since $\frac{(m-1) S_1^2}{\sigma^2}$ and $\frac{(n-1) S_2^2}{\sigma^2}$ are independent chi-squared variables (@thm:sdist-normal-sample). The two-sided F test rejects when $F > F_{m-1,n-1,\alpha/2}$ or $F < F_{m-1,n-1,1-\alpha/2}$. For the batteries, $F = \frac{3.945}{1.753} = 2.251$ with $(7, 9)$ degrees of freedom. The limits are 0.207 and 4.197, and the two-sided p-value is 0.256: the data do not show a difference of variances.

That does not prove the variances equal (@pit:hyt-accept), and the F test is sensitive to the normality of the data. Many statisticians use Welch's test from the start.

## The power of the t test

Under $\mu \ne \mu_0$, the statistic $T$ no longer has the $t$ law. Write $d = \frac{\mu - \mu_0}{\sigma}$, $\delta = \sqrt n\, d$ and $k = n - 1$. Then
$$ T = \frac{\sqrt n (\bar X_n - \mu_0) / \sigma}{S_n / \sigma} = \frac{Z + \delta}{\sqrt{V / k}} , $$
with $Z \sim \mathcal N(0, 1)$ and $V = \frac{k S_n^2}{\sigma^2} \sim \chi^2(k)$ independent. The law of $T$ is the noncentral $t$ law with $k$ degrees of freedom and the noncentrality $\delta$. The power of the two-sided test depends on $\mu$, $\sigma$ and $n$ only through $d$ and $n$. Given $V = v$, it is $P(|Z + \delta| > c \sqrt{v / k})$ with $c = t_{k, \alpha/2}$, and the power is the mean of this over the law of $V$. The function `TPower` of `examples/P2/hypothesis` computes the integral by Simpson's rule.

The function `TPowerSim` checks it by simulation, and with 20,000 runs and a fixed seed the two agree within 0.01. The table and @fig:hyt-t-power give the power at $\alpha = 0.05$.

| $n$ | $d = 0.5$ | $d = 1$ |
|---|---|---|
| 5 | 0.141 | 0.401 |
| 10 | 0.293 | 0.803 |
| 20 | 0.565 | 0.989 |
| 40 | 0.869 | 1.000 |

::: figure fig:hyt-t-power {fig=p2-hyt-t-power width=1}
The power of the two-sided t test of size 0.05 against the effect size $d$, for $n = 5$, 10, 20 and 40, from the noncentral $t$ law. The dashed line marks the power 0.8, which $n = 10$ reaches near $d = 1$ and $n = 40$ near $d = 0.45$.
:::

For $n = 10$ and $d = 1$, the two-sided z test with known $\sigma$ has the power $\Phi(\sqrt{10} - 1.96) = 0.885$, against 0.803 for the t test. The difference is the price of estimating $\sigma$ from ten values; with forty values it is small. To plan a study, choose the smallest effect that matters and find the $n$ for the power 0.8 or 0.9 (@exr:hyt-t-power-compute).

::: pitfall pit:hyt-one-sided-after (Choosing the side after seeing the data)
A one-sided test at the level 0.05 rejects at $t > t_{k, 0.05}$, a lower bar than the two-sided $t_{k, 0.025}$. If we look at the sign of $\bar x - \mu_0$ first and then test in that direction, we reject when $|T| > t_{k, 0.05}$. The true size is 0.10, twice the stated level. Choose the side before the data are seen, from the question, and say why.
:::

::: check chk:hyt-t-tests
1. Nine bags of rice have the mean mass 996 g and $s = 6$ g. Test $\mu = 1000$ against $\mu \ne 1000$ at the level 0.05, with $t_{8, 0.025} = 2.306$.
2. Why does the paired t test of the sleep data use 9 degrees of freedom, and the pooled test of the two columns 18?
3. Show that the power of the two-sided t test at $d$ equals its power at $-d$.
:::
