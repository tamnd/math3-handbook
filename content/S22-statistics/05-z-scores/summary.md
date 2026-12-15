---
title: "Summary"
---

1. The z-score of a value $x$ in a list with the mean $\bar{x}$ and the standard deviation $\sigma > 0$ is $z = \frac{x - \bar{x}}{\sigma}$, the number of standard deviations above the mean. Back from $z$: $x = \bar{x} + z\sigma$.
2. The z-scores of a list have the mean 0 and the standard deviation 1. A z-score has no unit.
3. After a change of units $y = ax + b$, the mean is $a\bar{x} + b$ and the standard deviation is $|a|\sigma$. The z-scores stay the same when $a > 0$ and change sign when $a < 0$.
4. z-scores compare values from different lists. The comparison is fair when the lists have similar shapes, and the sign must mean the same in both.
5. Under the normal curve with the mean $\mu$ and the standard deviation $\sigma$, the area to the left of $x$ is $\Phi(z)$ with $z = \frac{x - \mu}{\sigma}$. For a list close to normal, this area is about the proportion of the list below $x$.
6. The percentile rank of a value is the percent of the list below it. A $p$th percentile of a list has at least $p\%$ of the values at or below it and at least $(100 - p)\%$ at or above it.
7. The $p$th percentile of a normal curve is $\mu + z_p\sigma$, where $\Phi(z_p) = \frac{p}{100}$. Find $z_p$ by reading the table of $\Phi$ backwards. Also $z_{100 - p} = -z_p$.
8. The quartiles of a normal curve are $\mu \pm 0.674\sigma$, the interquartile range is $1.349\sigma$, and the fences of the $1.5 \times \text{IQR}$ rule are at $\mu \pm 2.698\sigma$, with 0.7% outside.
9. A list is close to normal when its median and quartiles are close to $\bar{x}$ and $\bar{x} \pm 0.674\sigma$, and when its normal percentile plot lies close to a line.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $z$ | the z-score of a value | @sec:zsc-scores |
| $z_p$ | the $p$th percentile of the standard normal curve | @sec:zsc-percentiles |
| $x_{(i)}$ | the value in place $i$ of a list in order | @sec:zsc-checking |
