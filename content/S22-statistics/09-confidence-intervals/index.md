---
title: "How sure are we? Confidence intervals"
---

A town plans a new park, and five companies ask its voters whether they support the plan. The polls give five different answers: 55%, 49%, 50%, 52% and 51%. Each poll also prints a margin of error, from 2.5 to 4.9 percentage points. @fig:cfi-opening shows the five polls with their margins.

::: figure fig:cfi-opening {fig=s22-cfi-opening width=1}
Five invented polls of the same town. Each dot is the estimate of one poll, and each bar reaches one margin of error to each side. The grey band is the part that all five bars share.
:::

The five estimates disagree, but the bars overlap, and all five contain the values from about 0.50 to 0.53. Which poll is right? What does a margin of error of 3 points promise? Chapter 8 showed how far a sample proportion usually is from the truth. In this chapter we turn that result around and get an interval that contains the truth in 95% of all samples.

::: note {for=teachers}
Section 1 defines the margin of error. Section 2 turns the 95% rule of Chapter 8 around and builds the interval $\hat{p} \pm 1.96\sqrt{\hat{p}(1 - \hat{p})/n}$. Section 3 explains what "95%" means with 50 simulated intervals, and gives other levels. Section 4 proves the formula for the size of a sample. Section 5 gives the interval for a mean, with the $t$ table of Gosset for small samples. Section 6 compares two proportions. The most common error is to say "there is a 95% chance that $p$ lies in this interval" after the interval is computed. Let the students run the simulation of Section 3 themselves.
:::

## Goals

After this chapter you can:

1. compute the margin of error and the 95% confidence interval for a proportion and for a mean;
2. prove that the interval $\hat{p} \pm 1.96\operatorname{SE}$ contains $p$ exactly when $\hat{p}$ is within $1.96\operatorname{SE}$ of $p$;
3. explain in your own words what "95% confidence" means and what it does not mean;
4. use the critical values 1.645, 1.960 and 2.576 for the levels 90%, 95% and 99%;
5. find the sample size for a given margin of error, and use the $t$ table for small samples;
6. compute an interval for the difference of two proportions, and explain why the overlap of two intervals is not a test.

## What you need

From Chapter 8 you need the [[sample-proportion|sample proportion]] $\hat{p}$, the [[sampling-distribution-school|sampling distribution]], the [[standard-error-school|standard error]] and the [[central-limit-theorem-school|central limit theorem]]. In particular, you need @prop:sdi-95: a statistic with a normal sampling distribution is within $1.96\operatorname{SE}$ of its centre in 95% of all samples. From Chapter 4 you need the [[normal-curve|normal curve]] and the area $\Phi(z)$. From Chapter 3 you need the sample SD $s$, with the divisor $n - 1$.
