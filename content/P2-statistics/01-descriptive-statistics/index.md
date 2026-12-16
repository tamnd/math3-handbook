---
title: Data and descriptive statistics
---

Ten patients slept with each of two drugs on different nights, and a table gives the extra hours of sleep that each drug brought. The differences between the two drugs, in hours, are 1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6 and 1.4. @fig:desc-opening shows them. Nine differences lie between 0 and 2.4 hours, and one lies far out at 4.6 hours. The mean is 1.58 hours and the median is 1.3 hours. Which number describes the data better, and what do the ten numbers say about the next patient?

::: figure fig:desc-opening {fig=p2-desc-opening width=1}
The ten differences of the sleep data as dots on a line, with the mean 1.58 and the median 1.3 marked. Below the dots is the box plot: the box runs from the lower quartile 1.0 to the upper quartile 1.8, and the value 4.6 lies beyond the upper fence 3.0.
:::

The school course S22 answered the first question with summaries: the mean, the median, the standard deviation and the quartiles. This chapter keeps these summaries and adds a model. We take the data to be the values of independent random variables with one unknown distribution function $F$. Then each summary is a random variable, and we can ask how it behaves when the sample grows. The answer is good. The empirical distribution function of the data converges to $F$ uniformly, with the probability 1, and a band of known width holds $F$ with a chosen probability.

The chapter has eight sections. The first section states the model. The next two define the summaries of centre and spread, the order statistics and the sample quantiles, and prove what each summary minimizes. Sections 4 and 5 study the empirical distribution function and prove the Glivenko-Cantelli theorem. Sections 6 and 7 turn the data into pictures that estimate a density or test a shape: the histogram, the kernel density estimate and the quantile-quantile plot. The last section treats data with two variables. A Go package computes every summary of the chapter.

## Goals

After this chapter you can:

- describe data as an i.i.d. sample from an unknown distribution function, and say what the model assumes;
- compute the mean, the median, the trimmed mean, the sample variance, the median absolute deviation and the interquartile range, and say which of them resist a wild value;
- prove that the mean minimizes the sum of squared deviations and that a median minimizes the sum of absolute deviations;
- compute the variance in one pass with Welford's method, and explain why the textbook formula loses digits;
- find the distribution of an order statistic, and compute sample quantiles by two conventions;
- prove that the empirical distribution function is unbiased and converges almost surely at each point, and prove the Glivenko-Cantelli theorem;
- draw a confidence band for $F$ from the inequality of Dvoretzky, Kiefer and Wolfowitz;
- build a histogram and a kernel density estimate, and explain how the bin width or the bandwidth trades bias for variance;
- read a normal quantile-quantile plot, and compute the sample covariance and correlation of data with two variables.

## Prerequisites

From P1 you need distribution functions and quantile functions (@def:quantile-function, @thm:quantile-transform), and independent random variables (@def:independent-random-variables). You also need expectation and variance (@thm:linearity-expectation, @thm:variance-of-sum), covariance and correlation (@def:covariance, @def:correlation), the binomial law (@def:binomial), and the strong law of large numbers (@thm:strong-law, @cor:lln-frequency). From S13 and S22 you need the school summaries: the quartiles, the box plot, the histogram and the normal percentile plot. From N1 you need integrals and the Taylor expansion of a smooth function.
