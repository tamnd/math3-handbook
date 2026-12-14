---
title: Even, odd and consecutive
---

Put 10 counters in pairs. You get 5 pairs, and no counter is left over. Put 11 counters in pairs. You get 5 pairs and one more counter. @fig:wri-even-odd shows the two rows.

::: figure fig:wri-even-odd {fig=s11-wri-even-odd width=0.7}
Ten counters make 5 pairs, so $10 = 2 \cdot 5$. Eleven counters make 5 pairs and one more counter, so $11 = 2 \cdot 5 + 1$.
:::

A number is even when its counters make pairs with none left over. Then the number is 2 times the number of pairs. A number is odd when one counter is left over. With a letter, we can write all even numbers and all odd numbers at once. In this section the letters stand for integers.

- An even number is $2n$ for an integer $n$. For $n = 0, 1, 2, 3$ this gives $0, 2, 4, 6$.
- An odd number is $2n + 1$ for an integer $n$. For $n = 0, 1, 2, 3$ this gives $1, 3, 5, 7$.

The letter $n$ counts the pairs. For a negative $n$ the same expressions work: $2 \cdot (-3) = -6$ is even, and $2 \cdot (-3) + 1 = -5$ is odd.

::: example ex:wri-next-even (Neighbours of even and odd numbers)
Step 1. The even number after $2n$ is 2 more, so it is $2n + 2$. For $n = 5$ this gives 10 and 12.

Step 2. The odd number after $2n + 1$ is $2n + 3$. For $n = 5$ this gives 11 and 13.

Step 3. The number after the even number $2n$ is $2n + 1$, which is odd. So even and odd numbers take turns on the number line.
:::

## The sum of two odd numbers

Take two odd numbers, 7 and 5. Each one is pairs and one more counter. In @fig:wri-odd-sum, the two single counters join to make a new pair. So the sum has only pairs, and it is even. Letters turn this picture into a proof for all odd numbers.

::: figure fig:wri-odd-sum {fig=s11-wri-odd-sum width=0.75}
The odd number $7 = 2a + 1$ with $a = 3$ and the odd number $5 = 2b + 1$ with $b = 2$. The two single counters make a new pair, so the sum $12$ is $6$ pairs.
:::

::: proposition prop:wri-odd-sum (The sum of two odd numbers is even)
If you add two odd numbers, the sum is even.
:::

::: proof
The two odd numbers can be different, so we give them two letters. Write the first as $2a + 1$ and the second as $2b + 1$, where $a$ and $b$ are integers. The sum is $2a + 1 + 2b + 1$. The two pairs of counters give $2a + 2b$, and the two single counters make one more pair, 2. So the sum is $2a + 2b + 2$, which is $2(a + b + 1)$. The number $a + b + 1$ is an integer, so the sum is 2 times an integer. That is, the sum is even.
:::

::: lean prop:wri-odd-sum
:::

::: pitfall pit:wri-one-letter (One letter for two numbers)
Some learners write both odd numbers as $2n + 1$. Then the sum is $(2n + 1) + (2n + 1) = 4n + 2$. This shows that an odd number plus the same odd number is even, such as $7 + 7$. It says nothing about $7 + 5$. Give a new letter to each number that can change on its own.
:::

## Consecutive integers

The numbers 4, 5 and 6 follow one another on the number line. Each one is 1 more than the one before.

::: definition def:wri-consecutive (Consecutive integers) {lean="none: a name for the numbers n, n + 1, n + 2; the book states facts about them in propositions"}
Integers are **consecutive integers** when each one is 1 more than the one before it. If the first of three consecutive integers is $n$, the three numbers are $n$, $n + 1$ and $n + 2$.
:::

Add three consecutive integers: $4 + 5 + 6 = 15$, $10 + 11 + 12 = 33$, $99 + 100 + 101 = 300$. Each sum is a multiple of 3. @fig:wri-consecutive shows why for $4 + 5 + 6$. Move the top square of the column 6 onto the column 4. Then all three columns have 5 squares, the middle number.

::: figure fig:wri-consecutive {fig=s11-wri-consecutive width=0.75}
(a) Three columns of $4$, $5$ and $6$ squares. The top square of the last column moves onto the first column. (b) Now each column has $5$ squares, so the sum is $3 \cdot 5 = 15$.
:::

::: proposition prop:wri-three-consecutive (Three consecutive integers)
The sum of three consecutive integers is 3 times the middle one. So the sum is a multiple of 3.
:::

::: proof
Call the first integer $n$. Then the three integers are $n$, $n + 1$ and $n + 2$, and their sum is $n + (n + 1) + (n + 2)$. Move 1 from the last number to the first number, as in @fig:wri-consecutive. Each of the three numbers becomes $n + 1$, and the sum does not change. So the sum is $3(n + 1)$. The middle number is $n + 1$, so the sum is 3 times the middle one. Because $n + 1$ is an integer, the sum is a multiple of 3.
:::

::: lean prop:wri-three-consecutive
:::

::: example ex:wri-middle (Five consecutive integers)
Write five consecutive integers with the middle one $m$, and find their sum.

Step 1. The numbers. The two numbers before $m$ are $m - 2$ and $m - 1$. The two numbers after $m$ are $m + 1$ and $m + 2$.

Step 2. Pair the numbers. The first and the last make $(m - 2) + (m + 2) = 2m$. The second and the fourth make $(m - 1) + (m + 1) = 2m$.

Step 3. The sum. It is $2m + 2m + m = 5m$, which is 5 times the middle number. Test: $1 + 2 + 3 + 4 + 5 = 15 = 5 \cdot 3$.
:::

The numbers 3, 4 and 6 are not consecutive integers, because 6 is not 1 more than 4. Their sum is 13, which is not a multiple of 3. The proposition says nothing about such numbers. The numbers 2, 4 and 6 are not consecutive integers either. They are consecutive even numbers, $2n$, $2n + 2$ and $2n + 4$.

::: check chk:wri-consecutive
1. Write the even number before $2n$, and the odd number before $2n + 1$.
2. Three consecutive integers have the sum 51. Find them.
3. Write four consecutive integers that start with $n$. Count the copies of $n$ and the units to write their sum.
4. Ben writes "$(2n + 1) + (2n + 1) = 4n + 2$, so the sum of two odd numbers is even." What does his proof miss?
:::
