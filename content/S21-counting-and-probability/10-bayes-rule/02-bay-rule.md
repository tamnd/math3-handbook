---
title: "Bayes' rule"
---

The table of @ex:bay-table did three things. It found the number of people in each path, it added the paths with a positive result, and it divided. This section writes the same three steps as one formula.

## The rule

::: theorem thm:bay-rule (Bayes' rule)
Let $A$ and $B$ be events with $0 < P(A) < 1$ and $P(B) > 0$. Then
$$ P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B \mid A) \cdot P(A) + P(B \mid A^{c}) \cdot P(A^{c})}. $$
:::

::: proof
By @thm:cnd-swap, $P(A \mid B) \cdot P(B) = P(B \mid A) \cdot P(A)$, so $P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)}$. The events $A$ and $A^{c}$ give a partition, so the law of total probability (@thm:cnd-total) gives $P(B) = P(B \mid A) \cdot P(A) + P(B \mid A^{c}) \cdot P(A^{c})$. Put this into the denominator.
:::

This formula is **Bayes' rule**. It gives $P(A \mid B)$ from the three numbers $P(A)$, $P(B \mid A)$ and $P(B \mid A^{c})$. Each part of the formula has a place in the table or the tree.

- The numerator $P(B \mid A) \cdot P(A)$ is the probability of the path through $A$ to $B$: the ill people with a positive result.
- The denominator is the sum of the two paths that end in $B$: all the people with a positive result.

::: example ex:bay-rule-test (The test again)
With $A = I$ and $B = T$, the base rate is $P(I) = 0.01$, the sensitivity is $P(T \mid I) = 0.9$, and the false positive rate is $P(T \mid I^{c}) = 1 - 0.95 = 0.05$. Then
$$ P(I \mid T) = \frac{0.9 \cdot 0.01}{0.9 \cdot 0.01 + 0.05 \cdot 0.99} = \frac{0.009}{0.009 + 0.0495} = \frac{0.009}{0.0585} \approx 0.154. $$
Multiply the numerator and the denominator by 10 000 to get $\frac{90}{585}$, the count of the table.
:::

## The answer depends on the base rate

The sensitivity and the specificity describe the test. The base rate describes the group. Bayes' rule needs all three, and the base rate can change the answer more than the test.

::: example ex:bay-groups (One test, three groups)
Use the same test, with sensitivity 90% and specificity 95%, in three groups.

| Base rate | $P(I \mid T)$ |
|---|---|
| 0.1% | about 0.018 |
| 1% | about 0.154 |
| 10% | $\frac{0.09}{0.09 + 0.045} = \frac{2}{3}$ |

In a general screening of healthy adults, the base rate is low, and most positive results are false positives. In a clinic, the patients come with signs of the illness, the base rate is higher, and a positive result means much more.
:::

@fig:bay-rate shows the whole curve. It rises steeply for small base rates, and then more slowly.

::: figure fig:bay-rate {fig=s21-bay-rate width=0.85}
The probability $P(I \mid T)$ of the illness after a positive result, for the test with sensitivity 90% and specificity 95%, against the base rate from 0 to 0.5. At a base rate of 1% it is about 0.154, and at 10% it is $\frac{2}{3}$.
:::

::: example ex:bay-casscells (A question for doctors)
In 1978, doctors and medical students at Harvard Medical School were asked this question: an illness has the base rate $\frac{1}{1000}$, and a test for it has a false positive rate of 5%. What is the chance that a person with a positive result has the illness? Take the sensitivity to be 1. Then
$$ P(I \mid T) = \frac{1 \cdot 0.001}{1 \cdot 0.001 + 0.05 \cdot 0.999} = \frac{0.001}{0.05095} \approx 0.020. $$
In 100 000 people, 100 are ill and test positive, and about 4995 healthy people test positive too. The most common answer was 95% [@casscells1978; @manrai2014]. The notes tell the story.
:::

::: pitfall pit:bay-swap (Two different questions)
"The test is positive for 90% of the ill" and "90% of the people with a positive test are ill" sound alike. The first is $P(T \mid I)$, a property of the test. The second is $P(I \mid T)$, and it depends on the base rate. Bayes' rule is the bridge from the first to the second, and the bridge needs $P(I)$.
:::

::: check chk:bay-rule
1. $P(A) = 0.2$, $P(B \mid A) = 0.7$ and $P(B \mid A^{c}) = 0.1$. Find $P(B)$ and $P(A \mid B)$.
2. A test has sensitivity 99% and specificity 99%, and the base rate is 1%. Find $P(I \mid T)$.
3. In @ex:bay-rule-test, which number in the formula is the 495 of the table, divided by 10 000?
:::
