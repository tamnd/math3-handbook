---
title: "Bayes' rule and the medical test"
---

An illness affects 1 person in 100. A test for it finds 90% of the people who have the illness, and it gives a wrong alarm for 5% of the people who do not. Your test is positive. What is the probability that you have the illness? The answer 90% seems natural. The true answer is about 15%.

::: figure fig:bay-opening {fig=s21-bay-opening width=0.9}
The 585 positive results among 10 000 people tested. Only 90 of them come from people with the illness. The other 495 come from healthy people.
:::

@fig:bay-opening shows why. In a group of 10 000 people, 100 have the illness, and the test finds 90 of them. But 9900 people are healthy, and 5% of them is 495 people. So the healthy people give more than five times as many positive results as the ill people. This chapter makes the count exact, turns it into a formula, Bayes' rule, and uses the rule to learn from evidence.

::: note {for=teachers}
@sec:bay-test does the whole calculation with a table of 10 000 people and whole numbers, before any formula. Students can follow a count of people more easily than a quotient of conditional probabilities, and the count shows the role of the base rate. @sec:bay-rule writes the count as Bayes' rule and shows how the answer depends on the base rate. @sec:bay-causes treats several causes, with the problem of the three doors. @sec:bay-update repeats the rule for a second test and introduces odds. The usual mistake is to confuse $P(\text{positive} \mid \text{ill})$ with $P(\text{ill} \mid \text{positive})$, as in @pit:cnd-prosecutor.
:::

## Goals

After this chapter you can:

1. describe a test by its sensitivity and specificity, and a group by its base rate;
2. fill a table of 10 000 people for a test, and read from it the probability of the illness given the result;
3. state and prove Bayes' rule, and use it with two or more causes;
4. explain why a positive result for a rare illness is often a false positive;
5. update a probability after each new result, and do the same with odds.

## What you need

From Chapter 8 you need the [[conditional-probability-school|conditional probability]], the [[multiplication-rule-probability|multiplication rule]], the law of [[total-probability-school|total probability]] (@thm:cnd-total) and the turn of @thm:cnd-swap. From Chapter 9 you need [[independent-events-school|independent]] events.
