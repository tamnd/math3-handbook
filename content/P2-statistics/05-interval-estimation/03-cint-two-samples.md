---
title: Two samples
---

Many studies compare two groups: a new treatment and an old one, two machines, two brands. The parameter of interest is a difference of means, $\mu_1 - \mu_2$, or a ratio of variances. The design matters. Two independent samples need one interval, and paired data need another.

::: example ex:cint-batteries (Two brands of battery)
Ana runs rechargeable batteries of two brands in the same camera until they are empty, and records the hours. The values are simulated from normal laws with a fixed seed. Brand A, with $m = 8$ batteries:
$$ 18.4, \; 20.5, \; 16.2, \; 22.8, \; 21.3, \; 19.4, \; 19.4, \; 20.6 . $$
Brand B, with $n = 10$ batteries:
$$ 16.7, \; 16.8, \; 19.7, \; 19.0, \; 17.3, \; 17.2, \; 18.0, \; 15.7, \; 16.3, \; 19.1 . $$
The means are $\bar x = 19.825$ and $\bar y = 17.580$, and the sample variances are $s_1^2 = 3.945$ and $s_2^2 = 1.753$. @fig:cint-two-sample draws the two samples.
:::

::: figure fig:cint-two-sample {fig=p2-cint-two-sample width=1}
Ana's battery hours as dot plots, brand A above and brand B below, with the two means as short vertical bars. Below them, the pooled 95 percent interval $[0.59, 3.90]$ and the Welch interval $[0.46, 4.03]$ for $\mu_1 - \mu_2$, with the estimate 2.245.
:::

## Equal variances

Let $X_1, \ldots, X_m$ be a sample from $\mathcal N(\mu_1, \sigma^2)$ and $Y_1, \ldots, Y_n$ an independent sample from $\mathcal N(\mu_2, \sigma^2)$, with the same $\sigma$. Each sample variance estimates $\sigma^2$, and the **pooled variance** combines them with weights equal to their degrees of freedom:
$$ S_p^2 = \frac{(m - 1) S_1^2 + (n - 1) S_2^2}{m + n - 2} . $$

::: theorem thm:cint-two-sample-t (The two-sample $t$ interval)
Under these assumptions, with $m, n \ge 2$,
$$ \bar X - \bar Y \pm t_{m+n-2, \alpha/2} \, S_p \sqrt{\frac1m + \frac1n} $$
is a confidence interval for $\mu_1 - \mu_2$ with the exact level $1 - \alpha$.
:::

::: proof
The two samples are independent, so $\bar X - \bar Y$ is normal with the mean $\mu_1 - \mu_2$ and the variance $\sigma^2 (\frac1m + \frac1n)$. Let $Z$ be its standardized form. By @thm:sdist-normal-sample, $\frac{(m-1)S_1^2}{\sigma^2} \sim \chi^2(m-1)$ is independent of $\bar X$, and $\frac{(n-1)S_2^2}{\sigma^2} \sim \chi^2(n-1)$ is independent of $\bar Y$. The two samples are independent, so the four variables $\bar X, S_1^2, \bar Y, S_2^2$ are independent. By @prop:sdist-chi-squared-additive, $V = \frac{(m+n-2)S_p^2}{\sigma^2} \sim \chi^2(m + n - 2)$, and $V$ is independent of $Z$. By @def:sdist-t,
$$ \frac{Z}{\sqrt{V/(m+n-2)}} = \frac{\bar X - \bar Y - (\mu_1 - \mu_2)}{S_p \sqrt{\frac1m + \frac1n}} \sim t(m + n - 2) , $$
for every value of the parameters. This is a pivot, decreasing in $\mu_1 - \mu_2$, and @thm:cint-pivot-interval gives the interval.
:::

::: lean thm:cint-two-sample-t
:::

For Ana's data, $s_p^2 = \frac{7 \cdot 3.945 + 9 \cdot 1.753}{16} = 2.712$, so $s_p = 1.647$ and the standard error is $1.647 \sqrt{\frac18 + \frac1{10}} = 0.781$. With $t_{16, 0.025} = 2.120$, the interval is $2.245 \pm 1.656 = [0.59, 3.90]$ hours. Brand A lasts longer, by somewhere between half an hour and four hours.

## Unequal variances

If $\sigma_1 \ne \sigma_2$, the pooled variance mixes two different things, and the exact pivot is lost. This is the problem of Behrens and Fisher, and no simple exact interval exists. The standard approximate answer is Welch's.

::: proposition prop:cint-welch (Welch's interval) {lean="none: the statement says that a law is close to a t law and gives no bound of the error, so it has no exact form"}
Let the two samples be normal with the variances $\sigma_1^2$ and $\sigma_2^2$. Put $W^2 = \frac{S_1^2}{m} + \frac{S_2^2}{n}$ and
$$ \nu = \frac{W^4}{\frac{(S_1^2/m)^2}{m - 1} + \frac{(S_2^2/n)^2}{n - 1}} . $$
The law of $\frac{\bar X - \bar Y - (\mu_1 - \mu_2)}{W}$ is close to $t(\nu)$, and $\bar X - \bar Y \pm t_{\nu, \alpha/2} W$ has a level close to $1 - \alpha$.
:::

We state this without proof. The idea is to match the mean and the variance of $W^2$ with those of a multiple of a $\chi^2(\nu)$ variable; the notes give the sources. The number $\nu$ need not be an integer, and it lies between $\min(m, n) - 1$ and $m + n - 2$. This is the **Welch interval**. For Ana's data $w = 0.818$ and $\nu = 11.7$, so $t_{\nu, 0.025} = 2.185$ and the interval is $[0.46, 4.03]$. It is a little wider than the pooled interval, because brand A has the larger variance and the smaller sample. Many programs use Welch's interval by default. It loses little when the variances are equal, and it is safer when they are not.

## The ratio of two variances

To compare the spreads, use the pivot $\frac{S_1^2 / \sigma_1^2}{S_2^2 / \sigma_2^2}$, which has the law $F(m - 1, n - 1)$ by @def:sdist-f. It gives the interval
$$ \Bigl[ \frac{S_1^2}{S_2^2} \frac{1}{F_{m-1, n-1, \alpha/2}}, \; \frac{S_1^2}{S_2^2} F_{n-1, m-1, \alpha/2} \Bigr] $$
for $\frac{\sigma_1^2}{\sigma_2^2}$, where the right end uses $\frac{1}{F_{m-1,n-1,1-\alpha/2}} = F_{n-1,m-1,\alpha/2}$ (@prop:sdist-t-squared-f). For Ana's data, the ratio $\frac{3.945}{1.753} = 2.25$ and $F_{7,9,0.025} = 4.197$, $F_{9,7,0.025} = 4.823$ give $[0.54, 10.85]$. The interval contains 1, so these small samples cannot tell whether the spreads differ. Like the interval for $\sigma^2$, this interval depends strongly on normality.

## Paired data

In the sleep study each patient took both drugs. The two numbers of a patient are not independent: their correlation is 0.795 (@ex:desc-sleep-pairs). The right model takes the differences $D_i = Y_i - X_i$ as one sample.

::: proposition prop:cint-paired (The paired interval)
Let $(X_1, Y_1), \ldots, (X_n, Y_n)$ be i.i.d. pairs such that the differences $D_i = Y_i - X_i$ have the law $\mathcal N(\delta, \sigma_D^2)$. Then $\bar D \pm t_{n-1,\alpha/2} \frac{S_D}{\sqrt n}$ is a confidence interval for $\delta = \mathbb{E}(Y_1 - X_1)$ with the exact level $1 - \alpha$, where $S_D$ is the sample standard deviation of the differences.
:::

::: proof
The $D_i$ are an i.i.d. normal sample, and @thm:cint-t-interval applies to them.
:::

::: lean prop:cint-paired
:::

For the sleep data, $\bar d = 1.58$, $s_D = 1.230$, and the standard error is 0.389. The 95 percent interval is $1.58 \pm 2.262 \cdot 0.389 = [0.70, 2.46]$ hours, the interval of the opening. @fig:cint-paired shows why pairing helps.

::: figure fig:cint-paired {fig=p2-cint-paired width=1}
The sleep data of Student: for each of the ten patients, a segment from the extra sleep with the first drug (left) to that with the second drug (right). Nine segments rise and one is flat. The levels vary strongly between patients, but the changes are similar.
:::

::: pitfall pit:cint-paired-as-independent (Paired data analysed as two samples)
If we forget the pairing and use @thm:cint-two-sample-t on the two columns of the sleep data, then $s_p^2 = \frac{3.201 + 4.009}{2} = 3.605$, the standard error is $\sqrt{3.605 \cdot \frac{2}{10}} = 0.849$, and with $t_{18, 0.025} = 2.101$ the interval is $[-0.20, 3.36]$. It contains 0, and it is twice as wide as the paired interval. The pooled interval treats the large differences between patients as noise. The pairing removes them, since the variance of a difference is $3.201 + 4.009 - 2 \cdot 2.848 = 1.513$. The independence assumption of @thm:cint-two-sample-t is false here, so its level is wrong too.
:::

::: check chk:cint-two-samples
1. Two independent normal samples of sizes 5 and 7 have the variances 4 and 6. Find $s_p^2$ and the number of degrees of freedom of the pooled interval.
2. For the same variances, compute Welch's $\nu$.
3. Why can the paired interval be shorter than the two-sample interval, although it uses only $n - 1$ degrees of freedom in place of $2n - 2$?
:::
