---
title: Data as a sample
---

Data are numbers $x_1, \ldots, x_n$: ten differences of sleep, two hundred counts of deaths, a thousand waiting times. Descriptive statistics summarizes them. Statistical inference, the subject of the rest of this book, uses them to say something about the process that made them. To do that we need a model that links the numbers to probability.

## The model

We take each number $x_i$ to be the value of a random variable $X_i$. The variables are independent, and each one has the same distribution function $F$. The function $F$ is unknown, and the data are our only information about it.

::: definition def:desc-iid-sample (i.i.d. sample)
Let $F$ be a distribution function and $n \ge 1$. An **i.i.d. sample** of size $n$ from $F$ is a list $X_1, \ldots, X_n$ of independent random variables on one probability space, each with the distribution function $F$. The letters stand for "independent and identically distributed". The data $x_1, \ldots, x_n$ are the values $X_1(\omega), \ldots, X_n(\omega)$ for one outcome $\omega$.
:::

The book keeps a rule for the letters. Capital letters, as $X_i$ and $\overline{X}_n$, are random variables. Lower case letters, as $x_i$ and $\bar{x}$, are numbers: the data, or a summary computed from the data. A statistic is a function of the sample, as $T = t(X_1, \ldots, X_n)$, and its value on the data is the number $t(x_1, \ldots, x_n)$. The mean
$$ \overline{X}_n = \frac1n (X_1 + \cdots + X_n) $$
is the [[sample-mean|sample mean]] of P1, and $\bar{x}$ is its value on the data.

The model says nothing about the order of the data. If we permute the numbers $x_1, \ldots, x_n$, we get data from the same model with the same probability. So a summary of an i.i.d. sample should not depend on the order. Each summary of this chapter is a function of the sorted data.

## The population of S22

S22 described a study with a population of $N$ people and a simple random sample of $n$ of them. The model above contains that picture. Let $v_1, \ldots, v_N$ be the values of a variable in the population, and let
$$ F(x) = \frac{1}{N} \cdot \#\{ j : v_j \le x \} $$
be the fraction of the population with a value at most $x$. If we draw $n$ people one after the other with replacement, each draw uniform over the population, then the values $X_1, \ldots, X_n$ are independent, and each has the distribution function $F$.

A simple random sample draws without replacement, so its values are not independent. The second draw cannot repeat the first person. When $N$ is large compared with $n$, the difference is small: the probability that $n$ draws with replacement repeat a person is at most $\frac{n(n - 1)}{2N}$. For a sample of 1000 from a population of $10^8$, this is below $0.005$.

The parameters of the population become numbers computed from $F$. The mean of the population is $\int x \, dF(x) = \frac1N \sum_j v_j$, and the median of the population is $F^{-1}(\frac12)$, with the [[quantile-function|quantile function]] of P1. In the model, a summary of the data estimates the same summary of $F$. The question of this book is how good the estimate is.

## The data sets of the book

The book uses real data, copied from a named source, and simulated data, made by a program with a fixed seed. The text says which kind each data set is.

::: example ex:desc-sleep-data (The sleep data)
In 1908 W. S. Gosset, who wrote as Student, printed a table from a study of two sleeping drugs on ten patients [@student1908]. For each patient it gives the extra hours of sleep with each drug, compared with nights without a drug. The differences, the second drug minus the first, are
$$ 1.2, \; 2.4, \; 1.3, \; 1.3, \; 0.0, \; 1.0, \; 1.8, \; 0.8, \; 4.6, \; 1.4 . $$
We model them as an i.i.d. sample of size 10 from an unknown $F$. The patients are different people, so independence is plausible. The question "is the second drug better?" becomes a question about $F$: is its mean positive? Chapter 5 answers it with Student's own method.
:::

::: example ex:desc-horse-kicks (The horse kicks)
Ladislaus von Bortkiewicz counted the soldiers of the Prussian cavalry killed by the kick of a horse, for each of 10 army corps in each of 20 years [@bortkiewicz1898]. In 109 of the 200 corps-years nobody died, in 65 one soldier died, in 22 two, in 3 three, and in 1 four. P1 used these counts to show the Poisson law. Here they are an i.i.d. sample of size 200 from a law on $\{0, 1, 2, \ldots\}$. The mean is $\bar{x} = \frac{65 + 44 + 9 + 4}{200} = 0.61$.
:::

Simulated data come from the quantile transform of P1 (@thm:quantile-transform). If $U_1, \ldots, U_n$ are independent and uniform on $(0, 1)$, then $F^{-1}(U_1), \ldots, F^{-1}(U_n)$ is an i.i.d. sample from $F$. A pseudorandom generator with a stated seed gives the same numbers on each run, so the reader can make the figures again. With simulated data we know $F$, and we can see how far a summary is from its target.

## What the model assumes

The model is an assumption about the data, and it can fail. Two failures are common. The values can depend on each other, as the temperatures of a city on days that follow each other. Or the law can change during the study, as the times of a runner who gets tired.

::: pitfall pit:desc-not-iid (Data in time are rarely i.i.d.)
A machine fills bags, and an inspector weighs one bag each minute for an hour. The 60 weights look like a sample, but the machine drifts as it warms up. Then the early weights are lower than the late ones, and neighbouring weights are close to each other. The mean of the 60 weights still describes the hour. But the error bars of the later chapters assume independence, so here they are too short. Plot data in the order of collection before you treat them as an i.i.d. sample.
:::

The order plot is a first check of the model. For the sleep data the order is the order of the patients, and it shows no trend.

::: check chk:desc-samples
1. A class of 30 pupils measures the height of each pupil once. Can you model the 30 heights as an i.i.d. sample? From which $F$?
2. You draw 5 cards from a deck of 52 and write their values. Are the 5 values an i.i.d. sample? What changes if you put each card back before the next draw?
3. In the horse kick data, which statistic is the fraction of corps-years with no death? Find its value.
:::
