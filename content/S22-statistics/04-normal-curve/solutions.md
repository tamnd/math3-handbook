---
title: Solutions
---

## Check yourself

::: answer chk:nor-density
1. The region is a rectangle with the area $4 \times 0.25 = 1$. The proportion from 1 to 2.5 is $1.5 \times 0.25 = 0.375$.
2. No. The area under it is $3 \times 0.5 = 1.5$, not 1.
3. The curve is symmetric about $x = 5$, so the median is 5 minutes by @prop:nor-symmetric-median. Check: the area to the left of 5 is $5 \times 0.1 = 0.5$.
:::

::: answer chk:nor-standard
1. $\varphi(2) = \frac{e^{-2}}{\sqrt{2\pi}} \approx \frac{0.1353}{2.5066} \approx 0.0540$.
2. $\varphi(-0.7) = \varphi(0.7)$ by symmetry, and $\varphi(0.7) > \varphi(0.9)$ because $\varphi$ decreases for $z \ge 0$. So $\varphi(-0.7)$ is larger.
3. No. The largest value of $\varphi$ is $\varphi(0) \approx 0.3989$, which is less than 0.5.
:::

::: answer chk:nor-areas
1. To the left of $-0.4$: $1 - \Phi(0.4) = 1 - 0.6554 = 0.3446$. To the right of $-0.4$: $1 - 0.3446 = 0.6554$. Between $-0.4$ and $1.1$: $0.8643 - 0.3446 = 0.5197$.
2. $2\big(1 - \Phi(2.5)\big) = 2 \times 0.0062 = 0.0124$.
3. By @prop:nor-rules, part 3, $\Phi(-0.3) = 1 - \Phi(0.3)$. The reason is the mirror in the $y$-axis: it sends the area to the left of $-0.3$ onto the area to the right of $0.3$.
:::

::: answer chk:nor-any
1. $184 = 170 + 2 \times 7$, two standard deviations above the mean. About 95% lies within two standard deviations, and the other 5% is split equally between the two tails. So about 2.5% is taller than 184 cm.
2. The ends have $z = \frac{163 - 170}{7} = -1$ and $z = \frac{180.5 - 170}{7} = 1.5$. The proportion is $\Phi(1.5) - \Phi(-1) = 0.9332 - 0.1587 = 0.7745$.
3. The height of a density curve is not a proportion. The curve with $\sigma = 0.5$ is half as wide as the standard curve and twice as high, so its area is still 1.
:::

::: answer chk:nor-data
1. "At most 90" is the area to the left of 90.5, with $z = \frac{90.5 - 100}{9.13} \approx -1.04$. The table gives $\Phi(1.04) \approx 0.851$, so the chance is about $1 - 0.851 = 0.149$. A computer gives the exact value 0.1487.
2. The value 100 has $z = \frac{100 - 85}{12} = 1.25$. The normal curve puts $1 - \Phi(1.25) = 0.1056$ of its area above 100, where no mark can be. So the histogram is not close to normal; it has a long tail to the left.
3. A count has a positive probability at each whole number, and its bar covers half a unit on each side. For a density curve a single number has the area 0, so there is nothing to correct.
:::

## Exercises

::: solution exr:nor-density-check
(a) Yes: the area is $5 \times 0.2 = 1$. (b) No: the area is $3 \times 0.5 = 1.5$. (c) Yes: $f \ge 0$, and the region is a triangle with the base 2 and the height 1, of the area 1. (d) No: the region is a triangle with the area $\frac12 \times 1 \times 1 = \frac12$.
:::

::: solution exr:nor-uniform
(a) $4 \times \frac18 = 0.5$. (b) $1 \times \frac18 = 0.125$. (c) 0, by @prop:nor-point. (d) The curve is symmetric about 4, so the median is 4.
:::

::: solution exr:nor-table
(a) $0.7257$. (b) $1 - 0.9192 = 0.0808$. (c) $1 - 0.9893 = 0.0107$. (d) $0.6915 - 0.1587 = 0.5328$. (e) $0.9332 - 0.6915 = 0.2417$. (f) $2(1 - 0.9641) = 0.0718$.
:::

::: solution exr:nor-phi-values
(a) $\varphi(0.5) \approx 0.3521$ and $\varphi(-2.5) = \varphi(2.5) \approx 0.0175$.

(b) By part 2 of @thm:nor-shape, $\varphi(-0.2) = \varphi(0.2)$ and $\varphi(-1) = \varphi(1)$. By part 3, $\varphi$ decreases for $z \ge 0$, and $0.2 < 0.3 < 1$. So $\varphi(-0.2) > \varphi(0.3) > \varphi(-1)$.
:::

::: solution exr:nor-test-scores
(a) $130 = 100 + 2 \times 15$, so about $\frac{5\%}{2} = 2.5\%$. (b) From $\mu - \sigma$ to $\mu + \sigma$: about 68%. (c) $70 = 100 - 2 \times 15$: about 2.5%. (d) From $\mu$ to $\mu + 3\sigma$: half of 99.7%, about 49.85%.
:::

::: solution exr:nor-apples
(a) $z = \frac{120 - 150}{20} = -1.5$, and $\Phi(-1.5) = 1 - 0.9332 = 0.0668$. (b) $z = -0.5$ and $z = 1.5$, and $0.9332 - (1 - 0.6915) = 0.6247$. (c) $z = 2.5$, and $1 - 0.9938 = 0.0062$.
:::

::: solution exr:nor-triangle-median
(a) $f(x) \ge 0$ on $[0, 2]$, and the region under the graph is a triangle with the base 2 and the height $f(0) = 1$. Its area is $\frac12 \times 2 \times 1 = 1$.

(b) The region to the left of $t$ is a trapezoid with the parallel sides $f(0) = 1$ and $f(t) = 1 - \frac{t}{2}$ and the width $t$. Its area is $\frac{t}{2}\left(1 + 1 - \frac{t}{2}\right) = t - \frac{t^2}{4}$.

(c) Solve $t - \frac{t^2}{4} = \frac12$, that is, $t^2 - 4t + 2 = 0$. The roots are $2 \pm \sqrt{2}$, and only $2 - \sqrt{2} \approx 0.586$ lies in $[0, 2]$. The median lies to the left of 1, because the curve is higher on the left: more of the area is there.
:::

::: solution exr:nor-coin-400
Take the area from 189.5 to 210.5. The ends have $z = \pm\frac{10.5}{10} = \pm 1.05$, so the estimate is $2 \times 0.8531 - 1 = 0.7062$. It differs from the exact value by 0.0001.
:::

::: solution exr:nor-same-for-all
(a) The value $\mu + \sigma$ has $z = 1$ for every $\mu$ and $\sigma$. By @thm:nor-any, the proportion above it is $1 - \Phi(1) = 0.1587$ in every case.

(b) The ends have $z = -0.5$ and $z = 2$, so the proportion is $\Phi(2) - \Phi(-0.5) = 0.9772 - 0.3085 = 0.6687$.
:::

::: solution exr:nor-check-list
(a) The deviations from 20 are $-8, -5, -4, -2, -1, 0, 1, 2, 4, 13$. Their squares add up to $64 + 25 + 16 + 4 + 1 + 0 + 1 + 4 + 16 + 169 = 300$. So $\sigma^2 = \frac{300}{10} = 30$ and $\sigma = \sqrt{30} \approx 5.48$.

(b) Within one standard deviation, from 14.52 to 25.48, lie the 8 values from 15 to 24: 80%. Within two, from 9.05 to 30.95, lie 9 values: 90%. The rule predicts 68% and 95%.

(c) With 10 values, one value moves a percent by 10, so the comparison says little. The value 33 lies far from the others, and the other nine values are roughly symmetric about 19.5. We cannot decide; we need more data.
:::

::: solution exr:nor-rule-reverse
The interval is $\mu \pm 2\sigma$, so $\mu = \frac{40 + 80}{2} = 60$ and $4\sigma = 40$, $\sigma = 10$. The value 70 is $\mu + \sigma$, so the proportion above it is about $\frac{100\% - 68\%}{2} = 16\%$.
:::

::: solution exr:nor-two-machines
(a) For A, $z = \frac{990 - 1000}{8} = -1.25$. For B, $z = \frac{990 - 1005}{12} = -1.25$. Both make $1 - \Phi(1.25) = 0.1056$ of their bags under 990 g, the same proportion.

(b) For A, $z = \frac{20}{8} = 2.5$ and the proportion is $1 - 0.9938 = 0.0062$. For B, $z = \frac{15}{12} = 1.25$ and the proportion is 0.1056. Machine B makes far more heavy bags.
:::

::: solution exr:nor-set-mean
The lowest 2.5% lie below $z = -1.96$, since $\Phi(-1.96) = 1 - 0.975 = 0.025$. So we need $\frac{1000 - \mu}{8} = -1.96$, which gives $\mu = 1000 + 1.96 \times 8 = 1015.68$. Set the mean to about 1016 g.
:::

::: solution exr:nor-small-sigma
(a) By @thm:nor-any, part 2, the top has the height $\frac{1}{\sigma\sqrt{2\pi}}$. It is larger than 1 exactly when $\sigma\sqrt{2\pi} < 1$, that is, when $\sigma < \frac{1}{\sqrt{2\pi}} \approx 0.399$.

(b) The curve is the standard curve pressed to the width factor $\sigma$ and stretched to the height factor $\frac{1}{\sigma}$. Each thin rectangle under it keeps its area, so the total area stays 1 (@thm:nor-any, part 3).
:::

::: solution exr:nor-ten-coins
(a) $P(X \le 3) = \frac{\binom{10}{0} + \binom{10}{1} + \binom{10}{2} + \binom{10}{3}}{2^{10}} = \frac{1 + 10 + 45 + 120}{1024} = \frac{176}{1024} \approx 0.1719$.

(b) Take the area to the left of 3.5, with $z = \frac{3.5 - 5}{\sqrt{2.5}} \approx -0.95$. The estimate is $0.1711$.

(c) For $p = \frac12$ the binomial distribution is symmetric about $\frac{n}{2}$, since $\binom{n}{k} = \binom{n}{n - k}$, and so is the normal curve. The skew of @pit:nor-small-p comes from a chance $p$ far from $\frac12$, and then many more trials are needed.
:::

::: hint exr:nor-rectangles
The midpoints are 0.1, 0.3, 0.5, 0.7 and 0.9, and the heights there are about 0.3970, 0.3814, 0.3521, 0.3123 and 0.2661. Multiply their sum by 0.2. You should get about 0.3418, close to $0.8413 - 0.5 = 0.3413$.
:::

::: hint exr:nor-mirror-general
Follow the proof of @prop:nor-symmetric-median. The mirror in the line $x = c$ sends the region to the left of $c - t$ onto the region to the right of $c + t$. For (b), subtract the two tails from the total area 1.
:::

::: hint exr:nor-chebyshev
Write $n\sigma^2 = \sum_{i=1}^{n} (x_i - \bar{x})^2$. Drop the terms of the values within $2\sigma$ of the mean; they are not negative. Each of the $m$ terms that remain is larger than $(2\sigma)^2 = 4\sigma^2$.
:::

::: hint exr:nor-galton-board
(a) $X$ is binomial with $n = 10$ and $p = \frac12$, so $P(X = k) = \binom{10}{k} 2^{-10}$, and $\binom{10}{k} = \binom{10}{10 - k}$. (b) Use $\binom{n}{k + 1} = \binom{n}{k} \cdot \frac{n - k}{k + 1}$. The ratio is larger than 1 exactly when $k < 4.5$. (c) $P(X = 5) = \frac{252}{1024} \approx 0.2461$, and the normal area from 4.5 to 5.5 is about 0.2482. $P(X \le 2) = \frac{56}{1024} \approx 0.0547$, and the normal area to the left of 2.5 is about 0.0569.
:::
