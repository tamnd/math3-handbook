---
title: Solutions
---

## Check yourself

::: answer chk:sdi-parameter
1. $n = 200$, $X = 6$ and $\hat{p} = \frac{6}{200} = 0.03$. The parameter is the proportion of the 50000 bulbs of the week that do not work.
2. (a) A parameter, because a census measures the whole population. (b) A statistic, computed from a sample of 30. (c) A statistic.
3. Each draw has the chance $\frac25$, and the draws are independent, so the chance is $\left(\frac25\right)^3 = \frac{8}{125} = 0.064$.
:::

::: answer chk:sdi-simulation
1. $\hat{p} = 0.76$. In @fig:sdi-simulate, many samples give values near 0.44, and almost none give a value near 0.76.
2. `=IF(RAND()<1/6,1,0)`.
3. $\hat{p}$ is $0$, $\frac12$ or $1$ with the chances $\frac14$, $\frac12$ and $\frac14$.
:::

::: answer chk:sdi-proportion
1. $\sqrt{\frac{0.1 \cdot 0.9}{400}} = \sqrt{0.000225} = 0.015$.
2. Half the standard error needs four times the sample, so about 2400 people.
3. $\operatorname{Var}(X + Y) = 4 + 9 = 13$, and the SD is $\sqrt{13} \approx 3.61$. This is less than $2 + 3 = 5$: SDs do not add, variances do.
:::

::: answer chk:sdi-mean
1. The expected value is 150 g, and the standard error is $\frac{20}{\sqrt{16}} = 5$ g.
2. $\frac{20}{\sqrt{n}} = 2$ gives $\sqrt{n} = 10$, so $n = 100$.
3. $\mu = 0.5$ and $\sigma^2 = \frac{4 \cdot 0.25}{4} = 0.25$, so $\sigma = 0.5$. The SE of the mean of 2 draws is $\frac{0.5}{\sqrt2} \approx 0.354$.
:::

::: answer chk:sdi-clt
1. $\operatorname{SE}(\bar{x}) = \frac{12}{6} = 2$, so 63 has the $z$ score 1.5. The chance is about $1 - 0.933 = 0.067$.
2. $np = 5$, which is less than 10. So the normal curve is not a good approximation.
3. $1.96 \operatorname{SE} \approx 0.031$, so $\hat{p}$ lies between about 0.469 and 0.531.
:::

## Exercises

::: solution exr:sdi-name
(a) A parameter, about all the students. (b) A statistic, from a sample. (c) A statistic, from a sample of the eggs.
:::

::: solution exr:sdi-phat
The population is all the adults of the country or region of the survey. The parameter is the proportion of them who read a book last month. The statistic is $\hat{p} = \frac{840}{1500} = 0.56$.
:::

::: solution exr:sdi-se-calc
(a) $\sqrt{\frac{0.21}{100}} \approx 0.046$. (b) $\sqrt{\frac{0.21}{400}} \approx 0.023$. The sample is four times as large, and the standard error is half as large.
:::

::: solution exr:sdi-se-mean
(a) $\frac{15}{5} = 3$. (b) $\frac{15}{10} = 1.5$.
:::

::: solution exr:sdi-four
Half the error needs four times the sample: about 200. A quarter of the error needs sixteen times the sample: about 800.
:::

::: solution exr:sdi-var-sum
By @thm:sdi-variance-sum, the variance is $1 + 4 + 4 = 9$, and the SD is 3.
:::

::: solution exr:sdi-exact-small
$\hat{p}$ takes the values $0, 0.25, 0.5, 0.75, 1$ with the chances $0.4096, 0.4096, 0.1536, 0.0256, 0.0016$. Then $E(\hat{p}) = 0.25 \cdot 0.4096 + 0.5 \cdot 0.1536 + 0.75 \cdot 0.0256 + 1 \cdot 0.0016 = 0.1024 + 0.0768 + 0.0192 + 0.0016 = 0.2$.
:::

::: solution exr:sdi-four-rolls
The expected value is 3.5, and the standard error is $\frac{1.708}{\sqrt4} \approx 0.854$. This lies between the SDs 1.21 for 2 rolls and 0.76 for 5 rolls in @fig:sdi-dice.
:::

::: solution exr:sdi-poll-normal
$\operatorname{SE}(\hat{p}) = \sqrt{\frac{0.25}{400}} = 0.025$, so 0.55 has the $z$ score 2. The chance is about $1 - 0.977 = 0.023$.
:::

::: solution exr:sdi-bags
The standard error is $\frac{6}{\sqrt9} = 2$ g. The value 497 has the $z$ score $-1.5$, so the chance is about $\Phi(-1.5) = 1 - 0.933 = 0.067$.
:::

::: solution exr:sdi-rule
(a) $np = 6 < 10$, so no. (b) $np = 20$ and $n(1 - p) = 180$, so yes. (c) $np = 5 < 10$, so no, although $n$ is large.
:::

::: solution exr:sdi-total
The total is $X_1 + \cdots + X_{25}$. Its expected value is $25 \cdot 150 = 3750$ g. By @thm:sdi-variance-sum its variance is $25 \cdot 20^2 = 10000$, so its SD is 100 g.
:::

::: solution exr:sdi-town-country
The two standard errors are the same, about $\sqrt{\frac{0.25}{1000}} \approx 0.016$. The formula of @thm:sdi-proportion contains only $p$ and $n$, not the size of the population. The town poll is drawn from a smaller population, so without replacement its error is a little smaller, but the difference is small, as in Section 4.
:::

::: solution exr:sdi-margin
$\operatorname{SE}(\hat{p}) = \sqrt{\frac{0.25}{2500}} = \frac{0.5}{50} = 0.01$. By @prop:sdi-95, $\hat{p}$ lies within $1.96 \cdot 0.01 \approx 0.02$ of 0.5, so between about 0.48 and 0.52. The poll of 1000 has the margin 0.031; a poll 2.5 times as large has a margin $\sqrt{2.5} \approx 1.58$ times as small.
:::

::: hint exr:sdi-product-fail
$XY = X^3 = X$, so $E(XY) = 0 = E(X)$, and $E(X)E(Y) = 0$. But $P(X = 0 \text{ and } Y = 1) = 0$, while $P(X = 0)P(Y = 1) = \frac13 \cdot \frac23 = \frac29$. So the converse of the lemma is false.
:::

::: hint exr:sdi-difference
The variable $-Y$ is independent of $X$, because $-Y = -b$ exactly when $Y = b$. Apply @thm:sdi-variance-sum to $X$ and $-Y$, and use $\operatorname{Var}(-Y) = (-1)^2\operatorname{Var}(Y)$.
:::

::: hint exr:sdi-max-pq
Show that $\frac14 - p(1 - p) = \left(p - \frac12\right)^2$. A square is at least 0, and it is 0 only when $p = \frac12$.
:::

::: hint exr:sdi-sample-size
By @exr:sdi-max-pq it is enough to have $\frac{1}{2\sqrt{n}} \le 0.01$, that is $\sqrt{n} \ge 50$. For $p = \frac12$ this is also needed, so the answer is $n = 2500$.
:::

::: hint exr:sdi-two-groups
The two samples are independent, so $\hat{p}_1$ and $-\hat{p}_2$ are independent. Use @exr:sdi-difference and @thm:sdi-proportion. The value is $\sqrt{0.000625 + 0.0004} \approx 0.032$.
:::

::: hint exr:sdi-sim-check
The SD of 1000 simulated values is itself a statistic: it varies from one simulation to the next. With more simulated samples, the histogram comes closer to the sampling distribution, and the SD of the values comes closer to 0.098.
:::
