---
title: Order on the line
---

On Sunday morning the temperature was $-2$ °C, and two days later, on Tuesday morning, it was $-7$ °C. Which morning was colder? You know the answer from the thermometer: $-7$ °C is further below zero, so Tuesday was colder. Leo is not sure. He says: "7 is larger than 2, so $-7$ is larger than $-2$." Who is right, and what does "larger" mean for [[negative-number|negative numbers]]?

## Left is less

For numbers that are 0 or more, you know that a number is less than another when it lies to its left on the number line. We keep this rule for all numbers. Of two numbers on the line, the one on the left is less than the one on the right, and the one on the right is greater. We write $a < b$ for "$a$ is less than $b$" and $b > a$ for "$b$ is greater than $a$". The two statements say the same thing.

On a thermometer, left becomes down. A lower temperature is a smaller number, and a higher temperature is a larger number. @fig:bz-order shows $-7$ and $-2$. The point $-7$ is to the left of $-2$, so $-7 < -2$. Leo is wrong: $-7$ is the smaller number, and Tuesday was the colder morning.

::: figure fig:bz-order {fig=s10-bz-order width=1}
The numbers $-7$ and $-2$ on the line. The point $-7$ is to the left, so $-7 < -2$. Numbers get smaller as you go left, and larger as you go right.
:::

The rule of the line gives three facts that you use all the time.

::: proposition prop:bz-order-rules (Three rules of order)
1. Each negative number is less than 0, and 0 is less than each positive number.
2. Each negative number is less than each positive number.
3. Of two negative numbers, the one that is further from 0 is the smaller.
:::

::: proof
The negative numbers lie to the left of 0 and the positive numbers lie to the right of 0. So a negative number is left of 0, and 0 is left of a positive number. This gives rule 1. A negative number is left of 0, and 0 is left of a positive number, so the negative number is left of the positive number. This gives rule 2. For rule 3, take two negative numbers. Both lie to the left of 0. The one that is further from 0 lies further to the left, so it is the smaller.
:::

Rule 3 is where Leo went wrong. The digits of $-7$ tell you its distance from 0, which is 7 units. On the negative side, a larger distance from 0 means a smaller number. So the order of the negative numbers is the opposite of the order of their digits: $3 < 7$, but $-7 < -3$.

The rules work for fractions and decimals too. @fig:bz-halves shows five numbers on one line. Reading from left to right gives
$$-5 < -1.5 < -\frac{1}{2} < 0 < 2.$$

::: figure fig:bz-halves {fig=s10-bz-halves width=1}
The numbers $-5$, $-1.5$, $-\tfrac{1}{2}$, $0$ and $2$ on one line, from left to right. So $-5 < -1.5 < -\tfrac{1}{2} < 0 < 2$.
:::

::: example ex:bz-compare (Comparing two numbers)
1. $-3 < 1$, by rule 2: a negative number is less than a positive number.
2. $0 > -12$, by rule 1.
3. $-9 < -4$, by rule 3: $-9$ is 9 units from 0 and $-4$ is only 4 units from 0.
4. $-0.8 > -1.2$, by rule 3: $-0.8$ is less than one unit from 0, and $-1.2$ is more than one unit from 0.
:::

::: example ex:bz-compare-non (A non-example)
Is $-6 > -6.5$ wrong because 6 is less than 6.5? No, the statement is true. The number $-6.5$ is further from 0, so it lies further left, and $-6.5 < -6$. Comparing the digits gives the wrong answer for negative numbers.
:::

## Putting numbers in order

@fig:bz-week shows the temperature at 7 in the morning on each day of one week. Bars above the line are temperatures above zero, and bars below the line are temperatures below zero. Which day was the coldest, and which was the warmest?

::: figure fig:bz-week {fig=s10-bz-week width=0.9}
The temperature at 7 in the morning on each day of one week, in degrees Celsius: $-3$, $-7$, $2$, $0$, $-1$, $4$ and $-5$, from Monday to Sunday. The bars of the days below zero go down from the line of 0.
:::

::: example ex:bz-order-list (Ordering the temperatures of a week)
Put $-3$, $-7$, $2$, $0$, $-1$, $4$, $-5$ in order from the smallest to the largest.

Step 1. Split the list into three groups. The negative numbers are $-3$, $-7$, $-1$, $-5$. The number 0 is a group by itself. The positive numbers are $2$ and $4$.

Step 2. Order the negative numbers. The one furthest from 0 comes first: $-7 < -5 < -3 < -1$.

Step 3. Order the positive numbers as before: $2 < 4$.

Step 4. Write the groups in the order negative, 0, positive:
$$-7 < -5 < -3 < -1 < 0 < 2 < 4.$$
The coldest morning was Tuesday, with $-7$ °C. The warmest morning was Saturday, with $4$ °C.
:::

Order also tells you which integers lie between two numbers. @fig:bz-between shows the integers between $-3$ and $4$. They are $-2, -1, 0, 1, 2, 3$, so there are 6 of them. The numbers $-3$ and $4$ themselves are not between $-3$ and $4$. To count them without a picture, count the negative integers in between, then 0, then the positive integers in between: $2 + 1 + 3 = 6$.

::: figure fig:bz-between {fig=s10-bz-between width=1}
The integers between $-3$ and $4$: the six dots $-2$, $-1$, $0$, $1$, $2$ and $3$. The rings at $-3$ and $4$ are the ends, which are not between.
:::

::: pitfall pit:bz-digits (Do not compare the digits)
"$-7 > -2$ because $7 > 2$" is the most common error with negative numbers. It compares the distances from 0, not the numbers. Ask instead: which number is further left on the line? Which temperature is colder? The colder temperature is the smaller number.
:::

::: check chk:bz-order-on-the-line
1. Write $<$ or $>$ between the numbers: $-8$ and $3$; $-8$ and $-3$; $0$ and $-0.5$; $-\tfrac{1}{4}$ and $-\tfrac{3}{4}$.
2. Put in order from the smallest to the largest: $5$, $-6$, $-1.5$, $0$, $-10$, $2.5$.
3. Write all the integers between $-5$ and $2$. How many are there?
4. The lowest point of one country is at $-28$ m, and the lowest point of another country is at $-105$ m. Which point is lower?
:::
