---
title: Discrete probability
---

In 1654 a gambler asked B. Pascal how to split the stakes of a game of dice that had to stop before its end. Pascal and P. Fermat solved the problem in a few letters, and they did it by counting the ways in which the game could go on. Probability on a finite set of outcomes is counting with weights. This chapter builds it from that point of view, with every probability a finite sum. @fig:sample-space-dice shows the 36 ways in which a red die and a blue die can fall, the kind of list that Pascal and Fermat counted.

::: figure fig:sample-space-dice {fig=d1-sample-space-dice width=0.9}
The 36 outcomes of a roll of a red and a blue die. Each outcome has the probability $1/36$. The six shaded cells on the diagonal form the event "the sum is 7", with the probability $6/36 = 1/6$. The cells in the frame form the event "the red die shows 6".
:::

The first three sections set up the language. A finite probability space is a finite set with weights that add up to 1, and an event is a subset. A piece of information changes the weights by conditioning, and Bayes's rule turns a conditional probability around. Independent events multiply their probabilities, and independent trials form a product space. The next two sections treat random variables, the numbers that an experiment produces. Their expectation is linear, and this simple fact together with indicator variables computes averages that would be hard to find from the distributions. The variance measures the spread, and Chebyshev's inequality bounds the chance of a large deviation.

The last two sections apply these tools. The birthday problem shows that collisions come after about $\sqrt{N}$ random draws from $N$ values, and the coupon collector needs about $n \ln n$ draws to see all $n$ values. The chapter ends with the probabilistic method, which proves that an object exists by choosing it at random. It gives a large cut in every graph, and graphs with no large clique and no large independent set, as Chapter 14 announced.

## Goals

After this chapter you can:

- set up a finite probability space for an experiment, and compute probabilities by counting in a uniform space;
- compute conditional probabilities, and use the law of total probability and Bayes's rule, with a probability tree or a table of counts;
- decide whether events are independent, and use product spaces for independent trials;
- compute expectations with linearity and indicator variables, and variances of sums of independent random variables;
- bound probabilities with the inequalities of Markov and Chebyshev, and judge the error of a simulation;
- solve the birthday problem and the coupon collector problem;
- prove that an object exists with the probabilistic method.

## Prerequisites

You need the counting of Chapters 1 to 3: [[product-rule|the product rule]] (@thm:product-rule), subsets and words (@thm:count-subsets, @thm:count-functions), [[permutation|permutations]] and [[falling-factorial|falling factorials]] (@thm:count-injections), [[multinomial-coefficient|multinomial coefficients]] (@thm:multinomial-count) and the binomial theorem (@prop:bin-expansion). Section 1 uses inclusion and exclusion from Chapter 5 (@thm:inclusion-exclusion). Section 7 uses [[simple-graph|graphs]] from Chapter 9 (@def:simple-graph) and Ramsey numbers from Chapter 14 (@def:ramsey-number). From F1 you need [[function|functions]], [[indicator-function|indicator functions]] and sums with the $\sum$ notation. Section 6 uses the inequality $1 - x \le e^{-x}$ for real $x$ and the logarithm, both from calculus.
