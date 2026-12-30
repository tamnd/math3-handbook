---
title: "Is it chance? Tests of significance"
---

A taster claims to know by taste whether the milk or the tea went into the cup first. We make 8 cups of tea, 4 of each kind, and give them to the taster in a random order. The task is to find the 4 cups with the milk first, and the taster finds all 4. @fig:tst-opening shows how often a person who only guesses does that.

::: figure fig:tst-opening {fig=s22-tst-opening width=1}
The number of milk-first cups that a person finds by guessing, among the 4 cups picked. Of the 70 equally likely choices, 1 finds none, 16 find one, 36 find two, 16 find three and 1 finds all four.
:::

A person who guesses finds all 4 cups in only 1 choice of 70. So either the taster was lucky, with a chance of about 1.4%, or the taster can tell the difference. Is the result chance, or is it something more? A test of significance answers this question with a number, the p-value. In this chapter we compute p-values, we learn what they mean and what they do not mean, and we connect tests to the confidence intervals of Chapter 9.

::: note {for=teachers}
Section 1 sets up a test with the tea test, where all chances come from counting. Section 2 defines the p-value and states its correct reading in one sentence; ask every student to say that sentence in their own words before Section 3. Section 3 gives the $z$ test for a proportion, with a simulation, and Section 4 the test for a mean. Section 4 also proves that a two-sided test at 5% rejects a value exactly when the 95% interval leaves it out. Section 5 treats the two kinds of error and the power. Section 6 separates "significant" from "important". The most common error is to read a p-value of 0.03 as a 3% chance that the null hypothesis is true.
:::

## Goals

After this chapter you can:

1. state a null hypothesis and an alternative hypothesis for a question about a population;
2. compute a p-value by counting, by simulation and with the normal curve, for a proportion and for a mean;
3. say in one sentence what a p-value is, and explain what it is not;
4. prove that a two-sided test for a mean at the level 5% rejects a value exactly when the 95% confidence interval does not contain it;
5. name the two kinds of error, and compute the power of a test;
6. tell a statistically significant result from an important one, and explain the danger of many tests.

## What you need

From Chapter 8 you need the [[sample-proportion|sample proportion]], the [[standard-error-school|standard error]] and the [[central-limit-theorem-school|central limit theorem]]. From Chapter 9 you need the [[confidence-interval-school|confidence interval]], @prop:cfi-turn and @thm:cfi-cover. From Chapter 4 you need the [[standard-normal-curve|standard normal curve]] and the rules for areas in @prop:nor-rules. From S21 you need the [[binomial-coefficient-school|number of choices]] $\binom{n}{k}$ and the [[binomial-distribution-school|binomial distribution]].
