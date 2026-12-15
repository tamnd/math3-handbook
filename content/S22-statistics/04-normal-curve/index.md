---
title: "The normal curve"
---

Toss a fair coin 100 times and count the heads. How likely is a count from 45 to 55? In S21 you met the binomial distribution, so you can write the answer as a sum of 11 terms:
$$ P(45 \le X \le 55) = \sum_{k=45}^{55} \binom{100}{k} \left(\frac12\right)^{100} . $$
Each term has a binomial coefficient with 30 digits or more. A computer gives the sum 0.7287. @fig:nor-opening shows the chances of 30 to 70 heads as bars of width 1, so that the area of each bar is its probability.

::: figure fig:nor-opening {fig=s22-nor-opening width=0.95}
The chances of $k$ heads in 100 tosses of a fair coin, for $k = 30$ to 70. The darker bars are the counts from 45 to 55, with the total area 0.7287. The smooth curve is the normal curve with the mean 50 and the standard deviation 5.
:::

The tops of the bars lie close to a smooth curve in the shape of a bell. The area under this curve from 44.5 to 55.5 is 0.7287 too, to four decimal places. We can find this area with one number from a short table, and we do not need the large binomial coefficients. The curve is the normal curve, the subject of this chapter. It describes the counts of coin tosses, many measurements in science, and, in Chapter 8, the way a sample mean varies from sample to sample.

::: note {for=teachers}
Section 1 turns the histogram on a density scale of Chapter 2 into a density curve, where area is proportion. Section 2 gives the formula of the standard normal curve and proves its shape from the rules for $e^x$ in S18. The formula and the total area 1 are used without proof, in a remark. Section 3 defines $\Phi$, gives a table, and proves the rules for areas from the symmetry of the curve. Section 4 gets every normal curve from the standard one with the moves of S17, and proves the 68-95-99.7 rule. Section 5 compares data with the normal curve. The common error is to read a height of the curve as a probability. Insist that only areas are proportions, and that every area question starts with a sketch.
:::

## Goals

After this chapter you can:

1. explain what a density curve is and why an area under it is a proportion;
2. state the shape of the standard normal curve and prove that it is symmetric, highest at 0 and falls on both sides;
3. find areas under the standard normal curve with the table of $\Phi$ and the rules $\Phi(-z) = 1 - \Phi(z)$ and $\Phi(b) - \Phi(a)$;
4. find areas under a normal curve with any mean and standard deviation, and use the 68-95-99.7 rule;
5. judge whether a list of data is close to normal, and say why some lists are not.

## What you need

From Chapter 2 you need histograms on a density scale, where the area of a bar is the proportion of the data in it. From Chapter 3 you need the mean $\bar{x}$ and the standard deviation $\sigma$ of a list. From S18 you need the number $e$ and the shape of the graph of $b^x$ for $b > 1$ (@thm:expf-shape). From S17 you need the moves of graphs (@thm:tr-horizontal, @thm:tr-vertical-stretch, @thm:tr-horizontal-stretch, @thm:tr-combined). From S21 you need the binomial distribution, with the mean $np$ and the standard deviation $\sqrt{np(1 - p)}$.
