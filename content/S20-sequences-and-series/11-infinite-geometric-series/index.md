---
title: "Infinite geometric series"
---

In Chapter 10, Lan learned that $0.999\ldots = 1$ (@pit:inf-reach). Now she draws $0.9$, $0.99$ and $0.999$ on a number line, and then she looks ten times closer near 1. The new picture is a copy of the old one. Why is that, and which other endless sums have pictures that repeat in this way?

::: figure fig:igs-opening {fig=s20-igs-opening width=0.9}
(a) The numbers $0.9$, $0.99$ and $0.999$ on a number line from $0.8$ to 1. (b) The part from $0.98$ to 1, ten times larger, with $0.99$, $0.999$ and $0.9999$. The light band on each line is its last tenth, and the band in (a) is the part that (b) shows. Each time we look ten times closer, the picture is the same: the gap to 1 is one tenth of the gap before.
:::

In @fig:igs-opening the gaps $0.1$, $0.01$, $0.001$, ... to 1 form a geometric sequence with the ratio $\frac{1}{10}$. So the [[infinite-series|series]] $\frac{9}{10} + \frac{9}{100} + \frac{9}{1000} + \dots$ has terms that make a geometric sequence. In this chapter we find the sum of every such series when the ratio is between $-1$ and 1. Then we use them for decimals, for areas, for a ball that bounces for ever, for medicine and for money.

::: note {for=teachers}
Chapter 10 gave the meaning of a sum with an endless number of terms (@def:inf-sum) and found $\frac12 + \frac14 + \dots = 1$. This chapter does the same for every geometric series. @sec:igs-formula proves $a + ar + ar^2 + \dots = \frac{a}{1 - r}$ for $|r| < 1$ with the remainder $\frac{ar^n}{1 - r}$, and shows that there is no sum for $|r| \ge 1$. @sec:igs-decimals turns every repeating decimal into a fraction. @sec:igs-pictures finds the time of every race of Achilles and finds areas with Archimedes. @sec:igs-bounce adds the bounces of a ball and the doses of a medicine. @sec:igs-money prices a payment that never ends and closes the book. Two errors are common: the use of $\frac{a}{1 - r}$ for $|r| \ge 1$, and the belief that a sum "never arrives". Ask students to write the partial sums and the gap to the claimed sum before they believe a sum.
:::

## Goals

After this chapter you can:

1. find the sum of an infinite geometric series with $|r| < 1$, and explain why there is no sum when $|r| \ge 1$;
2. write every repeating decimal as a fraction, and explain why $0.\overline{9} = 1$;
3. use infinite geometric series for distances, times and areas;
4. find the level that repeated doses of a medicine approach;
5. find the present value of a payment that goes on for ever, and the total effect of a round of spending.

## What you need

From Chapter 4 you need [[geometric-sequence|geometric sequences]], with the [[common-ratio|ratio]] $r$, and the fact that the terms get small when $|r| < 1$ (@thm:gsq-size). From Chapter 5 you need the [[geometric-sum|sum]] $a + ar + \dots + ar^{n-1}$ (@thm:gsm-sum) and the [[present-value]]. From Chapter 7 you need [[recursive-rule|recursive rules]]. From Chapter 10 you need the [[series-partial-sum|partial sums]] of a series, the [[sum-of-infinite-series|sum of an infinite series]] (@def:inf-sum) and [[divergent-infinite-series|divergent series]]. From S6 you need [[repeating-decimal|repeating decimals]], and from S18 the inequality of Bernoulli (@prop:dbl-bernoulli).
