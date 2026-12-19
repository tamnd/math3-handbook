---
title: Large deviations and Cramér's theorem
---

Toss a fair coin $1000$ times. The number of heads is near $500$, and the central limit theorem says how near: with the probability $0.95$, about, it is within $\pm 31$ of $500$. What is the probability of $800$ heads or more? The exact answer is $8.2 \times 10^{-86}$. The normal approximation gives $1.4 \times 10^{-80}$, which is $170\,000$ times too large. For $600$ heads or more the two numbers agree well, but for $800$ the central limit theorem is wrong by five orders of magnitude. @fig:ldev-opening shows the two tails for $n = 25, 50, \ldots, 1000$.

::: figure fig:ldev-opening {fig=p3-ldev-opening width=1.0 panels=2}
The tail $p_n = \mathbb{P}(S_n \ge xn)$ for a fair coin, for $x = 0.6$ and $x = 0.8$. (a) $\log_{10} p_n$ against $n$: the exact tail (dots), the normal approximation (dashed) and the Chernoff bound $e^{-n I(x)}$ (solid), with $I$ from @eq:ldev-coin-rate. (b) The exponent $-\frac1n \log p_n$ (dots), which tends to $I(x)$ (solid line). The normal approximation has the exponent $2(x - \frac12)^2$ in the limit (dashed line), which is too small for $x = 0.8$.
:::

This chapter is about such rare events: deviations of the order $n$ of a sum of $n$ independent terms, not of the order $\sqrt{n}$. Their probabilities decay exponentially in $n$, and the exponent is a function $I$ that comes from the moment generating function through a Legendre transform. Cramér's theorem says that $\mathbb{P}(S_n \ge nx) = e^{-n I(x) + o(n)}$. The upper bound is the Chernoff bound of P1. The lower bound comes from a change of probability: tilt the law so that the rare value becomes typical, and pay for the tilt with its density.

The same ideas work for the empirical frequencies of a die, where the exponent is the relative entropy and the proof counts the sequences with given frequencies. We end with three uses: simulation of rare events, the ruin of an insurance company, and the error of a statistical test.

The Go examples compute exact tails of binomial and dice sums, rate functions, and plain and tilted estimates of rare probabilities. They name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- compute the exact tail of a binomial sum and explain why the central limit theorem fails far from the mean;
- compute the cumulant generating function $\Lambda$ and its Legendre transform $I$ for the common laws, and prove the properties of $I$;
- prove Cramér's upper bound for every $n$, and use it for closed sets;
- tilt a law exponentially, and find the tilted law whose mean is a given value;
- prove Cramér's theorem, with the lower bound by tilting;
- count the types of a finite alphabet, and prove Sanov's theorem by the method of types;
- obtain Cramér's rate as a smallest relative entropy;
- estimate a rare probability by importance sampling, and bound the ruin probability of an insurance company.

## Prerequisites

From P1 you need Markov's inequality, Jensen's inequality, the moment generating function and the Chernoff bound (Chapters 4, 9 and 10). From N6 you need Hölder's inequality (Chapter 8). From N1 you need convex functions and Stirling's formula. From Chapter 2 you need changes of probability and the exponential tilt of @eq:pexp-tilt, and from Chapter 6 the central limit theorem.
