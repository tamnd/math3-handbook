---
title: "An interval for a mean"
---

The same idea gives an interval for a population mean $\mu$. By Chapter 8, the sample mean $\bar{x}$ has the centre $\mu$ and the standard error $\frac{\sigma}{\sqrt{n}}$, and for large $n$ its sampling distribution is close to normal.

## Large samples

By @prop:cfi-level with $T = \bar{x}$ and $\operatorname{SE} = \frac{\sigma}{\sqrt{n}}$, the interval $\bar{x} \pm z^{*}\frac{\sigma}{\sqrt{n}}$ contains $\mu$ with the chance $C$, when the sampling distribution of $\bar{x}$ is normal. We do not know $\sigma$, so we use the sample SD $s$ in its place.

::: definition def:cfi-mean-interval (The interval for a mean, large samples)
For a random sample of size $n$ with the mean $\bar{x}$ and the sample SD $s$, the confidence interval for $\mu$ at the level $C$ is
$$ \bar{x} - z^{*}\frac{s}{\sqrt{n}} \quad \text{to} \quad \bar{x} + z^{*}\frac{s}{\sqrt{n}} . $$
:::

The level is close to $C$ when the sample is large, because then $s$ is close to $\sigma$ and the central limit theorem applies. A common rule is $n \ge 30$, with a larger $n$ for a skewed population.

::: example ex:cfi-sleep (Hours of sleep)
In @ex:cfi-mean-margin, 64 students had $\bar{x} = 7.1$ hours and $s = 1.2$ hours. The standard error is 0.15 hours. The 95% interval for the mean of all students is $7.1 \pm 0.294$, from 6.81 to 7.39 hours.
:::

::: pitfall
The interval is about the mean $\mu$, not about single students. It does not say that 95% of the students sleep between 6.81 and 7.39 hours. With $s = 1.2$, many students sleep less than 6 hours or more than 8 hours.
:::

## Small samples and Student's $t$

For a small sample, $s$ can be far from $\sigma$. Then the interval with $z^{*}$ is too short, and it contains $\mu$ less often than claimed. In 1908 William Gosset, who wrote as Student, found the correction for samples from a normal population.

::: remark rem:cfi-t (Student's t distribution)
Let $\bar{x}$ and $s$ come from a random sample of size $n$ from a population with a normal distribution and the mean $\mu$. Then $t = \frac{\bar{x} - \mu}{s/\sqrt{n}}$ has a distribution that depends only on $n$. It is the **t distribution** with $n - 1$ **degrees of freedom**. Its curve is a bell centred at 0, lower in the middle than the normal curve and with thicker tails. As $n$ grows, it comes close to the standard normal curve. We use these facts without proof.
:::

@fig:cfi-t compares the $t$ curves with the normal curve. The critical value $t^{*}$ for the level $C$ is the number with the area $C$ under the $t$ curve between $-t^{*}$ and $t^{*}$. The table was computed from the formula of the $t$ curve, by numerical integration and bisection.

::: figure fig:cfi-t {fig=s22-cfi-t width=1}
The $t$ curve with 2 degrees of freedom (solid, in colour), with 9 degrees of freedom (dashed), and the standard normal curve (black). The fewer the degrees of freedom, the thicker the tails.
:::

| Degrees of freedom | 4 | 9 | 19 | 29 | normal |
| --- | --- | --- | --- | --- | --- |
| $t^{*}$ for 90% | 2.132 | 1.833 | 1.729 | 1.699 | 1.645 |
| $t^{*}$ for 95% | 2.776 | 2.262 | 2.093 | 2.045 | 1.960 |
| $t^{*}$ for 99% | 4.604 | 3.250 | 2.861 | 2.756 | 2.576 |

For a small sample from a population that is close to normal, the interval is $\bar{x} \pm t^{*}\frac{s}{\sqrt{n}}$ with $n - 1$ degrees of freedom. For $n = 30$ the value 2.045 is close to 1.960, which is why large samples can use $z^{*}$.

::: example ex:cfi-bread (Ten loaves)
A baker weighs 10 loaves of one day, in grams: 498, 503, 495, 507, 501, 492, 499, 505, 496, 504. These data are invented. The mean is $\bar{x} = 500.0$ g, and the sample SD is $s \approx 4.83$ g. The standard error is $\frac{4.83}{\sqrt{10}} \approx 1.53$ g. With 9 degrees of freedom, $t^{*} = 2.262$, and the 95% interval is $500.0 \pm 3.46$, from 496.5 to 503.5 g. The value $z^{*} = 1.96$ would give the shorter interval $500.0 \pm 2.99$, which claims more than the data show.
:::

::: check chk:cfi-mean
1. A sample of 100 has $\bar{x} = 40$ and $s = 5$. Find the 95% confidence interval for $\mu$.
2. A sample of 5 values from a normal population has $\bar{x} = 12$ and $s = 2$. Find the 95% interval with $t^{*}$.
3. Why is $t^{*}$ larger than $z^{*}$ for the same level?
:::
