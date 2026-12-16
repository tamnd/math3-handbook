---
title: "A table of 10 000 people"
---

Before we write any formula, we count people. This section describes a medical test with three numbers and finds what a positive result means.

## Three numbers

Every medical test makes two kinds of mistakes. It can miss the illness in a person who has it, and it can give an alarm for a person who does not have it.

::: definition def:bay-test-words (Words for a test) {lean="none: school names for P(T | I), P(T^c | I^c) and P(I) in a finite probability space"}
Let $I$ be the event "the person has the illness" and $T$ the event "the test is positive".

1. The **base rate** of the illness is $P(I)$, the share of the group that has the illness.
2. The **sensitivity** of the test is $P(T \mid I)$, the probability of a positive result for a person who has the illness.
3. The **specificity** of the test is $P(T^{c} \mid I^{c})$, the probability of a negative result for a person who does not have the illness.
4. A **false positive** is a positive result for a person who does not have the illness. A false negative is a negative result for a person who has it.
:::

A good test has a sensitivity and a specificity close to 1. The false positive rate $P(T \mid I^{c})$ is 1 minus the specificity. The base rate is not a property of the test. It is a property of the group of people that we test.

## The table

Take the test of the opening: base rate 1%, sensitivity 90%, specificity 95%. Imagine 10 000 people who take the test, and fill a table in four steps.

1. Of the 10 000 people, 1% have the illness: 100 people. The other 9900 are healthy.
2. The test finds 90% of the 100 ill people: 90 positive results and 10 negative results.
3. The test is negative for 95% of the 9900 healthy people: 9405 negative results. The other 495 are false positives.
4. Add the columns: $90 + 495 = 585$ positive results and $10 + 9405 = 9415$ negative results.

::: example ex:bay-table (The table of 10 000 people)
The four steps give this table.

| | Positive | Negative | Total |
|---|---|---|---|
| Ill | 90 | 10 | 100 |
| Healthy | 495 | 9405 | 9900 |
| Total | 585 | 9415 | 10 000 |

A person with a positive result is one of the 585 people in the first column. Of these, 90 are ill. So
$$ P(I \mid T) = \frac{90}{585} \approx 0.154. $$
A positive result raises the probability of the illness from 1% to about 15%, but a person with a positive result is still more likely to be healthy.
:::

The table is the frequency tree of @fig:bay-tree in another form. Each cell is a path of the tree.

::: figure fig:bay-tree {fig=s21-bay-tree width=0.85}
A frequency tree for 10 000 people. The first split is by the illness, with the base rate 1%. The second split is by the test result, with the sensitivity 90% for the ill people and the specificity 95% for the healthy people. The two leaves with a positive result hold 90 and 495 people.
:::

## A negative result

The same table answers the question for a negative result. A person with a negative result is one of the 9415 people in the second column, and 10 of them are ill:
$$ P(I \mid T^{c}) = \frac{10}{9415} \approx 0.0011. $$
For a rare illness, a negative result is strong evidence. A positive result is weaker evidence than most people think, because the healthy group is so large. A small share of a large group can be larger than a large share of a small group.

::: pitfall pit:bay-base-rate (Forgetting the base rate)
The sensitivity 90% is $P(T \mid I)$. The question is about $P(I \mid T)$. To confuse them is the mistake of @pit:cnd-prosecutor, and it ignores the base rate. Whenever you read "the test is 90% accurate", ask: how many people in the group have the illness, and how many false positives come from the healthy people?
:::

::: check chk:bay-test
1. A test has sensitivity 80% and specificity 90%. What is the probability of a false positive for a healthy person?
2. Make the table of 10 000 people for base rate 5%, sensitivity 80% and specificity 90%.
3. From your table, find $P(I \mid T)$ and $P(I \mid T^{c})$.
:::
