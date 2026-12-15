---
title: More or less? Estimate and check
---

A calculator divides fast. But if you press a wrong button, it gives a wrong answer as fast. In this section you learn to say about how big the answer is before you divide.

## Is the answer more or less?

Look at @fig:ddiv-shrink. It shows 3 divided by five numbers.

::: figure fig:ddiv-shrink {fig=s6-ddiv-shrink width=0.85}
The answers of $3 \div 3$, $3 \div 1.5$, $3 \div 1$, $3 \div 0.5$ and $3 \div 0.25$ as bars. The dashed line is at 3. The last two bars are longer than 3.
:::

When we divide 3 by 1, the answer is 3. When we divide by a number more than 1, the answer is less than 3. When we divide by a number less than 1, the answer is more than 3.

::: proposition prop:ddiv-more-or-less (More or less)
Let $a$ and $b$ be numbers that are more than 0.

- If $b$ is more than 1, then $a \div b$ is less than $a$.
- If $b$ is 1, then $a \div b$ is $a$.
- If $b$ is less than 1, then $a \div b$ is more than $a$.
:::

::: proof (Why it works)
Let $q = a \div b$, so $q \times b = a$. If $q$ were not less than $a$ and $b$ were more than 1, then $q \times b$ would be more than $a \times 1 = a$. That is not possible, so $q$ is less than $a$. The case when $b$ is less than 1 is the same with the words "more" and "less" swapped. In @fig:ddiv-shrink, a hop of length $b$ that is shorter than 1 fits more than 3 times in 3.
:::

## Estimate first

To estimate a division, round the numbers to numbers that are easy to divide. Then compare your answer with the estimate.

::: example ex:ddiv-estimate (Estimate a quotient)
Estimate $38.4 \div 7.8$. Round to $40 \div 8 = 5$. The exact answer is $384 \div 78 = 4.923\ldots$, close to 5. If you get 0.49 or 49, the point is in the wrong place.
:::

::: example ex:ddiv-estimate-small (A small divisor)
Estimate $6.3 \div 0.29$. Round 0.29 to 0.3. Then $6.3 \div 0.3 = 63 \div 3 = 21$. The divisor is less than 1, so the answer is more than 6.3. The exact answer is $630 \div 29$, about 21.7.
:::

Always check a division with a multiplication too. If $a \div b = q$, then $q \times b$ must be $a$.

::: pitfall pit:ddiv-wrong-question (Which division?)
A story can ask for $a \div b$ or for $b \div a$. "1.5 L of juice in cups of 0.25 L" asks how many 0.25 fit in 1.5, so it is $1.5 \div 0.25 = 6$. Some learners compute $0.25 \div 1.5$ because they want to divide the bigger number into the smaller one. Ask: what is one group, and what do we put into groups?
:::

## Game: More or less?

A game for two players. Make 12 cards. On each card, write a division with a decimal, such as $8 \div 0.5$ or $0.9 \div 3$. @fig:ddiv-game-cards shows six cards.

::: figure fig:ddiv-game-cards {fig=s6-ddiv-game-cards width=1}
Six cards for the game. On the shaded cards the answer is more than the first number. On the white cards the answer is less than the first number or equal to it.
:::

1. Put the cards face down in a pile.
2. On your turn, take a card. Say "more" if the answer is more than the first number, or "less" if it is less or equal. Say why: "0.5 is less than 1, so the answer is more."
3. Then find the answer. Your partner checks it with a multiplication.
4. You score 1 point for "more" or "less" with the right reason, and 1 point for the right answer.
5. After 6 turns each, the player with more points wins.

To make the game harder, use divisors with two decimal places, such as $1.2 \div 0.04$.

::: check chk:ddiv-more-or-less
1. Say "more than 12" or "less than 12" for each answer, then find it: $12 \div 0.4$, $12 \div 1.5$, $12 \div 0.75$.
2. Estimate $47.6 \div 6.8$. Then find the exact answer.
3. A pack of 2.4 kg of flour fills bags of 0.3 kg. Write the division and find how many bags it fills.
:::
