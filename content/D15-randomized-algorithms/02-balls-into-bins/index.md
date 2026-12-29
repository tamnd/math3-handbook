---
title: Balls into bins and the power of two choices
---

Throw $n$ balls into $n$ bins at random. The mean load is $1$, but the fullest bin holds about $\ln n/\ln\ln n$ balls. If each ball looks at two random bins and goes into the one with fewer balls, the fullest bin holds only about $\ln\ln n/\ln 2$ balls. This chapter proves both facts. On the way it builds the tools that the rest of the volume uses: the Chernoff bound for sums of coins with a small mean, the median trick, the Poisson approximation and layered induction. @fig:bins-growth compares the two orders of growth.

::: figure fig:bins-growth {fig=d15-bins-growth width=0.8}
The order $\ln n/\ln\ln n$ of the maximum load with one choice (solid) and the order $\ln\ln n/\ln 2$ with two choices (dashed), against $\log_{10} n$ for $n$ from $18$ to $10^{12}$. The dots mark $n = 10^3$, $10^6$ and $10^9$, with the values $3.574$, $5.261$ and $6.837$ for one choice and $2.788$, $3.788$ and $4.373$ for two choices.
:::

## Goals

After this chapter you can:

- prove the multiplicative Chernoff bound $\bigl(e^\delta/(1+\delta)^{1+\delta}\bigr)^{\mu}$ and its simple forms, and choose between it and Hoeffding's bound;
- make an estimate reliable with probability $1 - \delta$ by the median of $8\ln(1/\delta)$ copies;
- prove that the maximum load of $n$ balls in $n$ bins is at most $3\ln n/\ln\ln n$ with probability at least $1 - \frac{1}{n}$, and at least $\ln n/\ln\ln n$ with probability at least $1 - \frac{1}{n}$ for $n \ge 443$;
- replace the dependent loads by independent Poisson variables, at the cost of a factor $e\sqrt{m}$, or $2$ for monotone events;
- bound the number of empty bins and the time to fill all bins;
- prove by layered induction that two choices give a maximum load of at most $\log_2\log_2 n + 8$ with probability $1 - o(1/n)$;
- state the results of Azar, Broder, Karlin and Upfal, of Vöcking and of Raab and Steger, each with its hypotheses.

## Prerequisites

From probability you need the first part of the Chernoff bound (@thm:chernoff-bound) and Hoeffding's inequality (@thm:hoeffding) of P1 Chapter 10, the inequalities of Markov (@thm:markov-inequality) and Chebyshev (@thm:chebyshev-inequality), and the union bound (@thm:union-bound). You need the [[poisson-distribution|Poisson law]], its limit theorem (@thm:poisson-limit) and the sum of independent Poisson variables (@thm:jd-poisson-sum), and the [[moment-generating-function|moment generating function]] of a sum of independent variables (@thm:mgf-sum-independent). From D1 Chapter 15 you need the birthday problem (@prop:birthday) and the coupon collector (@prop:coupon-collector). @sec:bins-empty uses the bounded differences inequality of D4 Chapter 7 (@thm:expo-bounded-differences). Hash tables with chaining (D12 Chapter 4) give the main use of the model. From Chapter 1 you need only the idea of a [[randomized-algorithm|randomized algorithm]].
