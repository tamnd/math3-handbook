---
title: Not A, and the sums of two dice
---

Leo needs a 5 or a 6 to win a game. The probability that he wins is $\tfrac{2}{6} = \tfrac{1}{3}$. What is the probability that he does not win? He does not win with a 1, 2, 3 or 4, so it is $\tfrac{4}{6} = \tfrac{2}{3}$. The two probabilities add up to 1. In this section we prove that this always happens.

## The event "not A"

::: definition def:prb-complement (Complementary event) {lean="none: the school name for the complement of an event in the finite set of outcomes"}
Take an event A of an experiment. The event "not A" contains the outcomes that are not in A. It is the **complementary event** of A.
:::

Each outcome is in A or in "not A", and never in both. @fig:prb-not shows this for Leo's game.

::: figure fig:prb-not {fig=s13-prb-not width=0.9}
The six faces of a die. The event A, a 5 or a 6, contains the two shaded faces. The complementary event, not A, contains the other four faces. Together they contain all six faces, and they have no face in common.
:::

::: theorem thm:prb-not (The probability of not A)
For every event A of an experiment with equally likely outcomes,
$$P(\text{not } A) = 1 - P(A).$$
:::

::: proof
Let $n$ be the number of all outcomes, and let $a$ be the number of outcomes in A. The other $n - a$ outcomes are in "not A". So
$$P(\text{not } A) = \frac{n - a}{n} = \frac{n}{n} - \frac{a}{n} = 1 - P(A).$$
:::

The theorem is useful when "not A" is easier to count than A. It also gives a check: $P(A) + P(\text{not } A)$ must be 1.

::: example ex:prb-not-six (Not a six)
For one roll of a die, $P(\text{a 6}) = \tfrac{1}{6}$. So $P(\text{not a 6}) = 1 - \tfrac{1}{6} = \tfrac{5}{6}$. We can check by counting: the outcomes 1, 2, 3, 4 and 5 are not a 6, and there are 5 of them.
:::

## Events with no outcome in common

The same counting adds probabilities. Take a die, the event "a 1" and the event "a 5 or a 6". They have no outcome in common. The event "a 1, a 5 or a 6" contains $1 + 2 = 3$ outcomes, so its probability is $\tfrac{1}{6} + \tfrac{2}{6} = \tfrac{3}{6}$.

::: proposition prop:prb-or (Adding probabilities)
Let A and B be events of an experiment with equally likely outcomes, and suppose that no outcome is in both A and B. Then
$$P(A \text{ or } B) = P(A) + P(B).$$
:::

::: proof
Let $n$ be the number of all outcomes, and let $a$ and $b$ be the numbers of outcomes in A and in B. The event "A or B" contains the outcomes of A and the outcomes of B. No outcome is counted twice, because no outcome is in both. So "A or B" contains $a + b$ outcomes, and $P(A \text{ or } B) = \dfrac{a + b}{n} = \dfrac{a}{n} + \dfrac{b}{n} = P(A) + P(B)$.
:::

::: example ex:prb-overlap (A non-example: even, or greater than 3)
For a die, $P(\text{even}) = \tfrac{3}{6}$ and $P(\text{greater than 3}) = \tfrac{3}{6}$. Mai adds them and gets $P(\text{even or greater than 3}) = 1$. But a 1 is neither even nor greater than 3, so the event is not certain. The two events share the outcomes 4 and 6, and Mai counts them twice. The event contains 2, 4, 5 and 6, so its probability is $\tfrac{4}{6} = \tfrac{2}{3}$. @prop:prb-or needs events with no outcome in common.
:::

## The sums of two dice

When you roll two dice, the sum can be any whole number from 2 to 12. These eleven sums are not equally likely. To find their probabilities, we use outcomes that are equally likely: the 36 pairs of S8. Think of a red die and a blue die. The pair (2, 5) means a 2 on the red die and a 5 on the blue die, and it is a different outcome from (5, 2). @fig:prb-two-dice shows the 36 pairs with their sums.

::: figure fig:prb-two-dice {fig=s13-prb-two-dice width=1}
(a) The 36 equally likely pairs of two dice, with the first die down the left and the second die across the top. Each cell holds the sum. The six cells with the sum 7 are shaded. (b) The number of pairs for each sum, from 1 pair for the sum 2 up to 6 pairs for the sum 7, and down again to 1 pair for the sum 12.
:::

The sum 7 happens in 6 pairs, so $P(\text{sum } 7) = \tfrac{6}{36} = \tfrac{1}{6}$. The sum 2 happens only for (1, 1), so $P(\text{sum } 2) = \tfrac{1}{36}$. The sum 7 is six times as likely as the sum 2.

::: example ex:prb-at-least-4 (A sum of at least 4)
Two dice are rolled. Find $P(\text{the sum is at least } 4)$.

Step 1. The event contains the sums 4, 5, ..., 12. That is many cells to count. The complementary event, a sum of 2 or 3, is smaller.

Step 2. Count the complementary event: the sum 2 has 1 pair, (1, 1), and the sum 3 has 2 pairs, (1, 2) and (2, 1). By @prop:prb-or, $P(\text{sum 2 or 3}) = \tfrac{1}{36} + \tfrac{2}{36} = \tfrac{3}{36}$.

Step 3. Use @thm:prb-not: $P(\text{sum at least } 4) = 1 - \tfrac{3}{36} = \tfrac{33}{36} = \tfrac{11}{12}$.
:::

::: pitfall pit:prb-eleven-sums (Eleven sums, so each has the probability 1 over 11)
Leo says: "Two dice give eleven sums, from 2 to 12. So $P(\text{sum } 7) = \tfrac{1}{11}$." But the eleven sums are not equally likely: the sum 7 comes from 6 pairs, and the sum 12 from only one. Leo's rule would also give $P(\text{sum } 2) = \tfrac{1}{11}$, and that is far too large. Use the 36 pairs, which are equally likely.
:::

::: check chk:prb-not
1. A bag has 7 counters, and 2 of them are black. Find $P(\text{not black})$.
2. Two dice are rolled. Find $P(\text{sum } 8)$ and $P(\text{not sum } 8)$.
3. For one die, is $P(\text{a 1 or a 2}) = P(\text{a 1}) + P(\text{a 2})$? Is $P(\text{odd or less than 3}) = P(\text{odd}) + P(\text{less than 3})$?
4. Two dice are rolled. Find the probability that the two dice show the same number.
:::
