---
title: "How large a sample?"
---

Before a poll starts, its makers choose the margin of error that they want, and then the size of the sample. A larger sample costs more, so they want the smallest sample that is large enough. The problem: the margin depends on $p$, which nobody knows yet.

## The largest margin

::: lemma lem:cfi-quarter (A product of two parts)
For every number $p$, $p(1 - p) \le \frac14$, with equality only for $p = \frac12$.
:::

::: proof
Complete the square: $\frac14 - p(1 - p) = p^2 - p + \frac14 = \left(p - \frac12\right)^2$. A square is at least 0, and it is 0 only when $p - \frac12 = 0$.
:::

So for every $p$, $\sqrt{\frac{p(1 - p)}{n}} \le \sqrt{\frac{1}{4n}} = \frac{1}{2\sqrt{n}}$. The margin of error is largest when $p = \frac12$, and a sample that is large enough for $p = \frac12$ is large enough for every $p$.

::: theorem thm:cfi-size (The size of a sample)
Let $z^{*}$ be the critical value for the level $C$, and let $m > 0$. If
$$ n \ge \left(\frac{z^{*}}{2m}\right)^2 , $$
then $z^{*}\sqrt{\frac{p(1 - p)}{n}} \le m$ for every $p$ from 0 to 1. For $p = \frac12$ the condition is also needed.
:::

::: proof
By @lem:cfi-quarter, $z^{*}\sqrt{\frac{p(1 - p)}{n}} \le \frac{z^{*}}{2\sqrt{n}}$. From $n \ge \left(\frac{z^{*}}{2m}\right)^2$ we get $\sqrt{n} \ge \frac{z^{*}}{2m}$, because both sides are positive. So $\frac{z^{*}}{2\sqrt{n}} \le m$. For $p = \frac12$ the margin is exactly $\frac{z^{*}}{2\sqrt{n}}$, and $\frac{z^{*}}{2\sqrt{n}} \le m$ gives back $n \ge \left(\frac{z^{*}}{2m}\right)^2$.
:::

::: example ex:cfi-size-3 (A margin of 3 points)
For 95% and $m = 0.03$, $\left(\frac{1.96}{0.06}\right)^2 \approx 1067.1$. The size must be a whole number at least 1067.1, so a sample of $n = 1068$ is enough. This is why so many polls ask about 1000 people and report "$\pm$ 3 points".
:::

@fig:cfi-size shows the needed size for margins from 1% to 10%. By the square root law of Chapter 8, half the margin needs four times the sample. A margin of 1% needs 9604 people, and a margin of 5% needs only 385.

::: figure fig:cfi-size {fig=s22-cfi-size width=1}
The sample size that a 95% interval needs for the margin of error $m$, for every $p$. It is 9604 for $m = 1\%$, 1068 for $m = 3\%$ and 385 for $m = 5\%$.
:::

::: example ex:cfi-size-99 (A higher level)
For 99% and $m = 0.03$, $\left(\frac{2.576}{0.06}\right)^2 \approx 1843.3$, so $n = 1844$. The higher level costs 776 more people than the 95% interval.
:::

::: pitfall
The formula of @thm:cfi-size does not contain the size of the population. A town of 20000 and a country of 80 million need the same random sample of 1068 for a margin of 3 points. Many people expect the country to need much more.
:::

::: check chk:cfi-size
1. How large must a sample be for a 95% margin of error of at most 2 points?
2. A poll of 2401 people reports $\hat{p} = 0.5$. Find its 95% margin of error.
3. Find $p(1 - p)$ for $p = 0.3$, and check that it is less than $\frac14$.
:::
