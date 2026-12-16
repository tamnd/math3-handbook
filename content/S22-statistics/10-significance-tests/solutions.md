---
title: Solutions
---

## Check yourself

::: answer chk:tst-hypotheses
1. $H_0\colon \mu = 1000$ and $H_a\colon \mu < 1000$, where $\mu$ is the mean life of all bulbs of the factory.
2. $\binom{6}{3} = 20$.
3. Only one set of 3 cups is the right one, so the chance is $\frac{1}{20} = 0.05$.
:::

::: answer chk:tst-pvalue
1. If the null hypothesis were true, a result at least as extreme as the one observed would come up about 2 times in 1000.
2. No. The p-value $\frac{1}{70} \approx 0.014$ is not below 0.01.
3. The p-value is computed on the assumption that $H_0$ is true. It is not a chance of $H_0$ or of $H_a$.
:::

::: answer chk:tst-proportion
1. $\hat{p} = 0.56$ and the standard error under $H_0$ is $\sqrt{0.25/400} = 0.025$, so $z = \frac{0.06}{0.025} = 2.4$.
2. One-sided: $1 - \Phi(2.4) \approx 0.008$. Two-sided: about 0.016.
3. The p-value is a chance computed as if $H_0$ were true. Under $H_0$ the standard error is $\sqrt{p_0(1 - p_0)/n}$.
:::

::: answer chk:tst-mean
1. $\operatorname{SE} = \frac{1.0}{10} = 0.1$ and $z = \frac{6.8 - 7}{0.1} = -2$. The two-sided p-value is $2\bigl(1 - \Phi(2)\bigr) \approx 0.046$, significant at 5%.
2. The values 12 and 14.6 are outside the interval, so they are rejected. The value 13 is inside, so it is not rejected.
3. The interval excludes values on both sides of $\bar{x}$. A one-sided test rejects only on one side, so it matches a one-sided bound, not the interval.
:::

::: answer chk:tst-errors
1. A Type I error: we decide that the medicine works when it has no effect. A Type II error: we decide that it has no effect when it works.
2. The standard error at $p = 0.65$ is $\sqrt{0.65 \cdot 0.35/100} \approx 0.0477$. The power is $1 - \Phi\left(\frac{0.582 - 0.65}{0.0477}\right) = 1 - \Phi(-1.42) \approx 0.92$.
3. Only a larger $n$. A smaller $\alpha$ moves the cut out, and a $p$ closer to 0.5 moves the curve toward the cut; both lower the power.
:::

::: answer chk:tst-important
1. It is significant, since $0.001 < 0.05$. It is not important: 0.3 points of 100 is a tiny difference. The large sample makes a small difference significant.
2. $1 - 0.95^{10} \approx 0.40$.
3. An interval shows the size of the effect and the uncertainty about it. A p-value shows only how strong the evidence against $H_0$ is.
:::

## Exercises

::: solution exr:tst-state
(a) $H_0\colon p = \frac16$, $H_a\colon p > \frac16$, one-sided. (b) $H_0\colon \mu = 165$, $H_a\colon \mu \neq 165$, two-sided. (c) $H_0\colon p = 0.5$, $H_a\colon p < 0.5$, one-sided.
:::

::: solution exr:tst-read-p
(a) True: this is the reading of a p-value. (b) False: the p-value is not a chance of $H_0$. (c) False, since $0.08 > 0.05$. (d) True, since $0.08 < 0.10$.
:::

::: solution exr:tst-z-compute
$\hat{p} = \frac{315}{900} = 0.35$, and the standard error under $H_0$ is $\sqrt{0.4 \cdot 0.6/900} \approx 0.0163$. So $z = \frac{0.35 - 0.40}{0.0163} \approx -3.06$.
:::

::: solution exr:tst-sides-p
One-sided: $1 - \Phi(1.5) \approx 0.067$. Two-sided: about 0.134. Neither is below 0.05.
:::

::: solution exr:tst-level-decide
At 0.05: 0.003 and 0.04. At 0.01: only 0.003.
:::

::: solution exr:tst-errors-name
A Type I error is an alarm when there is no fire. A Type II error is silence during a fire. The Type II error is worse, because it can cost lives, so alarms are made to sound easily.
:::

::: solution exr:tst-tea-six
The counts are $\binom{3}{k}\binom{3}{3 - k}$ = 1, 9, 9, 1 of 20, so the chances are 0.05, 0.45, 0.45 and 0.05. The best result, all 3 found, has the p-value $\frac{1}{20} = 0.05$, which is not below 0.05. So the design can never give a significant result at 5%.
:::

::: solution exr:tst-dice
$\hat{p} = 0.2$, and the standard error under $H_0$ is $\sqrt{\frac16 \cdot \frac56/600} \approx 0.0152$. So $z = \frac{0.2 - 0.1667}{0.0152} \approx 2.19$, and the p-value is $1 - \Phi(2.19) \approx 0.014$. The die shows too many sixes for a fair die, at the level 0.05.
:::

::: solution exr:tst-mean-test
$\operatorname{SE} = \frac{8}{10} = 0.8$ and $z = \frac{52.1 - 50}{0.8} \approx 2.63$. The two-sided p-value is $2\bigl(1 - \Phi(2.63)\bigr) \approx 0.009$. The data reject the claim $\mu = 50$ at 5% and at 1%; the batteries last longer than claimed.
:::

::: solution exr:tst-interval-test
The values 3.0 and 5.0 are outside the interval and are rejected. The values 3.5 and 4.0 are inside and are not rejected.
:::

::: solution exr:tst-restate
Here is one version. If $H_0$ is true, the p-value is how often we see data at least as far from $H_0$ as ours. (a) The p-value assumes that only chance acts; it is not the chance of that assumption. (b) A large p-value shows only that the data fit $H_0$; other values of the parameter can fit too.
:::

::: solution exr:tst-power-200
The standard error under $H_0$ is $\sqrt{0.25/200} \approx 0.0354$, so the cut is $0.5 + 1.645 \cdot 0.0354 \approx 0.558$. At $p = 0.6$ the standard error is $\sqrt{0.24/200} \approx 0.0346$. The power is $1 - \Phi\left(\frac{0.558 - 0.6}{0.0346}\right) = 1 - \Phi(-1.21) \approx 0.89$, as in the figure.
:::

::: solution exr:tst-many-10
$1 - 0.95^{10} \approx 0.40$. With the level 0.005 for each test, $1 - 0.995^{10} \approx 0.049$.
:::

::: solution exr:tst-big-n
For 100 tosses the standard error is 0.05, so $z = 0.2$ and the p-value is about 0.84. For 10 000 tosses the standard error is 0.005, so $z = 2$ and the p-value is about 0.046. The same difference 0.01 is chance in a small sample and significant in a large one, because the standard error shrinks like $\frac{1}{\sqrt{n}}$.
:::

::: solution exr:tst-t-small
$\bar{x} = 498$, and the deviations $0, 4, -1, -3, 0$ give $s = \sqrt{26/4} \approx 2.55$. So $\operatorname{SE} \approx 1.14$ and $t = \frac{498 - 500}{1.14} \approx -1.75$. Since $|t| < 2.776$, the test is not significant at 5%.
:::

::: hint exr:tst-duality-level
Follow the proof of @thm:tst-duality. The test is significant when $2\bigl(1 - \Phi(|z|)\bigr) < 1 - C$, that is, when $\Phi(|z|) > \frac{1 + C}{2} = \Phi(z^{*})$.
:::

::: hint exr:tst-half
For $z > 0$, the two-sided p-value is $2\bigl(1 - \Phi(z)\bigr)$ by @prop:tst-two-sided. For $z < 0$, the one-sided p-value $1 - \Phi(z)$ is more than $\frac12$.
:::

::: hint exr:tst-tea-general
Each of the $\binom{2m}{m}$ sets of $m$ cups has the same chance, and only one is right. Then $\binom{8}{4} = 70$ and $\binom{10}{5} = 252$.
:::

::: hint exr:tst-bonferroni
Let $A_i$ be the event that test $i$ is significant. Show $P(A_1 \text{ or } \cdots \text{ or } A_k) \le P(A_1) + \cdots + P(A_k)$ by induction on $k$.
:::

::: hint exr:tst-power-grow
The test rejects when $\hat{p} > 0.5 + 1.645\sqrt{0.25/n}$. Standardise with the centre 0.6 and the standard error $\sqrt{0.24/n}$. Note that $1.645 \cdot 0.5 = 0.8225$, and that $\Phi(w)$ goes to 0 as $w$ goes to $-\infty$.
:::
