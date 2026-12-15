---
title: Zero pairs
---

Leo plays a game with a bag of counters. A filled counter with a plus scores 1 point, and a white counter with a minus scores $-1$ point. He takes out 3 plus counters and 3 minus counters. What is his score? Each plus counter cancels one minus counter, so his score is 0. Counters like these give a second way to add, with no number line.

## Counters with signs

@fig:iad-zero-pair shows the two kinds of counters. A positive counter is worth 1, and a negative counter is worth $-1$. A group of counters is worth the sum of all its counters. One positive counter and one negative counter together are worth $1 + (-1)$. On the number line, this is the move 1 to the left from 1, which ends at 0.

::: figure fig:iad-zero-pair {fig=s10-iad-zero-pair width=0.95}
(a) A positive counter is worth 1, and a negative counter is worth $-1$. (b) One counter of each kind makes a zero pair, worth 0. (c) Three zero pairs are worth 0 too.
:::

::: definition def:iad-zero-pair (Zero pair) {lean="none: a school model for the sum of a number and its opposite; the proposition below states the rule"}
A **zero pair** is one positive counter and one negative counter together. A zero pair is worth 0.
:::

Each zero pair is worth 0, so any number of zero pairs is worth 0 too. The same is true for numbers, not only for counters. A number and its opposite cancel.

::: proposition prop:iad-opposites-cancel (A number plus its opposite)
For each number $a$,
$$a + (-a) = 0.$$
:::

::: proof
If $a$ is positive, start at $a$ and move $\lvert -a \rvert = a$ units to the left. That is exactly the distance from $a$ to 0, so the move ends at 0. If $a$ is negative, $-a$ is positive. Start at $a$, which is $\lvert a \rvert$ units left of 0, and move $\lvert a \rvert$ units to the right. The move ends at 0. If $a = 0$, then $0 + 0 = 0$.
:::

So $5 + (-5) = 0$, $-2.5 + 2.5 = 0$ and $-\tfrac{1}{3} + \tfrac{1}{3} = 0$. With counters, 5 positive counters and 5 negative counters make 5 zero pairs, which are worth 0.

::: example ex:iad-zero-pair-non (A non-example)
Two negative counters are not a zero pair. They are worth $-1 + (-1) = -2$. A zero pair needs one counter of each kind. In the same way, $-5 + (-5)$ is not 0: it is $-10$.
:::

## The same value in many ways

A group of counters can show the same number in many ways. @fig:iad-same-value shows three groups that are all worth 2. The first has 2 positive counters. The second has 3 positive and 1 negative: one zero pair and 2 positive counters left. The third has 5 positive and 3 negative: three zero pairs and 2 positive counters left.

::: figure fig:iad-same-value {fig=s10-iad-same-value width=1}
Three groups of counters, each worth 2. (a) 2 positive counters. (b) 3 positive and 1 negative counter. (c) 5 positive and 3 negative counters. The dashed loops show the zero pairs.
:::

::: proposition prop:iad-add-zero-pairs (Zero pairs do not change the value)
If you put zero pairs into a group of counters, or take zero pairs out, the value of the group stays the same.
:::

::: proof
The value of a group is the sum of all its counters. A zero pair is worth 0. Putting in a zero pair adds 0 to the value, and taking one out takes away 0. Adding 0 does not change a number, by @prop:iad-direction. So the value stays the same.
:::

To find the value of a group, take out all the zero pairs. The counters that are left are all of one kind, and you can count them.

## Adding with counters

To add two numbers with counters, show each number as a group, put the two groups together, and take out the zero pairs. @fig:iad-counters-sum shows the sum $-7 + 4$ of the opening question.

::: figure fig:iad-counters-sum {fig=s10-iad-counters-sum width=0.75}
The sum $-7 + 4$ with counters: 7 negative counters and 4 positive counters. Four zero pairs are worth 0, and 3 negative counters are left. So $-7 + 4 = -3$.
:::

::: example ex:iad-counters (Adding with counters)
Find $-7 + 4$ with counters.

Step 1. Show the first number. Put down 7 negative counters for $-7$.

Step 2. Show the second number. Put down 4 positive counters for $4$.

Step 3. Make zero pairs. Each positive counter pairs with one negative counter. That gives 4 zero pairs.

Step 4. Take out the zero pairs and count what is left. There are 3 negative counters left, which are worth $-3$. So $-7 + 4 = -3$, as Mai found with the thermometer.
:::

::: pitfall pit:iad-left-over (Keep the sign of the counters that are left)
After you take out the zero pairs, look at the kind of the counters that are left. In @fig:iad-counters-sum there are 3 counters left, and they are negative. So the sum is $-3$, not 3. The kind of the counters left over gives the sign of the sum.
:::

::: check chk:iad-zero-pairs
1. Find $9 + (-9)$, $-0.4 + 0.4$ and $-12 + 12$.
2. Draw a group of counters worth $-2$ that has 6 counters in it.
3. Use counters to find $5 + (-8)$ and $-6 + 2$.
4. A group has 7 positive counters and 4 negative counters. You put in 3 more zero pairs. What is the value of the group now?
:::
