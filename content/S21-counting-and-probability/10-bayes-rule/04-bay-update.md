---
title: "Learning from more evidence"
---

A doctor who sees a positive result for a rare illness often asks for a second test. After the first test, the probability of the illness was about 15%. What is it after a second positive result? Bayes' rule answers the question again, with a new starting point.

## A second test

Before the first test, the probability of the illness was the base rate. After the first test, it is $P(I \mid T)$. For the second test, this new number takes the place of the base rate. The probability before the evidence is called the prior probability, and the probability after the evidence is called the posterior probability. The posterior of one step is the prior of the next step.

This works when the two results are independent for each person who is ill and for each person who is healthy. For example, the second test can be a different test, done in a different laboratory. We assume this in this section.

::: example ex:bay-second (Two positive results)
Take the test of @ex:bay-table, with sensitivity 90% and specificity 95%. After one positive result, $P(I \mid T) = \frac{90}{585} = \frac{2}{13}$. After a second positive result,
$$ P(I \mid T_1 \cap T_2) = \frac{0.9 \cdot \frac{2}{13}}{0.9 \cdot \frac{2}{13} + 0.05 \cdot \frac{11}{13}} = \frac{1.8}{1.8 + 0.55} = \frac{36}{47} \approx 0.77. $$
A count gives the same. Take 1 000 000 people. Of the 10 000 ill people, 9000 have a positive first result and 8100 of these have a positive second result. Of the 990 000 healthy people, 49 500 have a positive first result and 2475 of these have a positive second result. So $\frac{8100}{8100 + 2475} = \frac{8100}{10\,575} = \frac{36}{47}$.
:::

One positive result raised the probability from 1% to about 15%. A second positive result raises it to about 77%, and a third to about 98%. @fig:bay-update shows the steps.

::: figure fig:bay-update {fig=s21-bay-update width=0.75}
The probability of the illness before any test and after one, two and three positive results, for the test with sensitivity 90% and specificity 95% and the base rate 1%. The bars are 0.01, about 0.15, about 0.77 and about 0.98.
:::

::: pitfall pit:bay-same-cause (Results that are not independent)
If the second test repeats the first test on the same blood sample in the same laboratory, a mistake can come from a cause that stays the same. An example is a substance in the blood of this person. Then a healthy person with one false positive is likely to have a second false positive. The rule of @ex:bay-second then gives a probability that is too high. Two results with the same cause count almost as one result.
:::

## Odds

The steps of @ex:bay-second are easier with odds.

::: definition def:bay-odds (Odds) {lean="none: the school name for the quotient P(A) / P(A^c)"}
Let $A$ be an event with $P(A) < 1$. The **odds** of $A$ are the number
$$ \frac{P(A)}{P(A^{c})} = \frac{P(A)}{1 - P(A)}. $$
We often write the odds $\frac{a}{b}$ as "$a$ to $b$". For a test with the probability $P(T \mid I^{c}) > 0$ of a false positive, the **likelihood ratio** of a positive result is the number $\frac{P(T \mid I)}{P(T \mid I^{c})}$, the sensitivity divided by the false positive rate.
:::

Odds of $a$ to $b$ give the probability $\frac{a}{a + b}$. For example, a probability of $\frac{1}{4}$ gives the odds 1 to 3, and the odds 2 to 11 give the probability $\frac{2}{13}$.

::: theorem thm:bay-odds (Bayes' rule with odds) {lean="none: a quotient of two cases of Bayes' rule in a finite probability space"}
Let $0 < P(I) < 1$, and let $P(T) > 0$ and $P(T \mid I^{c}) > 0$. Then
$$ \frac{P(I \mid T)}{P(I^{c} \mid T)} = \frac{P(T \mid I)}{P(T \mid I^{c})} \cdot \frac{P(I)}{P(I^{c})}. $$
In words, the odds after the result are the likelihood ratio times the odds before the result.
:::

::: proof
By @thm:cnd-swap, $P(I \mid T) \cdot P(T) = P(T \mid I) \cdot P(I)$ and $P(I^{c} \mid T) \cdot P(T) = P(T \mid I^{c}) \cdot P(I^{c})$. The second number is positive. Divide the first equation by the second. The factor $P(T)$ cancels.
:::

::: example ex:bay-odds-steps (The steps with odds)
For the test with sensitivity 90% and specificity 95%, the likelihood ratio of a positive result is $\frac{0.9}{0.05} = 18$. The base rate 1% gives the odds 1 to 99.

- After one positive result: $18 \cdot \frac{1}{99} = \frac{2}{11}$, the odds 2 to 11, so the probability is $\frac{2}{13}$.
- After two positive results: $18 \cdot \frac{2}{11} = \frac{36}{11}$, so the probability is $\frac{36}{47}$.
- After three positive results: $18 \cdot \frac{36}{11} = \frac{648}{11}$, so the probability is $\frac{648}{659} \approx 0.98$.

Each positive result multiplies the odds by 18.
:::

A negative result has the likelihood ratio $\frac{P(T^{c} \mid I)}{P(T^{c} \mid I^{c})} = \frac{0.1}{0.95} = \frac{2}{19}$, which is less than 1. It divides the odds by 9.5. A result with a likelihood ratio of 1 does not change the odds. Such a result tells us nothing about the illness.

::: check chk:bay-update
1. Change the probabilities $\frac{1}{5}$ and $\frac{9}{10}$ into odds, and the odds 3 to 7 into a probability.
2. A test has sensitivity 80% and specificity 90%. Find the likelihood ratio of a positive result and of a negative result.
3. With the test of question 2 and the base rate 5%, find the probability of the illness after two positive results, with odds.
:::
