---
title: Standard errors and bias
---

The [[standard-error|standard error]] of an estimate is the standard deviation of its sampling distribution. It is the first number a reader wants next to an estimate. This section computes it by the bootstrap for the median and for a correlation, where the formulas of Chapter 2 need assumptions or unknown quantities. It also estimates the bias, and it answers the practical question of how many resamples to draw.

## The bootstrap standard error

::: definition def:boot-standard-error (Bootstrap standard error and bias)
The ideal **bootstrap standard error** of $\hat\theta$ is $\operatorname{se}_{\mathrm{boot}} = \big(\operatorname{Var}^* \hat\theta^*\big)^{1/2}$, the standard deviation of the bootstrap distribution. Its Monte Carlo estimate from $B$ replicates is
$$ \widehat{\operatorname{se}}_{\mathrm{boot}} = \Big( \frac{1}{B - 1} \sum_{b=1}^B \big(\hat\theta_b^* - \bar\theta^*\big)^2 \Big)^{1/2} , \qquad \bar\theta^* = \frac1B \sum_{b=1}^B \hat\theta_b^* . $$
The bootstrap estimate of the bias of $\hat\theta$ is $E^* \hat\theta^* - \hat\theta$, estimated by $\bar\theta^* - \hat\theta$.
:::

The bias estimate is the plug-in principle once more. The bias $E_F\, s(X) - T(F)$ is a functional of $F$, and its plug-in value is $E^* s(X^*) - T(F_n)$, with $T(F_n) = \hat\theta$ when $\hat\theta$ is the plug-in estimate. For the mean, @ex:boot-three-points gives $\operatorname{se}_{\mathrm{boot}} = \frac{\hat\sigma}{\sqrt n}$ and the bias estimate 0. For the sleep data this is $\frac{1.167}{\sqrt{10}} = 0.369$, a little below the usual $\frac{s}{\sqrt n} = 0.389$, since $\hat\sigma^2 = \frac{n-1}{n} s^2$.

## The median of the sleep data

For ten values the 92378 distinct resamples can all be listed, with their probabilities from @eq:boot-multinomial. Adding the probabilities of the resamples with equal medians gives the exact bootstrap law of the median, in @fig:boot-median. It sits on only 35 values, because the median of a resample is a data value or the mean of two data values.

::: figure fig:boot-median {fig=p2-boot-median width=0.85}
The exact bootstrap law of the median of the sleep data, from all 92378 distinct resamples. The atom at 1.3 has the mass 0.308, and the atoms at 1.25 and 1.35 have 0.133 each.
:::

::: example ex:boot-sleep-median (The standard error of a median)
The bootstrap law of @fig:boot-median has the mean 1.3288 and the standard deviation 0.2286. So the ideal bootstrap standard error of the median is $\operatorname{se}_{\mathrm{boot}} = 0.229$, and the bias estimate is $1.329 - 1.3 = 0.029$. With $B = 200$ resamples, one run with a fixed seed gives $\widehat{\operatorname{se}}_{\mathrm{boot}} = 0.220$, and with $B = 2000$ it gives 0.239. Both are close to the exact value, and the difference between them is Monte Carlo error.
:::

A bias estimate of 0.029 next to a standard error of 0.229 says that the bias does not matter here. The bias-corrected estimate $\hat\theta - (\bar\theta^* - \hat\theta) = 2\hat\theta - \bar\theta^*$ would be $1.271$. Its own estimate $\bar\theta^*$ carries Monte Carlo error, and the correction adds variance.

::: pitfall pit:boot-bias-correction (A bias correction can raise the error)
The corrected estimate $2\hat\theta - \bar\theta^*$ has a smaller bias, but often a larger variance than $\hat\theta$. By @thm:pest-bias-variance it lowers the mean squared error only when the bias is large compared with the standard error. When the bias estimate is a small fraction of $\widehat{\operatorname{se}}_{\mathrm{boot}}$, report $\hat\theta$ and its standard error, and do not correct.
:::

## The correlation of 15 pairs

The bootstrap of a statistic of pairs resamples pairs, so that each $x_i$ stays with its $y_i$. Resampling the $x$ and the $y$ values apart would destroy the dependence that the correlation measures.

::: example ex:boot-correlation (The standard error of a correlation)
Fifteen pairs are simulated from a normal law on $\mathbb{R}^2$ with the correlation 0.6 (seed 15). Their sample correlation is $r = 0.569$. With $B = 2000$ resamples of pairs, $\widehat{\operatorname{se}}_{\mathrm{boot}} = 0.202$. For normal pairs, the delta method of Chapter 2 (@prop:sdist-delta-method) gives the approximation $\frac{1 - \rho^2}{\sqrt n}$, and its plug-in value is $\frac{1 - 0.569^2}{\sqrt{15}} = 0.175$. The bootstrap does not assume normal pairs. @fig:boot-correlation shows the pairs and the replicates.
:::

::: figure fig:boot-correlation {fig=p2-boot-correlation width=1}
(a) Fifteen simulated pairs with the sample correlation $r = 0.569$. (b) The histogram of $r^*$ for 2000 bootstrap samples of pairs. The law is skewed to the left: $r^*$ cannot pass 1, and a few resamples give values below 0.
:::

The histogram of @fig:boot-correlation is far from normal. One standard deviation does not describe this shape. Section 4 uses the whole bootstrap law to build intervals.

## How many resamples

By @prop:boot-mc-error the Monte Carlo error falls like $\frac{1}{\sqrt B}$. For the standard error there is a simple approximation. If the bootstrap law has the standard deviation $\sigma$ and the fourth central moment $\mu_4$, then for large $B$ the delta method gives
$$ \operatorname{sd}\big(\widehat{\operatorname{se}}_{\mathrm{boot}} \mid \text{data}\big) \approx \frac{\sqrt{\mu_4 - \sigma^4}}{2\sigma\sqrt B} , $$ {#eq:boot-se-mc}
which is $\frac{\sigma}{\sqrt{2B}}$ for a normal law (@exr:boot-mc-se). @fig:boot-b shows three runs for the sleep median.

::: figure fig:boot-b {fig=p2-boot-b width=0.85}
The bootstrap standard error of the median of the sleep data against the number $B$ of resamples, for three runs, on a logarithmic scale. The dashed line is the exact value 0.229. The grey curves are 0.229 plus or minus two Monte Carlo standard deviations from @eq:boot-se-mc.
:::

The band of @fig:boot-b has the half-width 0.072 at $B = 200$ and 0.023 at $B = 2000$. The statistical error is much larger: a standard error from ten observations is itself uncertain by a large fraction. Efron and Hastie advise $B = 200$ as usually enough for a standard error, and 1000 or 2000 for the intervals of the next section, which use the tails of the law [@efron2016, Section 10.2].

::: check chk:boot-standard-error
1. The replicates 2, 4, 3, 5, 6 are the values of $\hat\theta^*$ from $B = 5$ resamples, and $\hat\theta = 3.5$. Compute $\widehat{\operatorname{se}}_{\mathrm{boot}}$ and the bias estimate.
2. Why must a bootstrap of a correlation resample pairs and not single values?
3. For a normal bootstrap law with $\sigma = 0.2$, how large must $B$ be so that the Monte Carlo standard deviation of $\widehat{\operatorname{se}}_{\mathrm{boot}}$ is at most 0.005?
:::
