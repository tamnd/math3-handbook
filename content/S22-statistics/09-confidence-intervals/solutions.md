---
title: Solutions
---

## Check yourself

::: answer chk:cfi-estimate
1. $1.96\sqrt{\frac{0.25 \cdot 0.75}{400}} \approx 1.96 \cdot 0.0217 \approx 0.042$, about 4.2 percentage points.
2. It does not cover the bias of the sample: people in the city centre at noon are not a random sample of all people. The margin covers only the chance error of a random sample.
3. $1.96 \cdot \frac{10}{\sqrt{100}} = 1.96$.
:::

::: answer chk:cfi-proportion
1. The margin is $1.96\sqrt{\frac{0.6 \cdot 0.4}{500}} \approx 0.043$, so the interval is from 0.557 to 0.643.
2. $\hat{p}$ is the centre, $\frac{0.42 + 0.48}{2} = 0.45$, and the margin is half the length, 0.03.
3. Yes. The sample has $500 \cdot 0.6 = 300$ successes and 200 failures, both at least 10.
:::

::: answer chk:cfi-meaning
1. Each misses with the chance 0.10, so about $200 \cdot 0.10 = 20$ of them.
2. "I am 95% confident that $p$ is between 0.30 and 0.38." This means that the method gives a correct interval for 95% of all samples. The interval is fixed, so it contains $p$ or it does not.
3. $\operatorname{SE} \approx \sqrt{\frac{0.25}{400}} = 0.025$, and $2.576 \cdot 0.025 \approx 0.064$. The interval is from 0.436 to 0.564.
:::

::: answer chk:cfi-difference
1. The standard error is $\sqrt{\frac{0.30 \cdot 0.70}{400} + \frac{0.20 \cdot 0.80}{400}} \approx 0.0304$, and the margin is $1.96 \cdot 0.0304 \approx 0.060$. The interval is $0.10 \pm 0.060$, from 0.040 to 0.160.
2. No. All values in the interval are positive, so the data show that a larger proportion of girls play an instrument.
3. The variances add, not the standard errors. The standard error is the square root of the sum of the variances, and $\sqrt{a^2 + b^2} < a + b$ for $a, b > 0$.
:::

::: answer chk:cfi-size
1. $\left(\frac{1.96}{0.04}\right)^2 = 2401$, so $n = 2401$.
2. $1.96 \cdot \sqrt{\frac{0.25}{2401}} = \frac{1.96}{2 \cdot 49} = 0.02$, so 2 points.
3. $0.3 \cdot 0.7 = 0.21 < 0.25$.
:::

::: answer chk:cfi-mean
1. $\operatorname{SE} = \frac{5}{10} = 0.5$, and the interval is $40 \pm 0.98$, from 39.02 to 40.98.
2. With 4 degrees of freedom, $t^{*} = 2.776$. The margin is $2.776 \cdot \frac{2}{\sqrt5} \approx 2.48$, so the interval is from 9.52 to 14.48.
3. In a small sample $s$ can be much smaller than $\sigma$. The $t$ curve has thicker tails to allow for this, so its middle area $C$ needs a larger bound.
:::

## Exercises

::: solution exr:cfi-margin
The estimated standard error is $\sqrt{\frac{0.3 \cdot 0.7}{200}} \approx 0.032$. The margin is $1.96 \cdot 0.032 \approx 0.064$. The interval is from 0.236 to 0.364.
:::

::: solution exr:cfi-read
The interval is from 0.37 to 0.45, and $\hat{p} = 0.41$.
:::

::: solution exr:cfi-levels
$\operatorname{SE} = \sqrt{\frac{0.64 \cdot 0.36}{900}} = \frac{0.48}{30} = 0.016$. At 90%: $1.645 \cdot 0.016 \approx 0.026$. At 99%: $2.576 \cdot 0.016 \approx 0.041$.
:::

::: solution exr:cfi-mean-large
$\operatorname{SE} = \frac{15}{15} = 1$ g, so the interval is $1003 \pm 1.96$, from 1001.04 to 1004.96 g.
:::

::: solution exr:cfi-size-4
$\left(\frac{1.96}{0.08}\right)^2 = 600.25$, so $n = 601$.
:::

::: solution exr:cfi-t-small
With 9 degrees of freedom, $t^{*} = 2.262$. The margin is $2.262 \cdot \frac{3}{\sqrt{10}} \approx 2.15$, so the interval is from 17.85 to 22.15.
:::

::: solution exr:cfi-true-false
(a) Wrong. The interval is about the proportion of all voters, and it carries no chance after it is computed. (b) Right. (c) Wrong. The next poll varies around $p$, not around this interval. (d) Wrong. The interval contains values above 0.5, such as 0.51, so it does not show this.
:::

::: solution exr:cfi-90-size
$\left(\frac{1.645}{0.06}\right)^2 \approx 751.7$, so $n = 752$. This is 316 people fewer than for 95%.
:::

::: solution exr:cfi-halve
Half the margin needs four times the sample: 2400 people for 2 points, and 9600 people for 1 point.
:::

::: solution exr:cfi-small-t
With 19 degrees of freedom, $t^{*} = 2.093$, and the margin is $2.093 \cdot \frac{6}{\sqrt{20}} \approx 2.81$: from 49.19 to 54.81 minutes. With $z^{*}$ the margin is about 2.63. Report the $t$ interval: with 20 runners, $s$ is not a sure value of $\sigma$, and the $z$ interval claims too much.
:::

::: solution exr:cfi-mean-size
$\sqrt{n} \ge \frac{1.96 \cdot 12}{2} = 11.76$, so $n \ge 138.3$, and the study must measure 139 adults.
:::

::: solution exr:cfi-count-misses
The samples are independent, so the chance is $0.95^{20} \approx 0.358$. In about 64% of such classes at least one interval misses.
:::

::: solution exr:cfi-bias
The readers who vote chose themselves, so they are not a random sample of any population. The margin of error measures only the chance error of a random sample. The bias of a self-chosen sample can be much larger than 0.8 points, and no formula measures it.
:::

::: solution exr:cfi-unbiased-small
Here $\mu = 3$ and $\sigma^2 = \frac{4 + 0 + 4}{3} = \frac83$. For a sample $(a, b)$ of size 2, $s^2 = \frac{(a - b)^2}{2}$. The samples $(1, 1)$, $(3, 3)$, $(5, 5)$ give 0. The four samples with $a$ and $b$ differing by 2 give 2. The two samples $(1, 5)$ and $(5, 1)$ give 8. The mean is $\frac{4 \cdot 2 + 2 \cdot 8}{9} = \frac{24}{9} = \frac83$.
:::

::: solution exr:cfi-spreadsheet-99
Only the cell CX1 changes: write 2.576 in place of 1.96. About 99% of the intervals should contain 0.4, a little less because the margin uses $\hat{p}$.
:::

::: solution exr:cfi-diff-hospital
The proportions are $\hat{p}_A = \frac{30}{200} = 0.15$ and $\hat{p}_B = \frac{33}{300} = 0.11$. The standard error of the difference is $\sqrt{\frac{0.15 \cdot 0.85}{200} + \frac{0.11 \cdot 0.89}{300}} \approx 0.0310$, and the margin is $1.96 \cdot 0.0310 \approx 0.061$. The interval is $0.04 \pm 0.061$, from $-0.021$ to 0.101. It contains 0, so the data do not show a difference.
:::

::: hint exr:cfi-divisor-n
$v = \frac{n - 1}{n}s^2$, so $E(v) = \frac{n - 1}{n}\sigma^2$, and the bias is $-\frac{\sigma^2}{n}$. It goes to 0 as $n$ grows.
:::

::: hint exr:cfi-quarter-check
$(2p - 1)^2 = 4p^2 - 4p + 1 = 1 - 4p(1 - p)$. Then $\sqrt{\hat{p}(1 - \hat{p})} \le \frac12$, and $1.96 \cdot \frac12 = 0.98$.
:::

::: hint exr:cfi-length
The interval goes from $\hat{p} - m$ to $\hat{p} + m$, so its length is $2m$. Then use $\sqrt{4n} = 2\sqrt{n}$.
:::

::: hint exr:cfi-both
The chance is $0.95 \cdot 0.95 = 0.9025$. For a chance of 0.95, each level $C$ must satisfy $C^2 = 0.95$, so $C = \sqrt{0.95} \approx 0.975$.
:::

::: hint exr:cfi-zero
$\hat{p}(1 - \hat{p}) = 0$, so the margin is 0 and the interval is the single point 0. It claims that $p = 0$ with 95% confidence after only 20 draws. The rule of 10 successes and 10 failures fails here: the sample has no success.
:::

::: hint exr:cfi-overlap
Let $d = |\hat{p}_1 - \hat{p}_2|$. The intervals do not overlap when $d > m_1 + m_2$. The margin of the difference is $\sqrt{m_1^2 + m_2^2}$. Square both sides to show that $\sqrt{m_1^2 + m_2^2} \le m_1 + m_2$.
:::
