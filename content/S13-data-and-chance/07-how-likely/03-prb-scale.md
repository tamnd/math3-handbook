---
title: From 0 to 1
---

In S8 you put events on a chance line, from impossible to certain. Leo rolls a die, and he asks about five events: A, a 7; B, a 6; C, an even number; D, a number less than 6; E, a number less than 7. The event A never happens, and E always happens. The other three are somewhere between. Probabilities put all five events on one line, with numbers.

## Impossible and certain events

::: definition def:prb-impossible-certain (Impossible event and certain event) {lean="none: the school names for the empty event and the event of all outcomes of a finite experiment"}
An event that contains none of the outcomes of an experiment is an **impossible event**. An event that contains all the outcomes is a **certain event**.
:::

For a die, "a 7" is an impossible event, and "a number less than 7" is a certain event. The next theorem gives their probabilities, and it shows that every other probability lies between them.

::: theorem thm:prb-zero-one (Every probability is from 0 to 1)
Take an experiment with equally likely outcomes, and an event A. Then
$$0 \leq P(A) \leq 1.$$
Moreover, $P(A) = 0$ exactly when A is an impossible event, and $P(A) = 1$ exactly when A is a certain event.
:::

::: proof
Let $n$ be the number of all outcomes, and let $a$ be the number of outcomes in A. The event A contains some of the outcomes, so $a$ is a whole number from 0 to $n$: $0 \leq a \leq n$. Divide by the positive number $n$: $0 \leq \tfrac{a}{n} \leq 1$, that is, $0 \leq P(A) \leq 1$. The fraction $\tfrac{a}{n}$ is 0 exactly when $a = 0$, that is, when A contains no outcome. It is 1 exactly when $a = n$, that is, when A contains all the outcomes.
:::

So probabilities live on a line from 0 to 1. @fig:prb-scale shows the five events of Leo's die on it. The words of S8 match parts of the line. An unlikely event has a probability below $\tfrac{1}{2}$, and a likely event has a probability above $\tfrac{1}{2}$. An even chance is exactly $\tfrac{1}{2}$.

::: figure fig:prb-scale {fig=s13-prb-scale width=0.95}
The five events of one roll of a die on the probability line. A (a 7) is at 0 and B (a 6) is at $\tfrac{1}{6}$. C (an even number) is at $\tfrac{1}{2}$, D (less than 6) is at $\tfrac{5}{6}$ and E (less than 7) is at 1.
:::

::: example ex:prb-five (The five events of the die)
The die has 6 equally likely outcomes. The event A contains none of them, so $P(A) = \tfrac{0}{6} = 0$. B contains one, the 6, so $P(B) = \tfrac{1}{6}$. C contains 2, 4 and 6, so $P(C) = \tfrac{3}{6} = \tfrac{1}{2}$. D contains 1, 2, 3, 4 and 5, so $P(D) = \tfrac{5}{6}$. E contains all six, so $P(E) = 1$.
:::

::: example ex:prb-too-big (A non-example: a probability of 6)
Mai finds $P(\text{a sum of 7}) = \tfrac{36}{6}$ for two dice. That is 6, larger than 1, so by @thm:prb-zero-one it cannot be a probability. She has put the fraction upside down. There are 6 pairs with the sum 7 among 36 pairs, so the probability is $\tfrac{6}{36} = \tfrac{1}{6}$. A probability below 0 or above 1 always shows an error.
:::

## Comparing probabilities

The larger the probability, the more likely the event. To compare two probabilities, compare two fractions, as in S5: write them with a common denominator, or as decimals.

::: example ex:prb-two-bags (Which bag is better for red?)
Bag 1 has 3 red counters among 8. Bag 2 has 5 red counters among 12. Mai wants red. Which bag should she choose?

Step 1. Find the two probabilities: $P_1 = \tfrac{3}{8}$ and $P_2 = \tfrac{5}{12}$.

Step 2. Write them with the common denominator 24: $\tfrac{3}{8} = \tfrac{9}{24}$ and $\tfrac{5}{12} = \tfrac{10}{24}$.

Step 3. Compare: $\tfrac{10}{24} > \tfrac{9}{24}$, so red is more likely from bag 2.

Step 4. Check with decimals: $3 \div 8 = 0.375$ and $5 \div 12 \approx 0.417$.
:::

::: pitfall pit:prb-more-counters (More red counters, so more likely?)
Bag 1 has 4 red counters among 10, and bag 2 has 3 red counters among 6. Leo chooses bag 1, because it has more red counters. But $P_1 = \tfrac{4}{10} = 0.4$ and $P_2 = \tfrac{3}{6} = 0.5$, so red is more likely from bag 2. A probability depends on the part and on the whole. Compare the fractions, not the counts.
:::

::: check chk:prb-scale
1. A bag has 5 blue counters and nothing else. Find $P(\text{blue})$ and $P(\text{red})$. Which event is certain, and which is impossible?
2. Put these events of one roll of a die in order, from the least likely: "a 1 or a 2", "a number greater than 1", "a 6".
3. Mai finds a probability of $-\tfrac{1}{4}$. What do you tell her?
4. Spinner 1 has 5 equal parts with 2 red, and spinner 2 has 7 equal parts with 3 red. Which spinner gives red with the larger probability?
:::
