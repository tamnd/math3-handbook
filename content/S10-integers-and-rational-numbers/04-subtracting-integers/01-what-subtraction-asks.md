---
title: What subtraction asks
---

What is $7 - 3$? You know the answer is 4, but why? One reason is that $3 + 4 = 7$. The difference $7 - 3$ is the number that you add to 3 to get 7. In the earlier books you used this idea to check a subtraction by an addition. In this section it becomes the meaning of subtraction, for all numbers.

## The missing addend

With whole numbers, some subtractions have no answer. There is no whole number that you can add to 5 to get 2. But now we have negative numbers. If you add $-3$ to 5, you get $5 + (-3) = 2$. So the question "what must I add to 5 to get 2?" has an answer, and the answer is $-3$.

::: definition def:isb-difference (Difference) {lean="none: the school meaning of a - b as the missing addend; Mathlib defines subtraction on Int and Rat directly"}
For two numbers $a$ and $b$, the difference $a - b$ is the number that you add to $b$ to get $a$. So $b + (a - b) = a$.
:::

For example, $7 - 3 = 4$ because $3 + 4 = 7$, and $2 - 5 = -3$ because $5 + (-3) = 2$.

## Subtraction on the number line

In Chapter 3, the sum $b + c$ is a move: start at $b$ and move by $c$. The difference $a - b$ is the move $c$ that takes you from $b$ to $a$. To find it, put a dot at $b$ and a dot at $a$, and look at the move from the first dot to the second.

::: proposition prop:isb-move (A difference is a move)
The difference $a - b$ is the move from $b$ to $a$ on the number line. It is positive when $a$ is to the right of $b$, negative when $a$ is to the left of $b$, and 0 when $a = b$. Its size is the number of units from $b$ to $a$.
:::

::: proof
By the definition, $b + (a - b) = a$. In words: start at $b$, move by $a - b$, and you arrive at $a$. So $a - b$ is the move from $b$ to $a$. A move to the right is a positive number, and a move to the left is a [[negative-number|negative number]], as in Chapter 3. A move that ends where it starts is 0.
:::

@fig:isb-missing shows three differences as moves. Each move starts at a hollow dot, at $b$, and ends at a filled dot, at $a$.

::: figure fig:isb-missing {fig=s10-isb-missing width=1}
A difference is a move. (a) $7 - 3$: the move from 3 to 7 is $+4$. (b) $2 - 5$: the move from 5 to 2 is $-3$. (c) $-1 - (-4)$: the move from $-4$ to $-1$ is $+3$.
:::

::: example ex:isb-missing (Differences as moves)
1. $7 - 3 = 4$. The move from 3 to 7 goes 4 units right. Check: $3 + 4 = 7$.
2. $2 - 5 = -3$. The move from 5 to 2 goes 3 units left. Check: $5 + (-3) = 2$.
3. $-1 - (-4) = 3$. The move from $-4$ to $-1$ goes 3 units right. Check: $-4 + 3 = -1$.
4. $-6 - 2 = -8$. The move from 2 to $-6$ goes 2 units left to 0, and 6 more. Check: $2 + (-8) = -6$.
:::

::: example ex:isb-missing-non (A non-example)
Leo says: "$2 - 5$ has no answer, because you cannot take 5 away from 2." For whole numbers, Leo is right. But the question of subtraction is "what must I add to 5 to get 2?", and for integers this question has an answer. The answer is $-3$, because $5 + (-3) = 2$. With the integers, every subtraction has an answer.
:::

## A method with moves

::: example ex:isb-move-method (Subtracting with a move)
Find $-4 - 3$.

Step 1. The number after the minus sign is $b = 3$. Put a hollow dot at 3. This is where the move starts.

Step 2. The first number is $a = -4$. Put a filled dot at $-4$. This is where the move ends.

Step 3. Count the units from 3 to $-4$. There are 3 units from 3 to 0, and 4 more from 0 to $-4$. That is 7 units, to the left.

Step 4. A move of 7 units to the left is $-7$. So $-4 - 3 = -7$.

Step 5. Check with an addition: $3 + (-7) = -4$. This is right.
:::

::: pitfall pit:isb-order (Which way does the move go?)
The difference $a - b$ is the move from $b$ to $a$, from the second number to the first. It is not the move from $a$ to $b$. The order matters: $2 - 5 = -3$, but $5 - 2 = 3$. If you are not sure, check with an addition: $b + (a - b)$ must be $a$.
:::

::: check chk:isb-what-subtraction-asks
1. Find each difference with a move on the number line: $6 - 9$, $-2 - 5$ and $-3 - (-8)$.
2. What number do you add to $-4$ to get 3? Write the question as a subtraction.
3. Find $4 - 4$ and $-4 - (-4)$.
4. Is $9 - 12$ positive or negative? Explain with the number line, with no calculation.
:::
