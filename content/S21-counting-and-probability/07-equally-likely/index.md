---
title: "Probability with equally likely outcomes"
---

A class has 23 pupils. Is it likely that two of them have the same birthday? Most people guess that it is not likely. A year has 365 days, and 23 is a small number next to 365. But the probability is a little more than $\frac{1}{2}$. In a class of 30 it is about 0.71, and in a group of 57 it is more than 0.99.

::: figure fig:eql-opening {fig=s21-eql-opening width=0.9}
The probability that at least two people in a group of $n$ have the same birthday, for $n = 1$ to 60. The curve passes $\frac{1}{2}$ between $n = 22$ and $n = 23$, and it is close to 1 for $n = 57$.
:::

@fig:eql-opening shows the probability for groups of each size up to 60. In S13 you found probabilities with a list or a table of all the outcomes. Here a list is not possible. The birthdays of 23 people give $365^{23}$ outcomes, a number with 59 digits. In this chapter we put the counting of Chapters 1 to 3 to work, and find such probabilities with a few lines of arithmetic. We also make the words of S13 exact: an outcome, an event, and the probability of an event.

::: note {for=teachers}
@sec:eql-space defines a finite sample space, and an event as a subset of it. The words "or", "and" and "not" become the union, the intersection and the complement of Chapter 6. @sec:eql-rules proves the rules of probability from the counts: the addition rule for mutually exclusive events, the rule for a union of any two events, and the rule of the complement. @sec:eql-counting uses permutations and combinations for cards, committees and birthdays. @sec:eql-model gives each outcome a weight, so that outcomes need not be equally likely, and shows that all the rules stay true. The usual mistake of the chapter is a sample space whose outcomes are not equally likely, such as the 11 sums of two dice. Ask students to name the outcomes and to say why they are equally likely before they count.
:::

## Goals

After this chapter you can:

1. write the sample space of an experiment and the events in it as sets;
2. write "A or B", "A and B" and "not A" with the union, the intersection and the complement;
3. prove and use the addition rule, the rule for the union of two events and the rule of the complement;
4. count the outcomes of an event with permutations and combinations, and find its probability;
5. check that the outcomes of a sample space are equally likely, and use a probability model when they are not.

## What you need

From S13, Chapter 7, you need the [[probability-of-event|probability]] of an event when the outcomes are [[equally-likely-outcomes|equally likely]], and the [[complementary-event]]. From S13, Chapter 9, you need the [[table-of-outcomes|table of outcomes]] of two stages. From Chapters 1 to 3 you need the [[multiplication-principle>]], the [[k-permutation>|permutations]] and the [[binomial-coefficient-school>|binomial coefficients]] $\binom{n}{k}$. From Chapter 6 you need the [[count-union>|union]] and the [[count-intersection>|intersection]] of two sets, and the [[inclusion-exclusion-school>|inclusion-exclusion principle]] for two sets.
