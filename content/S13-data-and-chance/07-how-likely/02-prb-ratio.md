---
title: Probability as a ratio
---

Mai's bag holds 6 counters, and 3 of them are red. In S8 you said that the chance of red is "3 in 6". So the red counters are half of all the counters, and red should come out in about half of many draws. We now give this number a name and a sign.

## The probability of an event

An event is something that may happen in an experiment, such as "red" for Mai's bag or "an even number" for a die. Each event happens in some of the outcomes and not in the others. The event "an even number" happens in the outcomes 2, 4 and 6. We say that these outcomes are in the event.

::: definition def:prb-probability (Probability) {lean="none: the school definition of the probability of an event as a ratio of counts of equally likely outcomes, the uniform measure on a finite set"}
Take an experiment with equally likely outcomes, and an event A. The **probability** of A is the number of outcomes in A, divided by the number of all outcomes. We write it $P(A)$:
$$P(A) = \frac{\text{number of outcomes in } A}{\text{number of all outcomes}}.$$
:::

The letter $P$ stands for "probability". We read $P(A)$ as "the probability of A". In place of a letter we can write the event in words, as in $P(\text{red})$ or $P(\text{an even number})$.

The probability is a [[part-to-whole-ratio]] of S9: the part is the outcomes in the event, and the whole is all the outcomes. Like every ratio, it can be written as a fraction, a decimal or a [[percent]].

::: example ex:prb-bag (Mai's bag)
The bag has 6 equally likely counters, and 3 of them are red, 2 blue and 1 green. So
$$P(\text{red}) = \frac{3}{6} = \frac{1}{2} = 0.5 = 50\%,$$
and $P(\text{blue}) = \tfrac{2}{6} = \tfrac{1}{3}$ and $P(\text{green}) = \tfrac{1}{6}$. These are the three points of @fig:prb-opening.
:::

For a spinner, we use the equal parts of @sec:prb-outcomes. The spinner of @fig:prb-spinners has four equal parts, and red takes two of them. So $P(\text{red}) = \tfrac{2}{4} = \tfrac{1}{2}$, which is the share of the circle that is red.

## Finer outcomes give the same probability

We could also cut the spinner into 8 equal parts. Then red takes 4 of them, and $P(\text{red}) = \tfrac{4}{8}$, which is again $\tfrac{1}{2}$. This is no accident. The next proposition shows that the probability does not depend on how finely we cut the outcomes, as long as they are equally likely.

::: proposition prop:prb-finer (Cutting outcomes into equal pieces)
Take an experiment with $n$ equally likely outcomes, and an event A that contains $a$ of them. Cut each outcome into $k$ smaller outcomes, so that all the $k \times n$ smaller outcomes are equally likely. Then A contains $k \times a$ of the smaller outcomes, and its probability is the same:
$$\frac{k \times a}{k \times n} = \frac{a}{n}.$$
:::

::: proof
Each of the $a$ outcomes in A becomes $k$ smaller outcomes, so A contains $k \times a$ smaller outcomes. There are $k \times n$ smaller outcomes in all. The fraction $\dfrac{k \times a}{k \times n}$ has the common factor $k$ on the top and on the bottom, so it is equal to $\dfrac{a}{n}$. These are [[equivalent-ratios]] of S9.
:::

The same proposition explains Mai's bag. If she puts in a second copy of every counter, the bag has 6 red, 4 blue and 2 green counters. The probability of each colour stays the same.

::: example ex:prb-letters (A letter of STATISTICS)
The ten letters of the word STATISTICS are written on ten equal cards, and Leo takes one card without looking. Find $P(\text{T})$ and $P(\text{a vowel})$.

Step 1. The outcomes are the 10 cards, and they are equally likely.

Step 2. Count the cards in each event. The letters are S, T, A, T, I, S, T, I, C, S. The letter T is on 3 cards. The vowels are A, I and I, on 3 cards.

Step 3. Divide by the number of all cards: $P(\text{T}) = \tfrac{3}{10} = 0.3 = 30\%$ and $P(\text{a vowel}) = \tfrac{3}{10} = 30\%$.

Step 4. Check: S is on 3 cards, T on 3, A on 1, I on 2 and C on 1, and $3 + 3 + 1 + 2 + 1 = 10$.
:::

::: example ex:prb-rain (A non-example: rain or no rain)
Leo says: "Tomorrow it rains or it does not rain. That makes two outcomes, so $P(\text{rain}) = \tfrac{1}{2}$." The definition does not apply here. Rain and no rain are not equally likely: in a dry month, rain is rare, and in a wet month it is common. A probability of rain comes from the data of many days, as in Chapter 8, and not from a count of two outcomes.
:::

::: pitfall pit:prb-part-part (Red to blue in place of red to all)
A bag has 2 red and 3 blue counters. Leo writes $P(\text{red}) = \tfrac{2}{3}$. He has divided the red counters by the blue counters, a part-to-part ratio. The probability compares the part with the whole: $P(\text{red}) = \tfrac{2}{2 + 3} = \tfrac{2}{5}$. Always divide by the number of all outcomes.
:::

::: check chk:prb-ratio
1. A die is rolled. Find $P(\text{a number greater than 4})$ as a fraction and as a percent.
2. A bag has 4 red, 5 white and 1 black counter. Find $P(\text{white})$ and $P(\text{black})$.
3. A spinner has 8 equal parts: 3 yellow, 4 blue and 1 red. Find $P(\text{blue})$ as a decimal.
4. A class has 12 girls and 18 boys. One pupil is chosen at random. Leo says that $P(\text{girl}) = \tfrac{12}{18}$. Find his error and the right probability.
:::
