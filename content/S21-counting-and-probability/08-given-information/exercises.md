---
title: Exercises
---

::: exercise exr:cnd-die {level=1}
A die is rolled, and we learn that the number is greater than 3. Find the probability that it is (a) even, (b) a six. Then find the probability that the number is greater than 3, given that it is even.
:::

::: exercise exr:cnd-cards {level=1}
A card is drawn from a deck of 52. Find (a) $P(\text{heart} \mid \text{red})$, (b) $P(\text{red} \mid \text{heart})$, (c) $P(\text{ace} \mid \text{not a face card})$, (d) $P(\text{face card} \mid \text{not an ace})$.
:::

::: exercise exr:cnd-numbers {level=1}
For two events, $P(A) = 0.6$, $P(B) = 0.5$ and $P(A \cap B) = 0.3$. Find $P(A \mid B)$, $P(B \mid A)$, $P(A^{c} \mid B)$ and $P(A \mid B^{c})$.
:::

::: exercise exr:cnd-pets {level=1}
A class of 30 pupils has 15 girls and 15 boys. Of the girls, 8 have a pet, and of the boys, 4 have a pet. Make a table of the class. A pupil is chosen at random. Find $P(\text{pet} \mid \text{girl})$, $P(\text{girl} \mid \text{pet})$ and $P(\text{pet} \mid \text{boy})$.
:::

::: exercise exr:cnd-two-cards {level=1}
Two cards are drawn without replacement. Use the multiplication rule to find the probability that (a) both are red, (b) both are spades, (c) the first is red and the second is black.
:::

::: exercise exr:cnd-sum-ten {level=1}
Two dice, one red and one blue, are rolled. Find $P(\text{sum } 10 \mid \text{the red die shows } 6)$ and $P(\text{the red die shows } 6 \mid \text{sum } 10)$.
:::

::: exercise exr:cnd-firms {level=1}
A shop buys its bulbs from two firms: 70% from firm 1 and 30% from firm 2. Of the bulbs of firm 1, 1% are faulty, and of those of firm 2, 4%. Draw the tree, and find the probability that a bulb of the shop is faulty.
:::

::: exercise exr:cnd-boys {level=2}
A family has two children, and the four families BB, BG, GB and GG are equally likely. Find the probability of two boys, given (a) that at least one child is a boy, (b) that the younger child is a boy. Find also the probability of one boy and one girl, given that at least one child is a girl.
:::

::: exercise exr:cnd-hearts-again {level=2}
Three cards are drawn. Find the probability of three hearts when each card goes back before the next draw. Then find the probability of at least one heart when the cards do not go back.
:::

::: exercise exr:cnd-blue {level=2}
A bag has 4 red and 6 blue counters, and 3 are drawn without replacement. Use the multiplication rule to find the probability that all three are blue, and check the answer by counting, as in Chapter 7. Find also the probability of exactly one red counter.
:::

::: exercise exr:cnd-firm-back {level=2}
In @exr:cnd-firms, a bulb of the shop is faulty. Find the probability that it comes from firm 2. Compare the answer with the 30% of the bulbs that firm 2 sells.
:::

::: exercise exr:cnd-raise {level=2}
Let $P(A) > 0$ and $P(B) > 0$. Prove that if $P(A \mid B) > P(A)$, then $P(B \mid A) > P(B)$. Say the result in words.
:::

::: exercise exr:cnd-subset {level=2}
Let $A \subseteq B$ and $P(B) > 0$. Prove that $P(A \mid B) = \frac{P(A)}{P(B)}$ and, if $P(A) > 0$, that $P(B \mid A) = 1$. Use the first rule to find the probability of a six on a die, given that the number is at least 5.
:::

::: exercise exr:cnd-product-even {level=2}
Two dice are rolled, and the product of the two numbers is even. Find the probability that both numbers are even.
:::

::: exercise exr:cnd-simpson {level=3}
Two schools teach a basic course and an advanced course. The table gives the pupils who passed. In school A, 80 of 100 passed the basic course and 10 of 20 passed the advanced course. In school B, 17 of 20 passed the basic course and 60 of 100 passed the advanced course. Show that school B has the higher pass rate in each course, but school A has the higher pass rate overall. Explain this with the law of total probability.
:::

::: exercise exr:cnd-three-cards {level=3}
Three cards are in a hat. One is red on both sides, one is white on both sides, and one is red on one side and white on the other. A card is drawn at random and put on the table with a random side up. The side up is red. Find the probability that the other side is red too.
:::

::: exercise exr:cnd-urn {level=3}
A bag has $r$ red and $b$ blue counters. A counter is drawn, and it goes back into the bag together with $c$ more counters of its colour. Then a second counter is drawn. Prove that the second counter is red with the probability $\frac{r}{r + b}$, the same as the first.
:::

::: exercise exr:cnd-chain {level=4}
Prove by induction on $n$ that for events $A_1, \dots, A_n$ with $P(A_1 \cap \dots \cap A_{n-1}) > 0$,
$$ P(A_1 \cap \dots \cap A_n) = P(A_1) \cdot P(A_2 \mid A_1) \cdot P(A_3 \mid A_1 \cap A_2) \cdots P(A_n \mid A_1 \cap \dots \cap A_{n-1}). $$
Use the rule to find the probability that the first five cards of a shuffled deck contain no ace, and check the answer with binomial coefficients.
:::

## Talk about it

1. Most people who win a lottery buy a ticket every week. Does buying every week make a win likely? Write the two conditional probabilities that the sentence mixes up.
2. A mother of two children says: "At least one of my children is a girl." Another mother of two walks past with a girl, and you do not know which of her children it is. Are the two pieces of news the same? Does the probability of two girls differ?
3. Insurance firms charge young drivers more, because the probability of an accident, given the age of the driver, is higher. Is it fair to use a condition that the driver cannot change? Which conditions would you allow?
4. Project. With your class, choose two yes or no questions, such as "Do you have a brother or sister?" and "Do you walk to school?". Collect the answers in a table. Find both conditional probabilities of one answer given the other, and explain in words what each one says.
