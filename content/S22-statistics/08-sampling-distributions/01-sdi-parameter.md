---
title: "Parameters and statistics"
---

A poll asks 1000 voters of a country whether they support a new law, and 520 of them say yes. The newspaper prints "52% support the law". But the 52% is a fact about 1000 people. The number that the newspaper wants is the percent of all voters of the country, and nobody knows it. In this section we look at the two kinds of numbers again, and at the statistic that this chapter studies most.

## Two kinds of numbers

Chapter 1 gave them their names. A [[population-parameter|parameter]] is a number that describes a whole population. A [[sample-statistic|statistic]] is a number that is computed from a sample.

A parameter is fixed, but in most studies it is not known. A statistic is known as soon as we have the sample, but it changes from one sample to the next. We use a statistic to estimate a parameter. The table shows the pairs that this book uses.

| | Parameter (population) | Statistic (sample) |
| --- | --- | --- |
| proportion with a property | $p$ | $\hat{p}$ |
| mean | $\mu$ | $\bar{x}$ |
| standard deviation | $\sigma$ | $s$ |

The letter $\hat{p}$ is read "p hat". The hat says that the number is an estimate of $p$ from data.

::: definition def:sdi-sample-proportion (Sample proportion)
Let a sample of $n$ members be taken from a population, and let $X$ of them have a given property. The **sample proportion** is $\hat{p} = \frac{X}{n}$. The proportion $p$ of the members of the whole population with the property is the population proportion.
:::

::: example ex:sdi-poll-names (The numbers of a poll)
In the poll above, $n = 1000$ and $X = 520$, so $\hat{p} = 0.52$. This is a statistic. The proportion $p$ of all voters who support the law is a parameter. A second poll of 1000 other voters gives another $\hat{p}$, but the same $p$.
:::

::: example ex:sdi-heights (Heights in a school)
A school has 1200 students. A teacher measures the heights of 40 students chosen at random, and finds the mean height $\bar{x} = 163.2$ cm and the sample SD $s = 8.1$ cm. These numbers are statistics. The mean height $\mu$ of all 1200 students is a parameter. If the teacher measured all 1200 students, the study would be a census, and $\mu$ would be known.
:::

## A random draw

In this chapter a sample is always a random sample, and we take it with replacement. We choose one member of the population at random, so that each member has the same chance. We note it and put it back. Then we choose again in the same way, $n$ times. The choices are independent trials in the sense of S21. A member can come twice. Real polls draw without replacement, but in Section 4 we see that for a large population the difference is small.

Let a population have $N$ members, and let $M$ of them have a property. In one random draw, each member has the chance $\frac{1}{N}$, so the chance to draw a member with the property is $\frac{M}{N} = p$. In $n$ draws with replacement, the draws are independent trials with the same chance $p$ of success. So the number $X$ of members with the property in the sample has the binomial distribution with $n$ and $p$.

::: pitfall
The sample proportion $\hat{p}$ is not the population proportion $p$. A news report that writes "52% of voters support the law" after a poll gives a statistic as if it were a parameter. The rest of this chapter measures how far apart the two can be.
:::

A statistic tells us about the population only when the sample is fair. A sample of the people who answer an online question, or of the friends of the pollster, is not random. Chapter 1 shows how such a sample can be far from the population, however large it is. The formulas of this chapter hold only for random samples.

::: check chk:sdi-parameter
1. A factory makes 50000 bulbs in a week. An inspector tests 200 of them chosen at random, and 6 do not work. Give $n$, $X$ and $\hat{p}$. What is the parameter here?
2. Say for each number whether it is a parameter or a statistic. (a) The mean age of all the people of a town, from a census. (b) The percent of left-handed students in a class of 30 that a student uses to estimate the percent in the whole country. (c) The mean mass of 20 apples picked at random from a lorry.
3. A population has 5 members, and 2 of them have a property. In 3 random draws with replacement, what is the chance that all 3 draws give a member with the property?
:::
