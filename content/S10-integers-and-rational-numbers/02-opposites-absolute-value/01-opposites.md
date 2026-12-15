---
title: Opposites
---

A lift goes 4 floors up, and then 4 floors down. A diver goes 6 m down, and then 6 m up. A bank account gets 50, and then 50 goes out. In each case the second move cancels the first one, and you are back where you started. Moves like these are pairs that belong together. On the number line, what is the number that belongs with $4$ in this way?

## The mirror image in 0

In Chapter 1 we made the full number line by a mirror image of the half line in 0. The image of 4 is $-4$. It is at the same distance from 0, 4 units, but on the other side. @fig:opp-pairs shows three such pairs, each joined by a dashed arch over 0. The arches show that the two numbers of a pair belong together.

::: figure fig:opp-pairs {fig=s10-opp-pairs width=1}
Three pairs of opposites: $1.5$ and $-1.5$, $4$ and $-4$, $6$ and $-6$. Each arch has its middle at 0, so the two numbers of a pair are at the same distance from 0.
:::

::: definition def:opp-opposite (The opposite of a number) {lean="none: school language for negation as the mirror image in 0; Lean has Neg.neg"}
The **opposite** of a number is the number at the same distance from 0, on the other side of 0. The opposite of 0 is 0 itself. We write the opposite of a number $a$ as $-a$, and we read it as "the opposite of $a$".
:::

So the opposite of $4$ is $-4$, and the opposite of $-4$ is $4$. The two numbers are opposites of each other. We also say that $4$ and $-4$ are opposite numbers.

::: example ex:opp-opposites (Opposites)
1. The opposite of $9$ is $-9$.
2. The opposite of $-2.5$ is $2.5$.
3. The opposite of $\tfrac{3}{4}$ is $-\tfrac{3}{4}$.
4. The opposite of $0$ is $0$, because 0 is at the distance 0 from itself and has no other side.
:::

::: example ex:opp-not-opposite (A non-example)
Leo says: "The opposite of 4 is $\tfrac{1}{4}$, because you turn it upside down." But $\tfrac{1}{4}$ is on the same side of 0 as 4, and it is not at the same distance from 0. So $\tfrac{1}{4}$ is not the opposite of 4. It is a different partner of 4, called its reciprocal, which you met with the division of fractions.
:::

## The opposite of the opposite

Take the opposite of 3: it is $-3$. Now take the opposite of $-3$. It is the number at the same distance from 0 as $-3$, on the other side, which is $3$ again. @fig:opp-double shows the two steps. In symbols, $-(-3) = 3$.

::: figure fig:opp-double {fig=s10-opp-double width=1}
The opposite of the opposite. Over the line, 3 goes to its mirror image $-3$. Under the line, $-3$ goes back to its mirror image $3$. So $-(-3) = 3$.
:::

::: proposition prop:opp-twice (The opposite of the opposite)
For each number $a$, the opposite of the opposite of $a$ is $a$:
$$-(-a) = a.$$
:::

::: proof
The opposite $-a$ is at the same distance from 0 as $a$, on the other side. The opposite of $-a$ is again at the same distance from 0, on the other side of $-a$. That is the side of $a$. So it is the point on the side of $a$ at the distance of $a$ from 0, which is $a$ itself. When $a$ is 0, both opposites are 0.
:::

A mirror image of a mirror image gives back the first picture. In the same way, the second step cancels the first, as with the lift and the diver at the start of this section.

## The three jobs of the dash

The short horizontal line has three jobs in this book.

1. In $-4$, it is the negative sign. It tells you that the number lies 4 units to the left of 0.
2. In $-a$ and in $-(-3)$, it means "the opposite of". It tells you to take the mirror image in 0.
3. In $7 - 4$, it means "subtract". It stands between two numbers. You meet it with negative numbers in Chapter 4.

The first two jobs are one job. The number $-4$ lies 4 units to the left of 0, and the opposite of $4$ also lies 4 units to the left of 0. So "negative four" and "the opposite of four" are names of the same number. This is why we can read $-a$ as "the opposite of $a$" for any $a$, also when $a$ is negative itself. Many calculators have a separate button for the first two jobs, often marked $(-)$, and a button $-$ for the third job.

::: example ex:opp-chains (Chains of opposites)
Find $-(-(-7))$.

Step 1. Start inside the brackets. The opposite of $-7$ is $7$, so $-(-7) = 7$.

Step 2. Take the next opposite. The opposite of $7$ is $-7$.

Step 3. Write the answer. $-(-(-7)) = -7$.

Each opposite moves the number to the other side of 0. An even number of dashes brings it back to the side where it started, and an odd number of dashes leaves it on the other side.
:::

::: pitfall pit:opp-negative (The opposite of a number need not be negative)
Leo reads $-a$ as "a negative number". This is true only when $a$ is positive. If $a = -4$, then $-a = -(-4) = 4$, which is positive. The dash in $-a$ means "the other side of 0", not "the left side of 0". So $-a$ is negative when $a$ is positive, positive when $a$ is negative, and 0 when $a$ is 0.
:::

::: check chk:opp-opposites
1. Write the opposite of each number: $12$, $-0.4$, $-\tfrac{2}{3}$, $0$.
2. Find $-(-15)$ and $-(-(-2.5))$.
3. For which number $a$ is $-a$ equal to $a$?
4. In $8 - (-3)$, say the job of each dash.
:::
