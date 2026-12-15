---
title: The number e
---

A bank pays interest at 100 % a year. Put in 1 coin, and after one year you get 2. Now ask the bank to add half of the interest after six months, so that this half also earns interest. You get $1.5^2 = 2.25$. Ask for the interest four times a year, then every month, every day, every second. Does the money grow beyond every bound?

::: figure fig:enum-opening {fig=s18-enum-opening width=1}
One coin at 100 % a year. (a) The amount at the end of the year when the interest is added $n$ times, for $n = 1, 2, 4, 12$ and 365. (b) The points $(n, (1 + \frac1n)^n)$ for $n = 1, \dots, 40$. They rise, but they stay below the dashed line at the height $2.718\ldots$
:::

The answer is no. The amounts grow, but more and more slowly, and they never pass $2.72$. They come closer and closer to one number, $2.718\,281\,828\ldots$, which has the name $e$. In this chapter we prove that the amounts rise and stay below 3, and we catch $e$ between two rows of numbers. Then we use $e$ for interest that is added at every moment, and we draw the function $y = e^x$. Its graph crosses the $y$-axis at the slope 1, and this makes $e$ the natural base for all of calculus.

::: note {for=teachers}
@sec:enum-more-often computes $(1 + \frac1n)^n$ and proves with the inequality of Bernoulli from Chapter 1 that it rises. @sec:enum-limit proves that $(1 + \frac1n)^{n+1}$ falls, catches $e$ between the two rows, and defines $e$ with the completeness of the real numbers from Chapter 3. The word "limit" appears only in the notes. @sec:enum-continuous derives the formula $P e^{rt}$ for continuous compounding. @sec:enum-natural-exp proves $e^x \ge 1 + x$ and squeezes the slopes of chords to show that $y = e^x$ has the slope 1 at $(0, 1)$. @sec:enum-series expands $(1 + \frac1n)^n$ by counting and gives the series of $e$. The pitfall "$1^{\text{large}} = 1$" in @sec:enum-more-often is worth a class discussion.
:::

## Goals

After this chapter you can:

1. compute $(1 + \frac1n)^n$ and $(1 + \frac1n)^{n+1}$, and prove that the first row rises and the second falls;
2. explain what the number $e$ is, and give it to three decimals;
3. compute an amount with interest added continuously, $P e^{rt}$, and compare it with other compounding;
4. sketch $y = e^x$ between $y = 2^x$ and $y = 3^x$, and explain why its slope at $(0, 1)$ is 1;
5. compute $e$ from the series $1 + 1 + \frac{1}{2!} + \frac{1}{3!} + \dots$ to several decimals.

## What you need

From S9, Chapter 8, you need [[compound-interest]]. From Chapter 1 of this book you need the [[growth-factor]] and the inequality of Bernoulli (@prop:dbl-bernoulli). From Chapter 3 you need [[real-exponent|real exponents]], the rule of order (@prop:rexp-order-real) and the completeness of the real numbers (@rem:rexp-complete). From S14 you need the slope of a line.
