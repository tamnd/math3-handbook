---
title: Exercises
---

::: exercise exr:nor-density-check {level=1}
Which of these functions give a density curve? Each function is 0 outside the interval shown. Give the total area in each case.

(a) $f(x) = 0.2$ on $[0, 5]$ (b) $f(x) = 0.5$ on $[1, 4]$ (c) $f(x) = 1 - |x|$ on $[-1, 1]$ (d) $f(x) = x$ on $[0, 1]$
:::

::: exercise exr:nor-uniform {level=1}
A density curve is the segment at the height $\frac18$ over $[0, 8]$. Find the proportion

(a) from 2 to 6 (b) above 7 (c) equal to 3 (d) Find the median.
:::

::: exercise exr:nor-table {level=1}
Use the table of @sec:nor-areas. Find the area under the standard normal curve

(a) to the left of 0.6; (b) to the left of $-1.4$; (c) to the right of 2.3. (d) between $-1$ and 0.5; (e) between 0.5 and 1.5; (f) outside $[-1.8, 1.8]$.

Draw a sketch for each part.
:::

::: exercise exr:nor-phi-values {level=1}
(a) Compute $\varphi(0.5)$ and $\varphi(-2.5)$ with a calculator, to four decimal places.

(b) Without a calculator, put $\varphi(-0.2)$, $\varphi(0.3)$ and $\varphi(-1)$ in order from the largest to the smallest. Give the reasons from @thm:nor-shape.
:::

::: exercise exr:nor-test-scores {level=1}
The scores on a test follow a normal curve with the mean 100 and the standard deviation 15. These numbers are invented. Use the 68-95-99.7 rule to find the proportion of scores

(a) above 130 (b) from 85 to 115 (c) below 70 (d) from 100 to 145.
:::

::: exercise exr:nor-apples {level=1}
The masses of the apples from an orchard follow a normal curve with the mean 150 g and the standard deviation 20 g. These numbers are invented. Find the proportion of apples

(a) under 120 g (b) from 140 g to 180 g (c) over 200 g.
:::

::: exercise exr:nor-triangle-median {level=2}
Let $f(x) = 1 - \frac{x}{2}$ for $0 \le x \le 2$, and 0 elsewhere.

(a) Prove that the graph of $f$ is a density curve.

(b) Show that the area to the left of $t$, for $0 \le t \le 2$, is $t - \frac{t^2}{4}$.

(c) Find the median. Is it to the left or to the right of 1? Explain with the shape of the curve.
:::

::: exercise exr:nor-coin-400 {level=2}
A fair coin is tossed 400 times. The number of heads has the mean 200 and the standard deviation 10. Estimate the chance of 190 to 210 heads with the continuity correction. Use $\Phi(1.05) = 0.8531$. A computer gives the exact value 0.7063.
:::

::: exercise exr:nor-same-for-all {level=2}
(a) Explain why the proportion above $\mu + \sigma$ is the same for every normal distribution, and find it.

(b) Find the proportion between $\mu - 0.5\sigma$ and $\mu + 2\sigma$.
:::

::: exercise exr:nor-check-list {level=2}
An invented list has the 10 values 12, 15, 16, 18, 19, 20, 21, 22, 24 and 33. Its mean is 20.

(a) Show that its standard deviation, with the divisor $n$, is $\sqrt{30} \approx 5.48$.

(b) What percent of the values lies within one and within two standard deviations of the mean? Compare with the 68-95-99.7 rule.

(c) Is the list close to normal? What makes the decision hard here?
:::

::: exercise exr:nor-rule-reverse {level=2}
A normal distribution has 95% of its values between 40 and 80, by the 68-95-99.7 rule. Find its mean and its standard deviation. Then find the proportion above 70.
:::

::: exercise exr:nor-two-machines {level=2}
Machine A fills bags with masses that follow a normal curve with the mean 1000 g and the standard deviation 8 g. Machine B has the mean 1005 g and the standard deviation 12 g. These numbers are invented.

(a) Which machine makes more bags under 990 g?

(b) Which machine makes more bags over 1020 g?
:::

::: exercise exr:nor-set-mean {level=2}
A machine fills bags with the standard deviation 8 g, and the masses follow a normal curve. To what mean must it be set so that only 2.5% of the bags are under 1000 g?
:::

::: exercise exr:nor-small-sigma {level=2}
(a) Prove that the top of the normal curve with the standard deviation $\sigma$ is higher than 1 when $\sigma < \frac{1}{\sqrt{2\pi}}$.

(b) Such a curve still has the total area 1. Explain how, with @thm:nor-any.
:::

::: exercise exr:nor-ten-coins {level=2}
Toss a fair coin 10 times. The number of heads $X$ has the mean 5 and the standard deviation $\sqrt{2.5}$.

(a) Compute $P(X \le 3)$ exactly with the binomial formula of S21.

(b) Estimate it with the normal curve and the continuity correction. Use $\Phi(-0.95) = 0.1711$.

(c) Here $np = 5$, below the rule of thumb of @rem:nor-de-moivre, and yet the estimate is good. Why does a coin with $p = \frac12$ behave better than the coin of @pit:nor-small-p?
:::

::: exercise exr:nor-rectangles {level=3}
Estimate $\Phi(1) - \frac12$, the area under the standard normal curve from 0 to 1, with five rectangles of width 0.2. Give each rectangle the height of the curve at the midpoint of its base. Compare with the table.
:::

::: exercise exr:nor-mirror-general {level=3}
Let $f$ be a density curve that is symmetric about the line $x = c$. Let $t > 0$ and let $L$ be the area to the left of $c - t$.

(a) Prove that the area to the right of $c + t$ is $L$.

(b) Prove that the proportion between $c - t$ and $c + t$ is $1 - 2L$.
:::

::: exercise exr:nor-chebyshev {level=3}
Let $x_1, \dots, x_n$ be any list with the mean $\bar{x}$ and the standard deviation $\sigma > 0$, with the divisor $n$. Let $m$ be the number of values with $|x_i - \bar{x}| > 2\sigma$.

(a) Prove that $n\sigma^2 \ge m \cdot 4\sigma^2$, and so $\frac{m}{n} \le \frac14$.

(b) Conclude that at least 75% of every list lies within two standard deviations of its mean. Compare with the 95% of a normal distribution.
:::

::: exercise exr:nor-galton-board {level=4 source=galton1889}
In a board of pins of the kind that Galton built, a ball falls through 10 rows of pins. At each pin it goes left or right with the chance $\frac12$, and the steps are independent. Let $X$ be the number of steps to the right; it decides the bin where the ball lands.

(a) Give the distribution of $X$, and show that $P(X = k) = P(X = 10 - k)$.

(b) Prove that $\frac{P(X = k + 1)}{P(X = k)} = \frac{10 - k}{k + 1}$, and use it to show that the bin $k = 5$ is the most likely.

(c) Compare $P(X = 5)$ and $P(X \le 2)$ with the normal curve with the mean 5 and the standard deviation $\sqrt{2.5}$, with the continuity correction.
:::

## Talk about it

1. Explain to a friend why the height of a density curve is not a probability, and what the area under it means. Use the bus of @ex:nor-bus.
2. The normal curve gives a positive area to values below 0, even for heights of people. Why is it still a good model for heights in a large group of adults?
3. Why do you think so many tables and calculators give the area to the left, and not the area between two numbers?
4. Project. Measure a quantity in your class, such as the hand span of each student, or the time to say the alphabet. Draw a histogram on a density scale with the normal curve of the same mean and standard deviation. Count the values within one and two standard deviations. Is the data close to normal?
