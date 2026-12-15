---
title: Adding the opposite
---

Moves on a number line work well for small numbers. But what is $-348 - 275$? Counting units on a line is slow. In Chapter 3 you learned fast rules for adding. In this section you prove one rule that turns every subtraction into an addition. Then the rules for adding do the work.

## Two ways to the same point

Look at $3 - 5$ and $3 + (-5)$. The first is the move from 5 to 3, which goes 2 units left, so $3 - 5 = -2$. The second starts at 3 and moves 5 units left, which ends at $-2$. @fig:isb-same-move shows the two. The answers are the same.

::: figure fig:isb-same-move {fig=s10-isb-same-move width=1}
(a) $3 - 5$ is the move from 5 to 3, which is $-2$. (b) $3 + (-5)$ starts at 3 and moves 5 units left, to $-2$. So $3 - 5 = 3 + (-5)$.
:::

The same thing happens with other numbers. The table compares a few differences with sums.

| Difference | Sum | Value |
| --- | --- | --- |
| $8 - 3$ | $8 + (-3)$ | $5$ |
| $2 - 6$ | $2 + (-6)$ | $-4$ |
| $-1 - 4$ | $-1 + (-4)$ | $-5$ |
| $-7 - (-2)$ | $-7 + 2$ | $-5$ |

In each row, the sum adds the [[opposite-number|opposite]] of the number after the minus sign. A table shows a pattern, but it does not prove that the pattern goes on for all numbers. The proof comes next.

::: theorem thm:isb-add-opposite (Subtracting is adding the opposite)
For any two numbers $a$ and $b$,
$$a - b = a + (-b).$$
:::

::: proof
By the definition, $a - b$ is the number that you add to $b$ to get $a$. So we must show that $a + (-b)$ is such a number: that $b$ plus $a + (-b)$ is $a$. By the commutative and associative laws, we can change the order and the grouping of a sum. So $b + (a + (-b)) = a + (b + (-b))$. A number plus its opposite is 0, by Chapter 3, so this is $a + 0 = a$. And there is only one move from $b$ to $a$, so only one number added to $b$ gives $a$. That number is $a - b$, and it is also $a + (-b)$.
:::

## Subtracting with counters

Counters show the same rule. To find $2 - 5$, start with 2 positive counters. You must take away 5 positive counters, but you have only 2. So put in 3 [[zero-pair|zero pairs]]. They are worth 0, so the group is still worth 2, but now it has 5 positive counters. Take them away. Three negative counters are left, so $2 - 5 = -3$. @fig:isb-take-positive shows the two steps.

::: figure fig:isb-take-positive {fig=s10-isb-take-positive width=0.9}
$2 - 5$ with counters. (a) The number 2 as 5 positive and 3 negative counters: three zero pairs were put in. (b) The 5 positive counters are taken away, and 3 negative counters are left. So $2 - 5 = -3$.
:::

Taking away 5 positive counters leaves the same group as putting in 5 negative counters and then taking out 5 zero pairs. So taking away 5 has the same effect as adding $-5$: $2 - 5 = 2 + (-5)$.

::: example ex:isb-add-opp (Adding the opposite)
1. $4 - 9 = 4 + (-9) = -5$.
2. $-6 - 2 = -6 + (-2) = -8$.
3. $-348 - 275 = -348 + (-275) = -623$.
4. $1.5 - 4 = 1.5 + (-4) = -2.5$.
5. $\tfrac{1}{3} - \tfrac{1}{2} = \tfrac{1}{3} + (-\tfrac{1}{2}) = \tfrac{2}{6} + (-\tfrac{3}{6}) = -\tfrac{1}{6}$.
:::

::: example ex:isb-add-opp-non (A non-example)
Leo writes $4 - 9 = -4 + 9 = 5$. He changed the sign of the first number. But the rule changes only the number after the minus sign. The first number stays as it is. The right answer is $4 - 9 = 4 + (-9) = -5$. A check shows the error: $9 + 5 = 14$, not 4, but $9 + (-5) = 4$.
:::

## A method for any difference

::: example ex:isb-rewrite (Subtracting any two numbers)
Find $-15 - 27$.

Step 1. Change the subtraction into an addition of the opposite. The opposite of 27 is $-27$, so $-15 - 27 = -15 + (-27)$.

Step 2. Look at the signs. Both numbers are negative, so use the rule for the same signs from Chapter 3.

Step 3. Add the absolute values: $15 + 27 = 42$.

Step 4. Keep the sign. Both numbers are negative, so $-15 - 27 = -42$.

Step 5. Check with the definition: $27 + (-42) = -15$. This is right.
:::

::: pitfall pit:isb-change-both (Two changes, not one)
To use the rule, make two changes. The minus sign becomes a plus sign, and the number after it becomes its opposite. Leave the first number as it is. If you make only one change, the answer is wrong: $8 - 3$ is not $8 + 3$, and it is not $8 - (-3)$.
:::

::: check chk:isb-adding-the-opposite
1. Write each difference as a sum and find it: $3 - 8$, $-5 - 4$ and $0 - 7$.
2. Find $2.5 - 6$ and $-\tfrac{1}{4} - \tfrac{1}{2}$.
3. Show $1 - 4$ with counters. How many zero pairs must you put in?
4. Mai says: "The rule $a - b = a + (-b)$ works only when $b$ is positive." Is she right? Look at the proof.
:::
