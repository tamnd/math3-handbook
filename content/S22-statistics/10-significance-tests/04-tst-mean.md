---
title: "A test for a mean, and intervals"
---

The same method tests a claim about a population mean. The statistic again counts standard errors between the sample and the claim. At the end of this section we prove that tests and confidence intervals give the same answers.

## The z statistic for a mean

::: definition def:tst-z-mean (The z statistic for a mean)
To test $H_0\colon \mu = \mu_0$ with a random sample of size $n$, the sample mean $\bar{x}$ and the sample SD $s$, use
$$ z = \frac{\bar{x} - \mu_0}{s/\sqrt{n}} . $$
:::

For a large sample, $\frac{s}{\sqrt{n}}$ is close to the standard error $\frac{\sigma}{\sqrt{n}}$ of @thm:sdi-mean, and the central limit theorem makes $z$ close to standard normal under $H_0$. So the p-values of @prop:tst-two-sided hold, with $\mu$ and $\mu_0$ in place of $p$ and $p_0$. The rule of thumb in this book is $n \ge 30$.

::: example ex:tst-bread (The weight of bread)
A bakery sells loaves marked 500 g. An inspector weighs a random sample of 64 loaves and finds $\bar{x} = 498.6$ g and $s = 5.2$ g. Do the loaves weigh 500 g on average? Test $H_0\colon \mu = 500$ against $H_a\colon \mu \neq 500$. The standard error is $\frac{5.2}{8} = 0.65$, and
$$ z = \frac{498.6 - 500}{0.65} \approx -2.15 . $$
The two-sided p-value is $2\bigl(1 - \Phi(2.15)\bigr) \approx 0.031$. The result is significant at 5%: the mean weight is not 500 g. The 95% confidence interval of Chapter 9 is $498.6 \pm 1.96 \cdot 0.65$, from 497.33 to 499.87, and 500 is not in it.
:::

## Tests and intervals

In @ex:tst-bread the test rejected 500, and the interval did not contain 500. This is not luck. The next theorem says that the two methods always agree.

::: theorem thm:tst-duality (Tests and intervals agree)
Take a random sample with the mean $\bar{x}$ and the standard error $\operatorname{SE} = \frac{s}{\sqrt{n}}$. Use the normal curve for p-values, and take $z^{*} = 1.96$ with $\Phi(z^{*}) = 0.975$. Then the two-sided test of $H_0\colon \mu = \mu_0$ is significant at the level 0.05 exactly when $\mu_0$ is outside the interval $\bar{x} \pm 1.96\operatorname{SE}$.
:::

::: proof
By @prop:tst-two-sided, the test is significant exactly when $2\bigl(1 - \Phi(|z|)\bigr) < 0.05$, that is, when $\Phi(|z|) > 0.975$. The function $\Phi$ is increasing, because a larger $z$ adds area. So $\Phi(|z|) > 0.975 = \Phi(1.96)$ holds exactly when $|z| > 1.96$. By the definition of $z$, this is
$$ |\bar{x} - \mu_0| > 1.96\operatorname{SE} . $$
By @prop:cfi-turn with $x = \bar{x}$, $p = \mu_0$ and $m = 1.96\operatorname{SE}$, the opposite statement $|\bar{x} - \mu_0| \le 1.96\operatorname{SE}$ holds exactly when $\mu_0$ is in the interval from $\bar{x} - 1.96\operatorname{SE}$ to $\bar{x} + 1.96\operatorname{SE}$. So the test is significant exactly when $\mu_0$ is outside the interval.
:::

The same proof works for every level: a two-sided test at the level $1 - C$ rejects exactly the values outside the confidence interval with the level $C$. @thm:cfi-cover then says what the 5% means. If $\mu_0$ is the true mean, the interval misses it in 5% of all samples, so the test rejects a true $H_0$ in 5% of all samples.

@fig:tst-duality shows the theorem for the loaves of @ex:tst-bread. The interval lists all values of $\mu$ that the data do not reject at 5%.

::: figure fig:tst-duality {fig=s22-tst-duality width=1}
The 95% interval for the mean weight of the loaves, from 497.33 to 499.87 g, and three claimed means with their two-sided p-values. The claims 497.5 and 499 lie inside the interval and are not rejected. The claim 500 lies outside, and its p-value 0.03 is below 0.05.
:::

So an interval gives more than a test. The test of @ex:tst-bread says only that 500 g is unlikely. The interval also says how far off the bakery is: between about 0.1 g and 2.7 g on average.

::: pitfall
For a proportion the agreement is only close, not exact. The test of Section 3 uses the standard error $\sqrt{p_0(1 - p_0)/n}$, and the interval of Chapter 9 uses $\sqrt{\hat{p}(1 - \hat{p})/n}$. When $\hat{p}$ is near $p_0$ the two are almost equal. For a value $p_0$ near an end of the interval, the test and the interval can disagree.
:::

## Small samples

For a small sample from a normal population, replace the normal curve by the $t$ curve of Chapter 9 (@rem:cfi-t). The statistic is the same, now called $t$, and it has $n - 1$ degrees of freedom. The two-sided test at 5% rejects $\mu_0$ when $|t| > t^{*}$. @thm:tst-duality holds with $t^{*}$ in place of 1.96, by the same proof.

::: example ex:tst-bread-small (Ten loaves)
In @ex:cfi-bread ten loaves gave $\bar{x} = 500.0$ g and $s = 4.83$ g, so $\operatorname{SE} \approx 1.53$. Test $H_0\colon \mu = 503$. Then
$$ t = \frac{500.0 - 503}{1.53} \approx -1.96 . $$
With 9 degrees of freedom $t^{*} = 2.262$, and $|t| < 2.262$, so the test is not significant at 5%. The normal curve would have given $|z| = 1.96$, on the edge of significance. The 95% $t$-interval of Chapter 9 is from 496.5 to 503.5, and it contains 503, as @thm:tst-duality predicts.
:::

::: check chk:tst-mean
1. A random sample of 100 students sleeps $\bar{x} = 6.8$ hours with $s = 1.0$. Test $H_0\colon \mu = 7$ against $H_a\colon \mu \neq 7$.
2. A 95% interval for a mean is from 12.1 to 14.5. Which of the values 12, 13 and 14.6 are rejected by a two-sided test at 5%?
3. Why must the test be two-sided for @thm:tst-duality?
:::
